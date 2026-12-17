"""Regression test with real fixtures and SkillOpt, replacing only HTTP inference."""
import json
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import httpx

from .benchmarks import DATA, ROOT, history, load_adapter

INTERACTIVE = {"pr", "gb", "mr", "ol"}


def response(client, request, **kwargs):
    payload = json.loads(request.content)
    env = sys.argv[2]
    if sys.argv[1] == "eval" and env in INTERACTIVE:
        assert request.url.path == "/v1/completions"
        constraint = payload.get("structured_outputs")
        if not constraint:
            assert payload["return_token_ids"]
            choice = dict(text="", token_ids=[3])
        elif env == "pr":
            app = re.search(r'"application_id":"([A-Za-z0-9_-]+)"', constraint["regex"])[1]
            action = dict(tool="submit_report", arguments=dict(application_id=app, report=dict(checks=[], decision="approve")))
            choice = dict(text=json.dumps(action, separators=(",", ":")))
        else:
            choice = dict(text=constraint["choice"][-1])
        return httpx.Response(200, request=request, json={
            "model": payload["model"], "choices": [dict(choice, index=0, finish_reason="stop")],
            "usage": {"prompt_tokens": len(payload["prompt"])}})
    system, user = (m["content"] for m in payload["messages"][:2])
    instance = sys.argv[sys.argv.index("--instance") + 1]
    from skill_experiments.public_rules import skill_rules
    adapter = load_adapter(env, DATA[env])
    if sys.argv[1] == "train":
        rules = skill_rules(adapter, instance)
        assert rules in system or rules in user, f"Missing {instance} public training context"
    elif env in {"workflow", "grouped_ledger", "component_upgrade", "floor_plan"}:
        interface = json.loads(adapter.public_rules(instance))
        assert interface["common_instructions"] in system and json.loads(user)["tools"] == interface["tools"]

    edits = [{"op": "append", "content": f"Transport fixture {i}."} for i in range(5)]
    if "analyst" in system.lower() or "failure-analysis" in system.lower():
        assert "recorded benchmark task" in user and "[step " in user
        assert "read-only evidence" in system
        blank = "Transport fixture" not in user.partition(" Budget\n")[0]
        assert ("using only append edits" in system) == blank
        example, _ = json.JSONDecoder().raw_decode(system.split('"edits":', 1)[1].lstrip())
        if blank:
            assert len(example) == 1 and example[0]["op"] == "append"
            assert set(example[0]) == {"op", "content"}
            assert "An empty edits array is valid" in system
        else:
            assert [edit["op"] for edit in example] == ["append", "insert_after", "replace", "delete"]
            assert "copy the exact target text" in system
        if os.getenv("SKILLOPT_FIXTURE_ANALYST_LOG"):
            with open(os.environ["SKILLOPT_FIXTURE_ANALYST_LOG"], "a", encoding="utf-8") as log:
                log.write(json.dumps(user) + "\n")
        reply = {"patch": {"edits": edits[:2]}}
    elif "## Current Skill" in user:
        reply = {"selected_indices": [0, 1, 2, 3]} if "0-based indices" in user else {"edits": edits}
    else:
        assert "Transport fixture" in user and "Transport fixture" not in system
        assert request.url.path.endswith("/chat/completions")
        assert payload["chat_template_kwargs"]["enable_thinking"]
        if env in {"workflow", "grouped_ledger", "component_upgrade", "floor_plan"}:
            initial = json.loads(user)
            order = initial.get("initial_observation", initial)
            reply = {"action": {"name": order.get("submission_tool", "finish_work_order"),
                                "arguments": {"work_order_id": order["work_order_id"]}}}
        else:
            reply = {}
    return httpx.Response(200, request=request, json={
        "id": "test", "object": "chat.completion", "created": 1, "model": payload["model"],
        "choices": [{"index": 0, "message": {"role": "assistant", "reasoning_content": "",
                     "content": json.dumps(reply)}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}})


def fixture_worker():
    from .benchmarks import DATA
    from .run import main
    if sys.argv[1] == "eval" and sys.argv[2] in INTERACTIVE:
        sys.argv.extend(["--tokenizer", str(ROOT)])
        transformers = Mock()
        tokenizer = transformers.AutoTokenizer.from_pretrained.return_value
        tokenizer.apply_chat_template.return_value = [10, 11]
        tokenizer.convert_tokens_to_ids.return_value = 3
        tokenizer.encode.return_value = [4]
        sys.modules["transformers"] = transformers
    if sys.argv[1] == "train":
        # Catch accidental test-data or author-data reads during induction.
        data = (Path(sys.argv[sys.argv.index("--data") + 1]) if "--data" in sys.argv else DATA[sys.argv[2]]).resolve()

        def audit(event, args):
            if event == "open" and isinstance(args[0], str):
                path = Path(args[0])
                if path.is_absolute() and path.is_relative_to(data):
                    parts = path.relative_to(data).parts
                    if set(parts) & {"private", "author", "test", "test12", "evaluation"} or path.name == "test12.jsonl":
                        raise AssertionError(f"Training opened held-out or author data: {path}")
        sys.addaudithook(audit)
    with patch.object(httpx.Client, "send", response):
        main()


class OfflineIntegration(unittest.TestCase):
    def test_instance_prompts_reach_optimizer(self):
        from .run import main

        requests = []

        def record(client, request, **kwargs):
            requests.append(tuple(m["content"] for m in json.loads(request.content)["messages"]))
            return response(client, request, **kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            argv = ["skillopt", "train", "workflow", "--instance", "W01", "--out", tmp,
                    "--base-url", "http://fixture.invalid/v1"]
            with patch.object(sys, "argv", argv), patch.object(sys, "path", sys.path.copy()), \
                    patch.object(httpx.Client, "send", record):
                main()
            frozen = Path(tmp) / "workflow/W01/frozen"
            settings = json.loads((frozen / "frozen.json").read_bytes())["settings"]
            self.assertEqual(settings["edit_protocol"], "instance_rules_v4")

        reflections = [(s, u) for s, u in requests if "### Trajectory" in u]
        self.assertEqual(len(reflections), 6)
        for system, user in reflections:
            self.assertIn("observable conditions -> exact decision or effect", system)
            self.assertIn("single observation", system)
            self.assertIn("each failed trajectory" if "## Failed Trajectories" in user
                          else "each successful trajectory", system)

        failure, success, final, ranking = requests[6:]
        self.assertIn("Merge patches from failed trajectories", failure[0])
        self.assertIn("Merge patches from successful trajectories", success[0])
        self.assertIn("Neither source has automatic priority", final[0])
        groups = json.loads(final[1].split("Group 2 (successful trajectories)\n\n", 1)[1])
        self.assertEqual([len(group["edits"]) for group in groups], [5, 5])
        self.assertIn("Prioritize concrete rules", ranking[0])
        for system, user in requests:
            self.assertNotRegex(system, r"(?i)generaliz|prevalent.pattern|common failure|broadly applicable|generality")
            self.assertNotRegex(user, r"(?i)failure-driven, high priority|success-driven, lower priority")

    def test_state_transitions_and_ledger_feedback(self):
        from report_refresh_env.grouped import public_interface

        for env, iid, control in (("tank", "TK01", "valve"), ("queue_editor", "Q01", "key"),
                                  ("rail_junction", "R01", "key")):
            adapter = load_adapter(env, DATA[env])
            records = {row["id"]: row for row in adapter.training(iid)}
            for rollout, messages in history(env, adapter, iid):
                with self.subTest(env=env, trace=rollout["id"]):
                    row = records[rollout["id"]]
                    self.assertEqual(json.loads(messages[0]["content"]), {k: row[k] for k in ("initial", "goal", "budget")})
                    self.assertEqual((rollout["n_turns"], rollout["hard"]), (len(row["steps"]), row["reward"]))
                    self.assertEqual(len(messages), len(row["steps"]) + 2)
                    for message, step in zip(messages[1:-1], row["steps"]):
                        self.assertEqual(json.loads(message["action"]), {"before": step["before"], control: step[control]})
                        self.assertEqual(json.loads(message["env_feedback"]), {"after": step["after"]})
                    self.assertEqual(json.loads(messages[-1]["content"]), {"historical_outcome": {"reward": row["reward"]}})

        ledger = load_adapter("grouped_ledger", DATA["grouped_ledger"])
        native = public_interface()
        self.assertEqual(json.loads(ledger.public_rules("R01")), {k: native[k] for k in ("common_instructions", "tools")})
        rows = {r["id"]: r for r in ledger.training("R01")}
        for rollout, messages in history("grouped_ledger", ledger, "R01"):
            terminal = rows[rollout["id"]]["terminal"]
            self.assertEqual(rollout["soft"], terminal["necessary_output_process_score"])
            self.assertEqual(rollout["hard"], int(terminal["task_success"]))
            self.assertEqual(json.loads(messages[-1]["content"]), {"historical_outcome": terminal})

    def test_reflection_answer_boundaries(self):
        with patch.object(sys, "path", [str(ROOT / ".deps/SkillOpt"), *sys.path]):
            from .reflection_batches import reflection_json

        draft = '{"patch":{"edits":[]}}'
        final = {"patch": {"edits": [{"op": "append", "content": "Keep literal <think> and </think> tags."}]}}
        answer = json.dumps(final)
        for text in (answer, f"```json\n{answer}\n```",
                     f"<think>{draft}</think>\n{answer}", f"{draft}\n</think>\n{answer}"):
            with self.subTest(text=text):
                self.assertEqual(reflection_json(text), final)
        for text in (f"<think>{draft}", f"<think>{draft}</think><think>{draft}",
                     f"<think>{draft}</think></think>{draft}"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                reflection_json(text)
        self.assertIsNone(reflection_json(f"<think>{draft}</think>"))

    def test_resume_only_unresolved_batch(self):
        with patch.object(sys, "path", [str(ROOT / ".deps/SkillOpt"), *sys.path]):
            from .reflection_batches import apply_skill_edits, backend
            from .run import train, write_json

        args = SimpleNamespace(model="fixture", base_url="http://fixture.invalid/v1", workers=2,
                               seed=7, edit_budget=4, minibatch=1)
        heading = "Shared public task instructions"
        invalid = {"op": "insert_after", "target": heading, "content": "Misplaced rule"}
        recovering = False

        def send(client, request, **kwargs):
            system, user = [m["content"] for m in json.loads(request.content)["messages"]]
            self.assertIn("using only append edits", system)
            finish = "stop"
            if "### Trajectory" not in user:
                reply = {"edits": [invalid]}  # The merger must fall back to the valid input edits.
            elif "(id=R-fail)" in user and not recovering:
                reply, finish = {"patch": {"edits": []}}, "length"
            elif "(id=R-fail)" in user and "Previous response:" not in system:
                reply = {"patch": {"edits": [invalid]}}
            else:
                edits = [] if "(id=no_op)" in user else [{"op": "append", "content": "Learned rule."}]
                reply = {"patch": {"edits": edits}}
            content = json.dumps(reply)
            if "(id=case_3)" in user:
                # A fenced draft in the reasoning would win the upstream parser's first match.
                content = '<think>\n```json\n{"patch":{"edits":[]}}\n```\n</think>\n' + content
            return httpx.Response(200, request=request, json={
                "id": "test", "object": "chat.completion", "created": 1, "model": "fixture",
                "choices": [{"index": 0, "message": {"role": "assistant", "content": content},
                             "finish_reason": finish}],
                "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}})

        with tempfile.TemporaryDirectory() as tmp, patch.object(httpx.Client, "send", send), patch.object(backend.time, "sleep"):
            root = Path(tmp)
            prepared, frozen = root / "prepared", root / "frozen"
            rows = []
            for ident, hard in (("R-fail", 0), ("no_op", 0), ("case_3", 1)):
                rows.append({"id": ident, "hard": hard, "target_system_prompt": heading})
                write_json(prepared / "predictions" / ident / "conversation.json",
                           [{"role": "user", "content": "Historical observation."}])
            write_json(prepared / "rollouts.json", rows)
            with self.assertRaisesRegex(RuntimeError, "Unresolved reflection batches"):
                train(args, prepared, frozen, "fixture")
            self.assertFalse(frozen.exists())
            stage, = (p for p in root.glob(".skillopt-*") if p.is_dir())
            self.assertEqual(len(list((stage / "patches").glob("*.json"))), 2)
            recovering = True
            with self.assertWarnsRegex(UserWarning, "using fallback"):
                train(args, prepared, frozen, "fixture")
            attempts = {}
            for path in (frozen / "reflection_attempts").glob("*.jsonl"):
                entries = [json.loads(line) for line in path.read_bytes().splitlines()]
                attempts[entries[0]["training_ids"][0]] = entries
            self.assertEqual([e["status"] for e in attempts["R-fail"]], ["failed"] * 4 + ["accepted"])
            self.assertEqual([e["finish_reason"] for e in attempts["R-fail"][:3]], ["length"] * 3)
            self.assertEqual([len(attempts[k]) for k in ("no_op", "case_3")], [1, 1])
            self.assertIn("<think>", attempts["case_3"][0]["content"])
            success_patch = json.loads((frozen / "patches/minibatch_succ_000.json").read_bytes())
            self.assertEqual(success_patch["patch"]["edits"], [{"op": "append", "content": "Learned rule."}])
            self.assertEqual(len(list((frozen / "patches").glob("*.json"))), 3)
            self.assertEqual(json.loads((frozen / "frozen.json").read_bytes())["model_usage"]["analyst"]["calls"], 7)
            self.assertNotIn("Misplaced rule", (frozen / "SKILL.md").read_text())
            text, report = apply_skill_edits("Old rule", {"edits": [
                {"op": "replace", "target": "Old rule", "content": "New rule"},
                {"op": "insert_after", "target": "Old rule", "content": "Stale insertion"}]})
            self.assertEqual(text, "New rule")
            self.assertEqual(report[-1]["status"], "skipped_stale_target")

    def test_sequential_training(self):
        data = DATA["mail"]
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "mail/MX01"
            log = Path(tmp) / "analysts.jsonl"
            subprocess.run([sys.executable, "-X", "utf8", "-m", "skillopt_bench.test_integration",
                            "train", "mail", "--instance", "MX01", "--data", str(data), "--rounds", "5",
                            "--out", tmp, "--base-url", "http://fixture.invalid/v1"], check=True, cwd=ROOT,
                           env={**os.environ, "SKILLOPT_FIXTURE_ANALYST_LOG": str(log)})
            frozen = folder / "frozen"
            rounds = json.loads((frozen / "rounds.json").read_bytes())
            prompts = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
            self.assertEqual([r["edit_budget"] for r in rounds], [4, 3, 3, 2, 2])
            prior = b""
            seen = []
            for r in rounds:
                self.assertEqual(len(r["training_ids"]), 4)
                self.assertEqual(r["successes"], 2)
                self.assertLessEqual(r["applied_edits"], r["edit_budget"])
                self.assertLessEqual(r["selected_edits"], r["edit_budget"])
                self.assertEqual(r["input_sha256"], hashlib.sha256(prior).hexdigest())
                for task_id in r["training_ids"]:
                    matching = [prompt for prompt in prompts if f"(id={task_id})" in prompt]
                    self.assertEqual(len(matching), 1)
                    self.assertTrue(matching[0].startswith("## Current Skill\n" + prior.decode() + "\n\n## "))
                seen.extend(r["training_ids"])
                prior = (frozen / "rounds" / f"{r['round']:02d}" / "SKILL.md").read_bytes()
                self.assertEqual(r["output_sha256"], hashlib.sha256(prior).hexdigest())
            self.assertCountEqual(seen, [f"H{i:02d}" for i in range(1, 21)])
            self.assertEqual(prior, (frozen / "SKILL.md").read_bytes())
            self.assertFalse((folder / "test").exists())

    def test_published_environments(self):
        with tempfile.TemporaryDirectory() as tmp:
            for env, instance in (("mail", "MX01"), ("order", "OD01"), ("routing", "CO01"), ("hotel", "HT01"),
                                  ("pr", "PR01"), ("puzzle", "P01"), ("workflow", "W12"),
                                  ("gb", "GB01"), ("mr", "MR01"), ("ol", "OL01"), ("tank", "TK01"),
                                  ("queue_editor", "Q01"), ("rail_junction", "R01"), ("grouped_ledger", "R01"),
                                  ("component_upgrade", "CU01"), ("floor_plan", "FP01")):
                with self.subTest(env=env):
                    for phase in ("train", "eval"):
                        subprocess.run([sys.executable, "-X", "utf8", "-m", "skillopt_bench.test_integration",
                                        phase, env, "--instance", instance, "--out", tmp,
                                        "--base-url", "http://fixture.invalid/v1"], cwd=ROOT, check=True,
                                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
                    out = Path(tmp) / env / instance
                    manifest = json.loads((out / "prepared/manifest.json").read_bytes())
                    self.assertEqual((manifest["count"], manifest["successes"]), (20, 10))
                    self.assertTrue(json.loads((out / "frozen/update.json").read_bytes())["applied"])
                    result = json.loads((out / "test/metrics.json").read_bytes())
                    legal = env in INTERACTIVE
                    self.assertEqual(result["answer_protocol"], "multi-select-legal-action-v1" if legal else "single-chat-thinking-v1")
                    self.assertEqual(result["physical_api_requests"], result["test_model_calls"] * (2 if legal else 1))
                    self.assertEqual(result["total"], 12)
                    self.assertEqual(len(list((out / "test/cases").glob("*/episode.json"))), 12)


if __name__ == "__main__":
    fixture_worker()
