"""Self-contained synthetic driver checks; no private dataset, network or GPU."""
import contextlib
from dataclasses import asdict
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from skill_experiments.model import ContextLimit, RecordedModel, Settings, save
from workflow_dependency_env import command, load_mechanism, make_task
from workflow_dependency_env.adapter import SuiteAdapter
from workflow_dependency_env.cli import audit_output, execute, load_config, preflight, validate_data, verify_manifest
from workflow_dependency_env.core import shortest_plan
from workflow_dependency_env.runner import CONDITIONS, Runner, audit_run, read, sha
from workflow_dependency_env.runtime_guard import GuardedTransport


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.data, self.out = self.base / "data", self.base / "output"
        self.iids = ["W11", "W12"]
        save(self.data / "public/INDEX.json", [{"instance": i} for i in self.iids])
        save(self.data / "public/TRAINING_SHARED.json", {"synthetic": True})
        for iid in self.iids:
            rows = [{"id": f"R{i:02d}", "terminal": {"task_success": i <= 10}, "synthetic": True} for i in range(1, 21)]
            body = "".join(json.dumps(r) + "\n" for r in rows)
            save(self.data / "public/instances" / iid / "TRAINING20.jsonl", body)
            save(self.data / "public/instances" / iid / "TRAINING_CONTRACT.json", {"trajectory_sha256": hashlib.sha256(body.encode()).hexdigest()})
            save(self.data / "private" / iid / "MECHANISM.json", load_mechanism(iid))
            tasks = [make_task(iid, "T01", list("CDF"), "local:G", "synthetic"),
                     make_task(iid, "T02", [], "V", "synthetic")]
            save(self.data / "private" / iid / "TEST_TASKS.json", tasks)
            save(self.data / "evaluation" / iid / "QUESTIONS_12.json", [{"id": t["id"]} for t in tasks])
        self.adapter = SuiteAdapter(self.data)
        self.settings = Settings()
        self.config = {"instances": self.iids, "conditions": [c for c in CONDITIONS if c != "trace2skill"], "settings": asdict(self.settings)}

    def exercise(self, mode="complete", conditions=None):
        selected = {**self.config, "conditions": conditions or self.config["conditions"]}
        def counter(messages):
            body = json.loads(messages[1]["content"])
            return 32700 if mode == "context" and body.get("reference_context", {}).get("kind") == "skill" else 99
        def transport(payload, meta):
            if mode == "fatal":
                raise OSError("synthetic uncertain response")
            if meta["phase"] == "induction":
                final = "\n```markdown\nSynthetic first skill " + meta["instance"] + "/" + meta["trace"] + "\n```\n"
                bad = mode == "incomplete" and meta["trace"] in ("all20", "R02")
            else:
                body = json.loads(payload["messages"][1]["content"])
                self.assertNotIn("trajectories", body)
                self.assertNotIn("backend_transition_author_only", json.dumps(payload["messages"]))
                q = next(q for q in self.adapter.questions(meta["instance"]) if q["id"] == meta["case"])
                task = self.adapter.session(meta["instance"], q).task
                plan = shortest_plan(load_mechanism(meta["instance"]), set(task["initial_nodes"]), task["goal_key"])
                final = json.dumps(command(plan[meta["step"] - 1], task["work_order_id"], task["goal_key"]))
                bad = False
            return {"model": self.settings.model, "usage": {"prompt_tokens": counter(payload["messages"]), "completion_tokens": 1,
                    "total_tokens": counter(payload["messages"]) + 1}, "choices": [{"finish_reason": "length" if bad else "stop",
                    "message": {"content": "<think>unfinished" if bad else "<think>synthetic only</think>" + final}}]}
        self.out.mkdir()
        model = RecordedModel(self.out, self.settings, counter, transport)
        runner = Runner(self.adapter, model, self.out, selected)
        with contextlib.redirect_stdout(io.StringIO()):
            runner.run()
        return selected, model, runner

    def test_four_conditions_dynamic_counts_and_exact_replay(self):
        config, model, runner = self.exercise()
        self.assertEqual(len(runner.case_rows), 16)
        self.assertEqual(sum(r["phase"] == "induction" for r in model.calls), 42)
        self.assertTrue(all(r["success_and_optimal"] for r in runner.case_rows))
        self.assertEqual(audit_run(self.adapter, self.out, config)["cases_replayed"], 16)
        self.assertTrue((self.out / "conditions/qwen_one/instances/W12/SKILL.md").read_bytes().startswith(b"\n```markdown"))
        self.assertEqual(read(self.out / "AGGREGATE.json")["none"]["tested"], 4)

    def test_incomplete_skills_preserved_and_never_used_or_retried(self):
        config, model, runner = self.exercise("incomplete", ["qwen_one", "qwen_twenty"])
        self.assertEqual(len(model.calls), 42)
        self.assertEqual(runner.case_rows, [])
        self.assertTrue(all(s["status"] == "skipped_extraction_failed" for states in runner.results.values() for s in states.values()))
        self.assertFalse((self.out / "conditions/qwen_twenty/instances/W12/SKILL.md").exists())
        self.assertEqual(len(list((self.out / "conditions/qwen_twenty/instances/W12/individual").glob("*.md"))), 19)
        self.assertTrue(audit_run(self.adapter, self.out, config)["passed"])

    def test_large_skill_skips_without_truncation(self):
        config, model, runner = self.exercise("context", ["qwen_one", "qwen_twenty"])
        self.assertEqual(len(model.calls), 42)
        self.assertEqual(runner.case_rows, [])
        self.assertTrue(all(s["status"] == "skipped_context_limit" for states in runner.results.values() for s in states.values()))
        self.assertTrue(audit_run(self.adapter, self.out, config)["passed"])

    def test_all_contexts_skipped_still_audit_with_zero_calls(self):
        self.out.mkdir()
        config = {**self.config, "conditions": ["none"]}
        model = RecordedModel(self.out, self.settings, lambda _: 32700, lambda *_: self.fail("Unexpected POST"))
        with contextlib.redirect_stdout(io.StringIO()):
            Runner(self.adapter, model, self.out, config).run()
        self.assertEqual(audit_run(self.adapter, self.out, config)["calls_checked"], 0)
        self.assertEqual(read(self.out / "AGGREGATE.json")["none"]["tested"], 0)

    def test_uncertain_transport_has_one_attempt_and_preserves_ledger(self):
        with self.assertRaisesRegex(OSError, "uncertain"):
            self.exercise("fatal", ["none"])
        self.assertEqual(len(read(self.out / "CALL_LEDGER.json")), 1)
        state = read(self.out / "calls/000001/CALL_STATE.json")
        self.assertEqual(state["attempt"], 1)
        self.assertEqual(state["status"], "failed_or_uncertain_no_retry")

    def test_growing_history_stops_before_post(self):
        counter = lambda messages: 32700 if len(messages) > 2 else 99
        model = RecordedModel(self.out, self.settings, counter, lambda *_: self.fail("Unexpected POST"))
        with self.assertRaises(ContextLimit):
            model.generate([{"role": "user", "content": "x"}] * 4, self.settings.test_tokens, {})
        self.assertEqual(model.calls, [])

    def test_raw_response_tamper_rejected(self):
        config, _, _ = self.exercise(conditions=["none"])
        path = self.out / "calls/000001/final.txt"
        path.write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "response mismatch"):
            audit_run(self.adapter, self.out, config)

    def test_report_tamper_rejected(self):
        config, _, _ = self.exercise(conditions=["none"])
        aggregate = read(self.out / "AGGREGATE.json")
        aggregate["none"]["correct"] = -1
        save(self.out / "AGGREGATE.json", aggregate)
        with self.assertRaisesRegex(RuntimeError, "Aggregate metrics"):
            audit_run(self.adapter, self.out, config)

    def config_file(self):
        path = self.base / "config.json"
        config = read(Path(__file__).resolve().parent.parent / "configs/run.example.json")
        config.update(data="data", out="output", model_path="model", instances=list(reversed(self.iids)), conditions=["qwen_one", "none"])
        save(path, config)
        return path

    def test_config_paths_and_canonical_order(self):
        config = load_config(self.config_file())
        self.assertEqual(config["data"], str(self.data.resolve()))
        self.assertEqual(config["instances"], self.iids)
        self.assertEqual(config["conditions"], ["none", "qwen_one"])
        self.assertEqual(sum(c["questions"] for c in validate_data(config)[2].values()), 4)

    def test_old_mechanism_rejected_before_service_or_tokenizer(self):
        config = self.config_file()
        old = load_mechanism("W12")
        old["rule"]["G"] = ["F"]
        save(self.data / "private/W12/MECHANISM.json", old)
        with patch("workflow_dependency_env.runtime_guard.snapshot") as service, patch("workflow_dependency_env.cli.real_counter") as tokenizer:
            with self.assertRaisesRegex(ValueError, "Dataset mechanism differs"):
                preflight(config, self.base / "receipt.json")
            service.assert_not_called()
            tokenizer.assert_not_called()

    def test_frozen_input_change_rejected(self):
        file = self.data / "public/INDEX.json"
        frozen = {str(file): sha(file)}
        verify_manifest(frozen)
        save(file, [])
        with self.assertRaisesRegex(RuntimeError, "changed"):
            verify_manifest(frozen)

    def test_guard_waits_for_resources_but_dispatches_only_once(self):
        delegate = unittest.mock.Mock(return_value=b"raw")
        verify = unittest.mock.Mock()
        policy = {"post_response_yield_seconds": 0, "max_resource_wait_seconds": 30, "wait_seconds": 1}
        guard = GuardedTransport(delegate, {"resource_policy": policy}, {"test": {}}, self.out, verify)
        snap = {"health": {"max_output_tokens": 4096}, "memory_ready": False}
        with patch("workflow_dependency_env.runtime_guard.snapshot", side_effect=[snap, {**snap, "memory_ready": True}]), patch("workflow_dependency_env.runtime_guard.time.sleep"):
            self.assertEqual(guard({"max_tokens": 4096}, {"endpoint": "test"}), b"raw")
        self.assertEqual(delegate.call_count, 1)
        self.assertEqual(verify.call_count, 2)
        self.assertTrue(read(self.out / "dispatches/000001.json")["no_retry"])

    def test_run_rejects_existing_output(self):
        path = self.config_file()
        config = load_config(path)
        receipt = self.base / "receipt.json"
        save(receipt, {"passed": True, "config": config, "config_path": str(path.resolve()), "frozen_inputs": {}, "service_pins": {"test": {}, "extraction": {}}})
        self.out.mkdir()
        with patch("workflow_dependency_env.runtime_guard.snapshot"), patch("workflow_dependency_env.cli.real_counter", return_value=lambda _: 99):
            with self.assertRaises(FileExistsError):
                execute(path, receipt)

    def test_preflight_run_and_standalone_audit_without_service_calls(self):
        path, receipt = self.config_file(), self.base / "receipt.json"
        source = read(path)
        source["conditions"] = ["none"]
        save(path, source)
        (self.base / "model").mkdir()
        save(self.base / "model/tokenizer_config.json", {"synthetic": True})
        def transport(payload, meta):
            q = next(q for q in self.adapter.questions(meta["instance"]) if q["id"] == meta["case"])
            task = self.adapter.session(meta["instance"], q).task
            plan = shortest_plan(load_mechanism(meta["instance"]), set(task["initial_nodes"]), task["goal_key"])
            final = json.dumps(command(plan[meta["step"] - 1], task["work_order_id"], task["goal_key"]))
            return {"model": self.settings.model, "usage": {"prompt_tokens": 99, "completion_tokens": 1, "total_tokens": 100},
                    "local_runtime": {"physical_gpu_index": 0, "physical_gpu_uuid": source["endpoints"]["test"]["gpu_uuid"],
                                      "enable_thinking": True, "effective_top_k": 20, "max_output_tokens": payload["max_tokens"]},
                    "choices": [{"finish_reason": "stop", "message": {"content": "<think>synthetic</think>" + final}}]}
        snap = {"identity": {}, "health": {"max_output_tokens": 4096}, "memory_ready": True}
        with patch("workflow_dependency_env.runtime_guard.snapshot", return_value=snap), patch("workflow_dependency_env.cli.real_counter", return_value=lambda _: 99), patch("workflow_dependency_env.cli.HttpTransport", return_value=transport) as http, patch("workflow_dependency_env.runtime_guard.time.sleep"), contextlib.redirect_stdout(io.StringIO()):
            result = preflight(path, receipt)
            self.assertEqual(result["new_model_calls"], 0)
            http.assert_not_called()
            self.assertEqual(execute(path, receipt)["cases_replayed"], 4)
        self.assertEqual(read(self.out / "RUN_STATE.json")["state"], "complete")
        self.assertTrue((self.out / "evidence.zip").is_file())
        self.assertTrue(audit_output(self.out)["passed"])

    def test_cli_fatal_preserves_first_uncertain_attempt(self):
        path, receipt = self.config_file(), self.base / "receipt.json"
        source = read(path)
        source["conditions"] = ["none"]
        save(path, source)
        config = load_config(path)
        save(receipt, {"passed": True, "config": config, "config_path": str(path.resolve()), "frozen_inputs": {}, "service_pins": {"test": {}}})
        delegate = unittest.mock.Mock(side_effect=OSError("synthetic disconnected"))
        snap = {"health": {"max_output_tokens": 4096}, "memory_ready": True}
        with patch("workflow_dependency_env.runtime_guard.snapshot", return_value=snap), patch("workflow_dependency_env.cli.real_counter", return_value=lambda _: 99), patch("workflow_dependency_env.cli.HttpTransport", return_value=delegate), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(OSError):
                execute(path, receipt)
        self.assertEqual(delegate.call_count, 1)
        self.assertTrue(read(self.out / "FATAL.json")["no_retry_or_resume"])
        self.assertEqual(read(self.out / "RUN_STATE.json")["state"], "failed_or_uncertain_no_retry")
        with self.assertRaisesRegex(RuntimeError, "completed run"):
            audit_output(self.out)


if __name__ == "__main__":
    unittest.main()
