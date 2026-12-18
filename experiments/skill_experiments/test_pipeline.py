"""Six-condition regression with self-contained OFFLINE_ONLY mail/PR01 fixtures."""
from __future__ import annotations

import json
from pathlib import Path
import unittest

from .adapters import MailAdapter, create_adapter, read
from .audit import audit_run
from .model import ContextLimit, Settings, hashes
from .pipeline import CONDITIONS
from .pipeline_test_support import OfflinePipeline as Pipeline
from .pipeline_test_support import mail_fixture, pr01_fixture, reference_text, response, temporary_directory, offline


class FakeTraceExtractor:
    """Orchestration test double; real upstream is tested separately, never scored."""
    def extract(self, adapter, instance, folder, model):
        from .public_rules import skill_rules
        from .trace2skill import analysis_messages
        messages = analysis_messages(adapter.analysis_messages(adapter.training(instance)[0]), skill_rules(adapter, instance))
        model.generate(messages, model.settings.extraction_tokens,
                       {"endpoint": "extraction", "instance": instance, "condition": "trace2skill", "phase": "analysis/" + adapter.training_id(adapter.training(instance)[0])})
        return "# Offline trace-extraction stub\n"


class PipelineChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = temporary_directory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.base = Path(cls.temp.name)
        cls.pr01 = pr01_fixture(cls.base / "pr01", questions=3)
        cls.mail = mail_fixture(cls.base / "mail", questions=2)

    def setUp(self):
        guard = offline()
        guard.__enter__()
        self.addCleanup(guard.__exit__, None, None, None)

    def pipeline(self, name, suffix, conditions=None, fail_last_skill=False):
        adapter = MailAdapter(self.mail) if name == "mail" else create_adapter("pr01_suite", self.pr01)
        post_calls = []

        def transport(payload, metadata):
            post_calls.append(metadata)
            if metadata["endpoint"] == "extraction":
                if fail_last_skill and metadata["phase"].endswith(("H20", "R20")):
                    return response("", payload["max_tokens"], closed=False)
                return response("# Literal mock skill\r\n  Keep these bytes.\r\n", payload["max_tokens"])
            return response(reference_text(adapter, metadata), payload["max_tokens"])

        pipeline = Pipeline(adapter, self.base / suffix, Settings(), lambda m: 17, transport,
                            conditions=conditions, trace_extractor=FakeTraceExtractor())
        return pipeline, post_calls

    def test_same_six_condition_engine_on_one_step_mail_and_multi_step_pr01(self):
        for name, expected_questions in (("mail", 2), ("pr01", 3)):
            pipeline, posted = self.pipeline(name, "all_" + name)
            results = pipeline.run()
            for conditions in results.values():
                self.assertEqual(set(conditions), set(CONDITIONS))
                for result in conditions.values():
                    self.assertEqual(result["status"], "complete")
                    self.assertEqual(result["correct"], expected_questions)
            audit = read(pipeline.out / "AUDIT.json")
            self.assertTrue(audit["passed"])
            self.assertEqual(audit["cases_replayed"], expected_questions * 6)
            self.assertEqual(read(pipeline.out / "COMPLETE.json")["actual_model_calls"], 0)
            self.assertTrue(all(row["step"] == 1 for row in posted if row["endpoint"] == "test") if name == "mail" else
                            any(row.get("step", 0) > 1 for row in posted))

    def test_prepare_keeps_private_grader_outside_results(self):
        pipeline, _ = self.pipeline("mail", "public_snapshot", ["direct"])
        pipeline.run(prepare_only=True)
        public = pipeline.out / "provenance/data"
        manifest = read(pipeline.out / "manifest.json")
        answer = "instances/MX01/test12/author/answer_key.json"
        self.assertIn(answer, manifest["evaluator_data_sha256"])
        self.assertNotIn(answer, manifest["data_sha256"])
        self.assertFalse((public / answer).exists())
        self.assertTrue((public / "instances/MX01/training20/trajectories.jsonl").is_file())
        self.assertTrue((self.mail / answer).is_file())

    def test_board_suite_prepares_before_any_model_request(self):
        from .published_benchmarks import DATA
        run = Pipeline(create_adapter("puzzle", DATA["puzzle"]), self.base / "puzzle",
                       Settings(), lambda _: 17, None, conditions=["direct"])
        run.run(prepare_only=True)
        self.assertEqual(len(run.instances), 12)
        self.assertEqual(run.model.calls, [])
        sources = read(run.out / "manifest.json")["environment_sources_sha256"]
        import state_transition_protocol
        from hashlib import sha256
        protocol = Path(state_transition_protocol.__file__)
        self.assertEqual(sources[str(protocol)], sha256(protocol.read_bytes()).hexdigest())
        self.assertEqual((run.out / "provenance/environment_code/state_transition_protocol.py").read_bytes(),
                         protocol.read_bytes())
        self.assertTrue(any(Path(path).name == "P01.json" for path in sources))
        self.assertFalse((run.out / "provenance/environment_code/P01.json").exists())
        self.assertFalse((run.out / "provenance/data/P01/private/answers.json").exists())

    def test_prepare_uses_no_transport_and_reports_dynamic_test_counts(self):
        for name, count in (("mail", 2), ("pr01", 3)):
            pipeline, posted = self.pipeline(name, "prepare_" + name)
            pipeline.run(prepare_only=True)
            self.assertEqual(posted, [])
            self.assertEqual(len(read(pipeline.out / "PREFLIGHT.json")["fixed_requests"]), 3 * count + 41)

    def test_incomplete_individual_skill_skips_tests_without_partial_fallback(self):
        pipeline, posted = self.pipeline("mail", "incomplete", ["qwen_twenty", "direct"], fail_last_skill=True)
        results = pipeline.run()["MX01"]
        self.assertEqual(results["qwen_twenty"]["status"], "extraction_failed")
        self.assertEqual(results["qwen_twenty"]["skipped_tests"], 2)
        self.assertEqual(results["direct"]["correct"], 2)
        self.assertEqual(sum(x["endpoint"] == "extraction" for x in posted), 20)
        self.assertFalse(any(x["endpoint"] == "test" and x["condition"] == "qwen_twenty" for x in posted))

    def test_context_failure_happens_before_generation(self):
        pipeline, posted = self.pipeline("mail", "overflow", ["direct"])
        pipeline.model.counter = lambda m: 32000
        with self.assertRaises(ContextLimit):
            pipeline.run()
        self.assertEqual(posted, [])
        self.assertTrue((pipeline.out / "FATAL.json").is_file())

    def test_existing_output_directory_is_never_modified(self):
        pipeline, _ = self.pipeline("mail", "existing", ["direct"])
        pipeline.out.mkdir()
        (pipeline.out / "sentinel.txt").write_text("preserve")
        before = hashes(pipeline.out)
        with self.assertRaises(FileExistsError):
            pipeline.run()
        self.assertEqual(hashes(pipeline.out), before)

    def test_raw_request_tampering_is_detected_by_replay(self):
        pipeline, _ = self.pipeline("mail", "tampered", ["direct"])
        pipeline.run()
        request = pipeline.out / "calls/000001/request.json"
        content = read(request)
        content["messages"][0]["content"] += " unrecorded instruction"
        request.write_text(json.dumps(content), encoding="utf-8")
        with self.assertRaises(AssertionError):
            audit_run(pipeline.out, lambda m: 17)

    def test_record_modes_and_public_input_gates_are_environment_specific(self):
        pr, mail = create_adapter("pr01_suite", self.pr01), MailAdapter(self.mail)
        self.assertEqual(pr.record_mode, "combined")
        self.assertEqual(mail.record_mode, "combined")
        self.assertEqual(sum(pr.success(row) for row in pr.training("PR01")), 10)
        self.assertEqual(sum(mail.success(row) for row in mail.training("MX01")), 10)
        self.assertNotIn("required_checks", json.dumps(pr.induction_messages("PR01")))
        self.assertNotIn("correct_label", json.dumps(mail.induction_messages("MX01")))

    def test_all_twelve_mail_instances_have_explicit_supported_label_provenance(self):
        mail = MailAdapter(mail_fixture(self.base / "mail_twelve", instances=[f"MX{i:02d}" for i in range(1, 13)]))
        self.assertEqual(len(mail.instances()), 12)
        for instance in mail.instances():
            self.assertEqual(sum(mail.success(row) for row in mail.training(instance)), 10)
        with self.assertRaises(ValueError):
            mail.success({"source": "actual_model_rollout", "synthetic": False, "is_real_model_rollout": True})


if __name__ == "__main__":
    unittest.main(verbosity=2)
