from __future__ import annotations
import argparse
import itertools
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from bench import ROOT, EmailEnvironment, classify, read_json, score
from build_data import POLICY, audit_dataset
from run_agent import parse_action, run

DATA = ROOT / "data"

class EnvironmentTests(unittest.TestCase):
    def test_policy_on_all_64_inputs(self):
        for values in itertools.product((0, 1), repeat=6):
            a, b, c, d, e, f = values
            expected = "P0" if a and b and c else "P1" if (a and b) or d else "P2" if a or b else "P3"
            self.assertEqual(classify(dict(zip("abcdef", values)), POLICY), expected)

    def test_priority_order_and_irrelevant_factors(self):
        for e, f in itertools.product((0, 1), repeat=2):
            self.assertEqual(classify(dict(zip("abcdef", (1, 1, 1, 1, e, f))), POLICY), "P0")
            self.assertEqual(classify(dict(zip("abcdef", (1, 0, 1, 0, e, f))), POLICY), "P2")

    def test_inputs_are_unlabeled_and_facts_match(self):
        audit = audit_dataset(DATA)
        self.assertEqual(audit["historical_trajectories_generated"], 0)
        self.assertEqual(audit["input_emails"], 20)

    def test_deadline_boundary_and_absence(self):
        rows = {m["id"]: m for m in read_json(DATA / "public/mailbox.json")["messages"]}
        self.assertIn("24 小时", rows["M002"]["body"])
        self.assertIn("25 小时", rows["M004"]["body"])
        self.assertIn("没有明确截止时间", rows["M020"]["body"])
        answers = read_json(DATA / "designer/answer_key.json")["expected_priorities"]
        self.assertEqual(answers["M002"], "P1")
        self.assertEqual(answers["M004"], "P3")
        self.assertEqual(answers["M020"], "P3")

    def test_exact_scoring_and_missing(self):
        key = read_json(DATA / "designer/answer_key.json")["expected_priorities"]
        payload = {"items": [{"email_id": mid, "priority": label} for mid, label in key.items()]}
        report = score(payload, key)
        self.assertEqual(report["accuracy"], 1)
        self.assertEqual(report["macro_f1"], 1)
        partial = score({"items": payload["items"][:1]}, key)
        self.assertEqual(partial["missing"], 19)
        self.assertEqual(partial["accuracy"], 0.05)

    def test_score_rejects_duplicates_unknown_and_bad_labels(self):
        key = {"M001": "P0"}
        invalids = [
            {"items": [{"email_id": "M001", "priority": "P0"}] * 2},
            {"items": [{"email_id": "UNKNOWN", "priority": "P0"}]},
            {"items": [{"email_id": "M001", "priority": "P9"}]},
        ]
        for payload in invalids:
            with self.assertRaises(ValueError):
                score(payload, key)

    def test_default_tool_feedback_never_reveals_labels(self):
        env = EmailEnvironment(DATA, limit=1)
        email = env.call("read_email", {"email_id": "M001"})
        self.assertNotIn("priority", email)
        reply = env.call("submit_priority", {"email_id": "M001", "priority": "P3"})
        self.assertEqual(set(reply), {"recorded", "email_id", "submitted_count"})
        self.assertNotIn("reference_priority", reply)

    def test_explicit_label_feedback_is_optional(self):
        env = EmailEnvironment(DATA, limit=1, feedback="label_after_submit")
        reply = env.call("submit_priority", {"email_id": "M001", "priority": "P3"})
        self.assertEqual(reply["reference_priority"], "P0")

    def test_read_returns_copy_and_other_ids_are_unavailable(self):
        env = EmailEnvironment(DATA, limit=1)
        row = env.call("read_email", {"email_id": "M001"})
        row["from"]["role"] = "changed"
        self.assertNotEqual(env.messages["M001"]["from"]["role"], "changed")
        self.assertIn("error", env.call("read_email", {"email_id": "M002"}))

    def test_duplicate_submission_rejected(self):
        env = EmailEnvironment(DATA, limit=1)
        env.call("submit_priority", {"email_id": "M001", "priority": "P0"})
        reply = env.call("submit_priority", {"email_id": "M001", "priority": "P1"})
        self.assertIn("error", reply)
        self.assertEqual(env.predictions["M001"]["priority"], "P0")

    def test_call_budget_counts_invalid_calls(self):
        env = EmailEnvironment(DATA, max_calls=2, limit=1)
        env.call("unknown", {})
        reply = env.call("read_email", {"email_id": "M001"})
        self.assertTrue(reply["terminal"])
        self.assertEqual(env.end_reason, "call_budget_exhausted")

    def test_finish_freezes_and_logs_actual_calls(self):
        with tempfile.TemporaryDirectory(prefix="mailenv-test-", dir=ROOT) as tmp:
            root = Path(tmp) / "run"
            env = EmailEnvironment(DATA, root, limit=1)
            env.call("read_email", {"email_id": "M001"})
            env.call("finish", {})
            report = read_json(root / "report.json")
            self.assertEqual(report["missing"], 1)
            events = [json.loads(line) for line in (root / "trace.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(sum(e["event"] == "tool_call" for e in events), 2)
            self.assertIn("attempt already ended", env.call("list_emails", {})["error"])
            with self.assertRaises(ValueError):
                EmailEnvironment(DATA, root)

    def test_action_parser_accepts_json_and_complete_think_prefix(self):
        action = '{"tool":"finish","arguments":{}}'
        self.assertEqual(parse_action(action)["tool"], "finish")
        self.assertEqual(parse_action("<think>temporary text</think>" + action)["tool"], "finish")
        fence = chr(96) * 3
        self.assertEqual(parse_action(fence + "json\n" + action + "\n" + fence)["tool"], "finish")
        with self.assertRaises(ValueError):
            parse_action(action + action)

    def test_jsonl_service_from_subprocess(self):
        with tempfile.TemporaryDirectory(prefix="mailenv-cli-test-", dir=ROOT) as tmp:
            run_dir = Path(tmp) / "run"
            actions = [
                {"tool": "read_email", "arguments": {"email_id": "M001"}},
                {"tool": "submit_priority", "arguments": {"email_id": "M001", "priority": "P3", "reason": "中文接口检查"}},
                {"tool": "finish", "arguments": {}},
            ]
            response = subprocess.run(
                [sys.executable, str(ROOT / "bench.py"), "serve", "--limit", "1", "--out", str(run_dir)],
                input="\n".join(json.dumps(a, ensure_ascii=False) for a in actions) + "\n",
                text=True, encoding="utf-8", capture_output=True, check=True)
            observations = [json.loads(line) for line in response.stdout.splitlines()]
            self.assertEqual(len(observations), 4)
            self.assertTrue(observations[-1]["terminal"])
            self.assertNotIn("reference_priority", observations[2])
            self.assertEqual(read_json(run_dir / "predictions.json")["items"][0]["reason"], "中文接口检查")
            self.assertEqual(read_json(run_dir / "report.json")["accuracy"], 0)

    def test_runner_with_mock_transport_and_hidden_policy(self):
        actions = [
            {"tool": "list_emails", "arguments": {}},
            {"tool": "read_email", "arguments": {"email_id": "M001"}},
            {"tool": "submit_priority", "arguments": {"email_id": "M001", "priority": "P0"}},
            {"tool": "finish", "arguments": {}},
        ]
        replies = [{"choices": [{"message": {"content": json.dumps(a)}}], "model": "TEST-MOCK"} for a in actions]
        with tempfile.TemporaryDirectory(prefix="mailenv-runner-test-", dir=ROOT) as tmp:
            args = argparse.Namespace(data=DATA, out=Path(tmp) / "run", base_url="http://127.0.0.1:8000/v1",
                model="TEST-MOCK", policy_mode="hidden", skill=None, max_calls=80, max_rounds=10,
                max_tokens=100, timeout=10, api_key_env="MAILBENCH_TEST_KEY_UNUSED", limit=1, feedback="record_only")
            with patch("run_agent.chat_request", side_effect=replies) as transport:
                report = run(args)
            self.assertEqual(report["model_requests"], 4)
            self.assertEqual(report["accuracy"], 1)
            initial = (args.out / "initial_prompt.md").read_text(encoding="utf-8")
            self.assertNotIn("q0=abc", initial)
            self.assertNotIn("没有可用替代方案同时成立：P0", initial)
            self.assertEqual(transport.call_count, 4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
