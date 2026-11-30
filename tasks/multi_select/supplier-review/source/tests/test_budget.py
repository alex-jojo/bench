"""Budget configurability and budget-only request compatibility; no real inference."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

from parallel_review_env.build_test12 import build
from parallel_review_env.core import Session
from parallel_review_env.fixtures import example
from parallel_review_env.run_qwen import GENERATION, initial_messages, run
from parallel_review_env.run_test12 import compare_initial_requests, run_batch
from parallel_review_env.queue_test12 import wait_for_idle
from parallel_review_env.tests.test_model_adapter import fake_health, raw_for


class BudgetTests(unittest.TestCase):
    def setUp(self):
        parent = Path(os.environ.get("PR01_TEST_TMPDIR", Path(__file__).resolve().parents[5])).resolve()
        self.temp = tempfile.TemporaryDirectory(prefix=".pr01-budget-", dir=parent)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_twelve_budget_allows_six_inspections_then_submission(self):
        s = Session(example(), training=True, budget=12)
        app = s.initial()["application"]["application_id"]
        seen = {}
        for c in "ABCDEF":
            event = s.step("inspect", {"application_id": app, "check_id": c})
            seen[c] = event["observation"]
        self.assertFalse(s.done)
        self.assertEqual(event["remaining_calls"], 6)
        report = {"checks": [{k: seen[c][k] for k in ("check_id", "finding", "evidence_id")} for c in "ABDF"],
                  "decision": "request_changes"}
        event = s.step("submit_report", {"application_id": app, "report": report})
        self.assertTrue(event["task_success"])
        self.assertEqual(event["step"], 7)
        self.assertEqual(event["cumulative_reward"], 4)

    def test_twelfth_submission_allowed_and_twelfth_inspection_exhausts(self):
        for submit_at_end in (False, True):
            s = Session(example(), training=True, budget=12)
            app = s.initial()["application"]["application_id"]
            seen = {}
            for c in "ABCDEFXYABC":
                e = s.step("inspect", {"application_id": app, "check_id": c})
                seen[c] = e["observation"]
            self.assertEqual(e["remaining_calls"], 1)
            self.assertFalse(s.done)
            if submit_at_end:
                report = {"checks": [{k: seen[c][k] for k in ("check_id", "finding", "evidence_id")} for c in "ABDF"],
                          "decision": "request_changes"}
                e = s.step("submit_report", {"application_id": app, "report": report})
            else:
                e = s.step("inspect", {"application_id": app, "check_id": "X"})
            self.assertTrue(e["done"])
            self.assertEqual(e["remaining_calls"], 0)
            self.assertEqual(e["task_success"], submit_at_end)

    def test_invalid_budget_rejected(self):
        for budget in (0, -1, True, 1.5, "12"):
            with self.assertRaises(ValueError):
                Session(example(), budget=budget)

    def test_first_request_changes_only_budget_fields(self):
        six = initial_messages(Session(example()), "given")
        twelve = initial_messages(Session(example(), budget=12), "given")
        self.assertEqual(twelve[0]["content"], six[0]["content"].replace("budget of 6 calls", "budget of 12 calls"))
        a = json.loads(six[1]["content"].removeprefix("Initial observation: "))
        b = json.loads(twelve[1]["content"].removeprefix("Initial observation: "))
        a["tool_call_budget"] = 12
        a["protocol"] = a["protocol"].replace("call 6", "call 12")
        self.assertEqual(a, b)
        self.assertEqual(GENERATION["max_tokens"], 4096)

    def test_real_adapter_loop_and_replay_can_go_beyond_six(self):
        ref = Session(example(), budget=12)
        app = ref.initial()["application"]["application_id"]
        calls, seen = [], {}
        for c in "ABCDEF":
            call = {"tool": "inspect", "arguments": {"application_id": app, "check_id": c}}
            calls.append(call)
            seen[c] = ref.step(call["tool"], call["arguments"])["observation"]
        calls.append({"tool": "submit_report", "arguments": {"application_id": app, "report": {
            "checks": [{k: seen[c][k] for k in ("check_id", "finding", "evidence_id")} for c in "ABDF"],
            "decision": "request_changes"}}})
        posted = []
        def transport(path, payload=None):
            if payload is None:
                return 200, json.dumps(fake_health()).encode()
            posted.append(payload)
            content = "offline mock</think>" + json.dumps(calls[len(posted)-1])
            return 200, json.dumps(raw_for(content)).encode()
        args = SimpleNamespace(out=self.root / "run", example="account_issue", policy_mode="given",
                               feedback=False, dry_run=False, max_steps=12)
        with redirect_stdout(StringIO()):
            run(args, transport=transport, guard=lambda h: {"mock": True}, token_counter=lambda msgs: 100,
                source="offline_mock_transport")
        result = json.loads((args.out / "RESULT.json").read_bytes())
        self.assertTrue(result["task_success"])
        self.assertEqual(result["calls"], 7)
        self.assertEqual(len(posted), 7)
        self.assertTrue(all(p["max_tokens"] == 4096 for p in posted))

    def test_batch_preflight_uses_twelve_without_mutating_dataset(self):
        data = build(self.root / "data")
        args = SimpleNamespace(data=data, out=self.root / "preflight", dry_run=True, max_steps=12)
        def transport(path, payload=None):
            self.assertIsNone(payload)
            return 200, json.dumps(fake_health()).encode()
        def counter(messages):
            self.assertIn("budget of 12 calls", messages[0]["content"])
            self.assertEqual(json.loads(messages[1]["content"].removeprefix("Initial observation: "))["tool_call_budget"], 12)
            return 100
        run_batch(args, transport=transport, guard=lambda h: {"mock": True}, token_counter=counter,
                  source="offline_mock_transport")
        manifest = json.loads((args.out / "manifest.json").read_bytes())
        self.assertEqual(manifest["maximum_actual_model_calls"], 144)
        self.assertEqual(manifest["tool_call_budget"], 12)
        self.assertEqual(manifest["dataset_original_budget"], 6)
        self.assertEqual(json.loads((data / "manifest.json").read_bytes())["tool_call_budget"], 6)

    def test_queue_waits_for_foreign_gpu_process_without_generation(self):
        calls, states, sleeps = [], [], []
        attempts = iter([False, True])
        def transport(path, payload=None):
            self.assertIsNone(payload)
            calls.append(path)
            return 200, json.dumps(fake_health()).encode()
        def guard(health):
            if not next(attempts):
                raise RuntimeError("GPU2 has a foreign process or resident service is absent")
            return {"idle": True}
        result = wait_for_idle(fake_health(), "start", lambda state, **kw: states.append(state),
                               transport=transport, guard=guard, sleeper=sleeps.append,
                               starttime_reader=lambda pid: "start")
        self.assertEqual(result, {"idle": True})
        self.assertEqual(calls, ["/health", "/health"])
        self.assertEqual(states, ["waiting_for_gpu"])
        self.assertEqual(sleeps, [30])

    def test_queue_stops_if_resident_service_identity_changes(self):
        health = fake_health()
        health["pid"] = 99999
        with self.assertRaisesRegex(RuntimeError, "resident service changed"):
            wait_for_idle(fake_health(), "start", lambda *a, **k: None,
                          transport=lambda path: (200, json.dumps(health).encode()),
                          guard=lambda h: self.fail("changed service must not be used"),
                          sleeper=lambda n: self.fail("changed service must not be retried"),
                          starttime_reader=lambda pid: "start")

    def test_queue_does_not_swallow_other_guard_failures(self):
        def guard(health):
            raise RuntimeError("unexpected GPU2 service command")
        with self.assertRaisesRegex(RuntimeError, "unexpected GPU2 service command"):
            wait_for_idle(fake_health(), "start", lambda *a, **k: None,
                          transport=lambda path: (200, json.dumps(fake_health()).encode()),
                          guard=guard, sleeper=lambda n: self.fail("unexpected guard failure is fatal"),
                          starttime_reader=lambda pid: "start")


if __name__ == "__main__":
    unittest.main(verbosity=2)
