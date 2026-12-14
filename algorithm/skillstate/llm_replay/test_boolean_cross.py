"""Offline Boolean Predict Cross and first-proposal tests on public histories."""
from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from ..python_replay import prepare_suite
from ..python_replay.python_triples import catalog
from . import boolean_policy, l1_cross, prepare_event_suite, selection_policy
from . import synthesize_event_l2 as cli, synthesize_skills
from .test_replay import Model


def proposal(labels, bucket_id, conditions=("a AND b", "c OR d", "e AND f", "default")):
    branches = [dict(when=when, effect=label, supporting_buckets=[bucket_id])
                for when, label in zip(conditions, labels, strict=True)]
    return dict(rules=[dict(id="R1", event={"submitted": "*"}, branches=branches)], unresolved=[])


class BooleanCross(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        instances = [entry for entry in catalog() if entry[0] == "boolean"]
        prepare_suite.prepare(cls.root / "inputs", instances=instances)
        plans = prepare_event_suite.build_plan(cls.root, "predict_cross", boolean_no_replay=True,
                                              only_family="boolean")
        cls.jobs = {job["instance"]: job for job in plans}

    def test_complete_boolean_plan(self):
        from skill_experiments.family_inputs import FamilyInputs

        self.assertEqual(set(self.jobs), {f"{p}{i:02d}" for p in ("MX", "OD", "CO", "HT") for i in range(1, 13)})
        for iid, job in self.jobs.items():
            self.assertEqual((job["records"], job["training_cases"], job["groups"]), (20, 20, 1))
            self.assertEqual((job["protocol"], job["heldout_cases"]), ("classification", 12))
            self.assertTrue(job["no_replay"])
            self.assertFalse(job["reuse_l1"])
            self.assertEqual(job["algorithm"], selection_policy.BOOLEAN_VERSION)
            check = job["l1_verification"]
            self.assertEqual((check["algorithm"], check["prediction_target"]), (l1_cross.VERSION, "correct"))
            # One card per submitted label and outcome. Only the opposite
            # outcome of that same label can contribute cross reviews.
            steps = [row["steps"][0] for row in FamilyInputs("boolean", iid).histories]
            counts = Counter((s["action"]["label"], s["observation"]["correct"]) for s in steps)
            self.assertEqual(job["cards"], len(counts), iid)
            self.assertEqual(check["cross_members"], sum(counts[label, not ok] for label, ok in counts), iid)

    def test_writer_and_frozen_reference(self):
        for iid in ("MX01", "OD01", "CO01", "HT02"):
            with self.subTest(instance=iid):
                self.run_writer(iid)

    def run_writer(self, iid):
        from evaluation.baseline_suites import Suite
        from skill_experiments.family_inputs import FamilyInputs

        job = self.jobs[iid]
        inputs = FamilyInputs("boolean", iid)
        labels = inputs.histories[0]["initial_observation"]["options"]
        feedback = {r["id"] + "/submitted": (r["steps"][0]["action"]["label"],
                                             r["steps"][0]["observation"]["correct"])
                    for r in inputs.histories}
        outcomes = set(feedback.values())
        if iid == "HT02":
            self.assertEqual(len({label for label, _ in feedback.values()}), 3)
        counts = Counter()
        drafts = {}
        prompts = []

        class Capture(Model):
            def generate(self, prompt, budget, metadata, **kwargs):
                prompts.append(prompt)
                return super().generate(prompt, budget, metadata, **kwargs)

        def reply(data, meta):
            phase = meta["phase"]
            counts[phase] += 1
            bid = meta.get("bucket")
            if phase == "bucket_skill":
                self.assertEqual(set(data), {"submitted", "correct", "inputs"})
                drafts[bid] = data
                return {"skill": "Initial hypothesis."}
            if phase in ("l1_predict", "l1_cross_review"):
                label, correct = feedback[meta["record_id"]]
                self.assertEqual(data["submitted"], label)
                self.assertEqual(drafts[bid]["submitted"], label)
                if phase == "l1_predict":
                    self.assertEqual(set(data), {"skill", "input", "submitted"})
                    self.assertIs(drafts[bid]["correct"], correct)
                    # Paired cards need a rewrite solely because of the cross review.
                    paired = (label, not correct) in outcomes
                    return {"prediction": correct if meta["round"] or paired else None}
                self.assertEqual(set(data), {"skill", "input", "submitted", "correct"})
                self.assertIs(data["correct"], correct)
                self.assertIsNot(drafts[bid]["correct"], correct)
                verdict = "no_counterexample" if meta["round"] else "counterexample"
                return dict(verdict=verdict, claim="Candidate condition.", reason="Checked a and b.")
            if phase == "l1_predict_rewrite":
                self.assertEqual(len(data["in_bucket"]), len(drafts[bid]["inputs"]))
                for item in data["in_bucket"]:
                    self.assertIs(item["expected"], drafts[bid]["correct"])
                for item in data["cross_feedback"]:
                    self.assertIsNot(item["correct"], drafts[bid]["correct"])
                return {"skill": "Revised hypothesis."}
            self.assertEqual((phase, meta["round"]), ("propose", 0))
            self.assertEqual(data["allowed_labels"], labels)
            self.assertEqual(sum(len(b["inputs"]) for b in data["buckets"]), 20)
            for bucket in data["buckets"]:
                self.assertEqual(bucket["skill"], "Revised hypothesis.")
                self.assertEqual(bucket["inputs"], drafts[bucket["bucket_id"]]["inputs"])
            return proposal(labels, data["buckets"][0]["bucket_id"])

        out = self.root / iid
        argv = ["writer", iid, "--family", "boolean", "--l1-check", "predict_cross", "--no-replay",
                "--buckets", str(self.root / job["buckets"]), "--output", str(out),
                "--gpu", "0", "--port", "19210", "--workers", "1"]
        with patch.object(synthesize_skills, "model_factory", return_value=lambda _: Capture(reply)), \
                patch("sys.argv", argv):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        for prompt in prompts:
            self.assertTrue(prompt[0]["content"].startswith(inputs.pyramid_context))
            self.assertNotRegex(prompt[-1]["content"], r"reward|operation_status|thread_id|level_delta|H[01]\d")
        self.assertEqual(counts, dict(bucket_skill=job["cards"], l1_predict=40,
                                      l1_cross_review=2 * job["l1_verification"]["cross_members"],
                                      l1_predict_rewrite=job["cards"], propose=1))
        folder = out / "L2/boolean" / iid
        skill = prepare_event_suite.validate_library(folder, job).decode()
        receipt = cli.read(folder / "manifest.json")["l1_verification"]
        self.assertEqual(receipt["passed"], job["cards"])
        self.assertEqual(set(receipt["without_cross_evidence"]),
                         {bid for bid, draft in drafts.items()
                          if (draft["submitted"], not draft["correct"]) not in outcomes})
        self.assertEqual(skill, (folder / "SKILL.md").read_bytes().decode())
        self.assertIn("4. default -> " + labels[-1], skill)
        self.assertFalse(list(folder.rglob("verification.json")))
        self.assertFalse(list(folder.rglob("round-1")))
        suite = Suite("boolean", iid)
        case = next(iter(suite.questions))
        messages = suite.opening(case, "skill_state", skill, suite.session(case))
        self.assertEqual(json.loads(messages[-1]["content"])["reference_context"], dict(kind="skill", content=skill))

    def test_public_grammar_and_distinct_winners(self):
        labels = ["A", "B", "C", "D"]
        for prefix, mixed in [("MX", "(a AND b) OR c"), ("CO", "a OR (b AND c)"), ("HT", "a AND (b OR c)")]:
            _, validate = boolean_policy.proposal(prefix, [{"bucket_id": "B1"}], labels)
            value = proposal(labels, "B1", [mixed, "d OR e", "f", "default"])
            self.assertEqual(validate(value), value)
            _, checkout = boolean_policy.proposal("OD", [{"bucket_id": "B1"}], labels)
            with self.assertRaises(ValueError):
                checkout(value)
        for invalid in [proposal(["A", "B", "A", "D"], "B1"), proposal(labels, "unknown"),
                        proposal(labels, "B1", ["H01", "b AND c", "d OR e OR f", "default"]),
                        proposal(labels, "B1", ["a", "a AND c", "d OR e OR f", "default"]),
                        proposal(labels, "B1", ["default", "a OR b", "c AND d", "e OR f"])]:
            with self.assertRaises(ValueError):
                validate(invalid)
