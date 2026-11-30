"""Frozen test12 construction and serial adapter checks with mock responses only."""
from contextlib import redirect_stdout
from io import StringIO
import itertools
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

from parallel_review_env.build_test12 import SPECS, audit_dataset, build, file_hashes
from parallel_review_env.core import Session
from parallel_review_env.run_test12 import run_batch
from parallel_review_env.tests.test_model_adapter import fake_health, raw_for


class Test12Checks(unittest.TestCase):
    def setUp(self):
        root = Path(os.environ.get("PR01_TEST_TMPDIR", Path(__file__).resolve().parents[5])).resolve()
        self.temp = tempfile.TemporaryDirectory(prefix=".pr01-suite-", dir=root)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.data = build(self.root / "data")

    def test_frozen_design_and_no_learning_trajectories(self):
        report = audit_dataset(self.data)
        self.assertTrue(report["passed"])
        self.assertEqual(report["unique_required_sets"], 12)
        self.assertEqual(report["learning_trajectories"], 0)
        self.assertFalse(list(self.data.rglob("*trajector*")))
        with self.assertRaises(FileExistsError):
            build(self.data)

    def test_all_reference_orders_and_early_rejection_is_incomplete(self):
        answers = json.loads((self.data / "private/answers.json").read_bytes())
        count = 0
        for ident, answer in answers.items():
            case = json.loads((self.data / "private/cases" / (ident + ".json")).read_bytes())
            app = case["application"]["application_id"]
            checks = [x["check_id"] for x in answer["checks"]]
            for order in itertools.permutations(checks):
                s = Session(case)
                for c in order:
                    s.step("inspect", {"application_id": app, "check_id": c})
                s.step("submit_report", {"application_id": app, "report": answer})
                self.assertTrue(s.evaluation()["task_success"])
                count += 1
            if answer["decision"] == "request_changes":
                bad = next(x for x in answer["checks"] if x["finding"] != "consistent")
                s = Session(case)
                s.step("inspect", {"application_id": app, "check_id": bad["check_id"]})
                s.step("submit_report", {"application_id": app, "report": {"checks": [bad], "decision": "request_changes"}})
                self.assertFalse(s.evaluation()["task_success"])
        self.assertEqual(count, 386)

    def test_changed_frozen_material_is_rejected(self):
        p = self.data / "private/cases/Q01.json"
        p.write_bytes(p.read_bytes() + b" ")
        with self.assertRaises(ValueError):
            audit_dataset(self.data)

    def test_full_twelve_case_mock_batch_preserves_inputs_and_hides_rewards(self):
        answers = json.loads((self.data / "private/answers.json").read_bytes())
        by_app = {}
        for ident, answer in answers.items():
            case = json.loads((self.data / "private/cases" / (ident + ".json")).read_bytes())
            by_app[case["application"]["application_id"]] = (ident, answer)
        posted, counts = [], {}

        def transport(path, request=None):
            if request is None:
                return 200, json.dumps(fake_health()).encode()
            initial = json.loads(request["messages"][1]["content"].removeprefix("Initial observation: "))
            self.assertNotIn("feedback_contract", initial)
            app = initial["application"]["application_id"]
            ident, report = by_app[app]
            index = counts.get(ident, 0)
            for message in request["messages"][3::2]:
                event = json.loads(message["content"].removeprefix("Observation："))
                self.assertNotIn("reward", event)
                self.assertNotIn("task_success", event)
            if index < len(report["checks"]):
                call = {"tool": "inspect", "arguments": {"application_id": app, "check_id": report["checks"][index]["check_id"]}}
            else:
                call = {"tool": "submit_report", "arguments": {"application_id": app, "report": report}}
            counts[ident] = index + 1
            posted.append(request)
            return 200, json.dumps(raw_for("offline mock</think>" + json.dumps(call))).encode()

        original_hashes = file_hashes(self.data)
        args = SimpleNamespace(data=self.data, out=self.root / "run", dry_run=False)
        with redirect_stdout(StringIO()):
            run_batch(args, transport=transport, guard=lambda h: {"offline_mock": True},
                      token_counter=lambda msgs: 100, source="offline_mock_transport")
        metrics = json.loads((args.out / "METRICS.json").read_bytes())
        self.assertEqual(metrics["correct"], 12)
        self.assertEqual(metrics["actual_model_calls"], 0)
        self.assertEqual(metrics["model_responses"], 56)
        self.assertEqual(len(posted), 56)
        self.assertEqual(file_hashes(self.data), original_hashes)
        self.assertEqual(len(list((args.out / "actual_trajectories").glob("*.md"))), 12)
        self.assertTrue((args.out / "ARCHIVE.json").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
