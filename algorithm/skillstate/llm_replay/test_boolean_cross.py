"""Offline Boolean Predict Cross and first-proposal tests on public histories."""
from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from ..python_replay import l2_refinement as baseline
from ..python_replay import prepare_suite
from ..python_replay.bucket_skills import build_tasks, generate_instance
from ..python_replay.python_triples import catalog
from . import l1_cross, l1_prediction, l2_prompts, l2_refinement, prepare_event_suite, selection_policy
from . import synthesize_event_l2 as cli, synthesize_skills
from .test_replay import Model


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
            self.assertEqual((check["algorithm"], check["prediction_target"]), (l1_cross.BOOLEAN_VERSION, "correct"))
            # Every card predicts every record, with the card's own records scored separately.
            steps = [row["steps"][0] for row in FamilyInputs("boolean", iid).histories]
            counts = Counter((s["action"]["label"], s["observation"]["correct"]) for s in steps)
            self.assertEqual(job["cards"], len(counts), iid)
            self.assertEqual(check["cross_members"], len(steps) * (len(counts) - 1), iid)

    def test_mx01_blind_cross_scores_only_definite_predictions(self):
        from skill_experiments.family_inputs import FamilyInputs

        tasks = build_tasks(cli.read(self.root / self.jobs["MX01"]["buckets"]), "MX01")
        card = next(t for t in tasks if t["id"] == "MX01-001")
        others = l1_cross.siblings(tasks, family="boolean")[card["id"]]
        # The model predicts whether the submitted label wins, never the recorded feedback.
        predictions = {"H06/submitted": False, "H12/submitted": True,
                       "H01/submitted": True, "H03/submitted": False}

        def reply(data, meta):
            self.assertEqual(set(data), {"skill", "input", "submitted"})
            if meta["phase"] == "l1_predict":
                return {"prediction": False}
            self.assertEqual(meta["phase"], "l1_cross_predict")
            return {"prediction": predictions.get(meta["record_id"])}

        report = l1_prediction.predict_card(
            FamilyInputs("boolean", "MX01").pyramid_context, "MX01", card,
            "If c and d and f hold and e is false, select P3.", self.root / "mx-blind",
            lambda _: Model(reply), 0, l1_prediction.profile("boolean", "MX01"), siblings=others)
        draft = report["rounds"][0]
        self.assertFalse(draft["passed"])
        reviews = draft["cross_reviews"]
        h06 = reviews["H06/submitted"]
        self.assertEqual((h06["submitted"], h06["correct"], h06["prediction"], h06["verdict"]),
                         ("P1", False, False, "no_counterexample"))
        self.assertEqual(reviews["H01/submitted"]["verdict"], "no_counterexample")
        self.assertEqual(reviews["H03/submitted"]["verdict"], "counterexample")
        self.assertEqual(reviews["H12/submitted"]["verdict"], "counterexample")
        self.assertEqual(reviews["H04/submitted"]["verdict"], "unknown")
        self.assertEqual(draft["cross_counts"], dict(counterexample=2, no_counterexample=2, unknown=13))
        self.assertEqual(draft["cross_coverage"], dict(predicted=4, total=17))

    def test_payments_rule_is_rewritten_after_two_confirmed_core_examples(self):
        from skill_experiments.family_inputs import FamilyInputs

        tasks = build_tasks(cli.read(self.root / self.jobs["CO01"]["buckets"]), "CO01")
        card = next(t for t in tasks if t["id"] == "CO01-006")
        others = l1_cross.siblings(tasks, family="boolean")[card["id"]]
        original = "If condition a is true, then the team is @example/payments."
        revised = "If a and b are true, then the team is @example/payments."

        def reply(data, meta):
            if meta["phase"] == "l1_predict_rewrite":
                self.assertEqual([(r["submitted"], r["prediction"], r["correct"]) for r in data["cross_feedback"]],
                                 [("@example/core", False, True)] * 2)
                return revised
            self.assertEqual(set(data), {"skill", "input", "submitted"})
            path = data["input"]["path"]
            applies = path.startswith(("sdk/src/payments/", "sdk/tests/payments/"))
            if data["skill"] == revised:
                applies = applies and path.startswith("sdk/tests/")
            return {"prediction": data["submitted"] == "@example/payments" if applies else None}

        report = l1_prediction.predict_card(
            FamilyInputs("boolean", "CO01").pyramid_context, "CO01", card, original,
            self.root / "payments", lambda _: Model(reply), 1, l1_prediction.profile("boolean", "CO01"),
            siblings=others)
        self.assertEqual((report["members"], report["cross_members"]), (2, 18))
        first = report["rounds"][0]
        self.assertFalse(first["passed"])
        self.assertEqual({key for key, r in first["cross_reviews"].items() if r["verdict"] == "counterexample"},
                         {"H02/submitted", "H15/submitted"})
        self.assertEqual((report["selected_round"], report["passed"]), (1, True))
        self.assertGreater(report["rounds"][1]["cross_counts"]["unknown"], 0)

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
        if iid == "HT02":
            self.assertEqual(len({label for label, _ in feedback.values()}), 3)
        counts = Counter()
        drafts = {}
        prompts = []

        final = "## Notes for a new input\n\n- Check earlier matches first.\n- " + labels[0] + " remains possible.\n"

        class Capture(Model):
            def generate(model, prompt, budget, metadata, **kwargs):
                prompts.append(prompt)
                if metadata["phase"] in ("bucket_skill", "l1_predict_rewrite", "propose"):
                    self.assertIsNone(kwargs.get("response_format"))
                    self.assertNotRegex(prompt[1]["content"].rsplit("\n\n", 1)[0],
                                        r"(?i)JSON|fact_order|layout|one (short )?paragraph|150 words|in unresolved")
                else:
                    self.assertEqual(kwargs["response_format"]["type"], "json_schema")
                return super().generate(prompt, budget, metadata, **kwargs)

        def reply(data, meta):
            phase = meta["phase"]
            counts[phase] += 1
            bid = meta.get("bucket")
            if phase == "bucket_skill":
                self.assertEqual(set(data), {"submitted", "correct", "inputs"})
                drafts[bid] = data
                return "Initial hypothesis."
            if phase in ("l1_predict", "l1_cross_predict"):
                label, correct = feedback[meta["record_id"]]
                self.assertEqual(set(data), {"skill", "input", "submitted"})
                self.assertEqual(data["submitted"], label)
                target = drafts[bid]["submitted"]
                if phase == "l1_predict":
                    self.assertEqual(target, label)
                    self.assertIs(drafts[bid]["correct"], correct)
                    return {"prediction": correct}
                self.assertNotEqual((label, correct), (target, drafts[bid]["correct"]))
                # The initial draft excludes other labels. The narrower revision abstains.
                return {"prediction": False if not meta["round"] and label != target else None}
            if phase == "l1_predict_rewrite":
                self.assertEqual(len(data["in_bucket"]), len(drafts[bid]["inputs"]))
                for item in data["in_bucket"]:
                    self.assertIs(item["expected"], drafts[bid]["correct"])
                target = drafts[bid]["submitted"]
                self.assertCountEqual([(item["submitted"], item["correct"]) for item in data["cross_feedback"]],
                                      [(label, ok) for label, ok in feedback.values() if ok and label != target])
                return "Revised hypothesis."
            self.assertEqual((phase, meta["round"]), ("propose", 0))
            self.assertEqual(data["allowed_labels"], labels)
            self.assertEqual(sum(len(b["inputs"]) for b in data["buckets"]), 20)
            for bucket in data["buckets"]:
                self.assertEqual(bucket["skill"], "Revised hypothesis.")
                self.assertEqual(bucket["inputs"], drafts[bucket["bucket_id"]]["inputs"])
            return final

        out = self.root / iid
        argv = ["writer", iid, "--family", "boolean", "--l1-check", "predict_cross", "--no-replay",
                "--buckets", str(self.root / job["buckets"]), "--output", str(out),
                "--gpu", "0", "--port", "19210", "--workers", "1"]
        with patch.object(synthesize_skills, "model_factory", return_value=lambda _: Capture(reply)), \
                patch("sys.argv", argv):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        self.assertEqual(prompts[-1][0]["content"], l2_prompts.SYSTEM)
        self.assertIn(l2_prompts.reference("boolean", inputs.pyramid_context), prompts[-1][-1]["content"])
        for prompt in prompts[:-1]:
            self.assertTrue(prompt[0]["content"].startswith(inputs.pyramid_context))
        for prompt in prompts:
            self.assertNotRegex(prompt[-1]["content"], r"reward|operation_status|thread_id|level_delta|H[01]\d")
        self.assertEqual(counts, dict(bucket_skill=job["cards"], l1_predict=40,
                                      l1_cross_predict=2 * job["l1_verification"]["cross_members"],
                                      l1_predict_rewrite=job["cards"], propose=1))
        folder = out / "L2/boolean" / iid
        skill = prepare_event_suite.validate_library(folder, job).decode()
        receipt = cli.read(folder / "manifest.json")["l1_verification"]
        self.assertEqual(receipt["passed"], job["cards"])
        self.assertEqual(receipt["cross_coverage"], dict(predicted=0, total=receipt["cross_members"]))
        self.assertEqual(receipt["cross_counts"]["unknown"], receipt["cross_members"])
        self.assertEqual(receipt["without_cross_evidence"], [])
        for bid, draft in drafts.items():
            report = cli.read(out / "L1-verified/boolean" / iid / bid / "report.json")
            self.assertCountEqual(report["sibling_buckets"], set(drafts) - {bid})
            own = {key for key, pair in feedback.items() if pair == (draft["submitted"], draft["correct"])}
            for result in report["rounds"]:
                self.assertEqual(set(result["predictions"]), own)
                self.assertEqual(set(result["cross_reviews"]), set(feedback) - own)
                for key, review in result["cross_reviews"].items():
                    self.assertIn("prediction", review)
                    self.assertNotIn("claim", review)
                    self.assertEqual((review["submitted"], review["correct"]), feedback[key])
        self.assertEqual(skill, (folder / "SKILL.md").read_bytes().decode())
        self.assertEqual(skill, final)
        self.assertEqual(cli.read(folder / "manifest.json")["selections"][0]["output_format"], "free_text")
        self.assertFalse(list(folder.rglob("verification.json")))
        self.assertFalse(list(folder.rglob("round-1")))
        suite = Suite("boolean", iid)
        case = next(iter(suite.questions))
        messages = suite.opening(case, "skill_state", skill, suite.session(case))
        self.assertEqual(json.loads(messages[-1]["content"])["reference_context"], dict(kind="skill", content=skill))

    def test_free_text_transport_resume_and_handoff(self):
        from skill_experiments.model import RecordedModel, Settings
        from skill_experiments.family_inputs import FamilyInputs

        inputs = FamilyInputs("boolean", "CO01")
        job = self.jobs["CO01"]
        data = cli.read(self.root / job["buckets"])
        rows = [dict(bucket=b, skill="Hypothesis.") for b in build_tasks(data, "CO01")]
        cards, evidence, records = baseline.prepare(rows, data, "CO01")
        folder = self.root / "free-text"
        # A model may choose JSON-looking text. It is still the entire skill.
        text = '  {"skill":"a guard, not a field to extract"}\n'
        calls = []

        def transport(payload, metadata):
            calls.append(metadata["phase"])
            self.assertNotIn("response_format", payload)
            self.assertEqual(metadata["round"], 0)
            message = dict(reasoning_content="", content=text)
            return dict(model=payload["model"], choices=[dict(message=message, finish_reason="stop")],
                        usage=dict(prompt_tokens=1, completion_tokens=10, total_tokens=11))

        def factory(path):
            return RecordedModel(path, Settings(), lambda _: 1, transport)

        for _ in range(2):
            result = l2_refinement.refine_group(
                inputs, "CO01", cards, evidence, records, data["schema"], folder, factory,
                1, 0, family="submitted:*", proposal_only=True)
            self.assertEqual(result["policy"], text)
            self.assertEqual((folder / "SKILL.md").read_bytes(), text.encode())
        self.assertEqual(calls, ["propose"])
        self.assertFalse((folder / "round-0/candidate/attempt-2").exists())

    def test_draft_round_trip_and_old_cache_guard(self):
        from skill_experiments.family_inputs import FamilyInputs
        from skill_experiments.model import RecordedModel, Settings

        iid = "MX01"
        inputs = FamilyInputs("boolean", iid)
        buckets = self.root / self.jobs[iid]["buckets"]
        tasks = build_tasks(cli.read(buckets), iid)[:1]
        out = self.root / "draft-cache"
        answer = "First observation.\r\n\r\n* A possible exception.\n"
        calls = []

        def transport(payload, metadata):
            self.assertNotIn("response_format", payload)
            calls.append(metadata["phase"])
            message = dict(reasoning_content="", content=answer)
            return dict(model=payload["model"], choices=[dict(message=message, finish_reason="stop")],
                        usage=dict(prompt_tokens=1, completion_tokens=10, total_tokens=11))

        def factory(path):
            return RecordedModel(path, Settings(), lambda _: 1, transport)

        def run():
            generate_instance(inputs, iid, buckets, out, 1, factory, 0, Settings.model,
                              tasks=tasks, predictive=True)
        run()
        run()
        self.assertEqual(calls, ["bucket_skill"])
        self.assertEqual(cli.read(out / iid / "skills.json")[0]["skill"], answer)
        manifest = out / iid / "manifest.json"
        manifest.write_text(json.dumps(dict(cli.read(manifest), prompt_version="boolean_correct_predict_v2")))
        with self.assertRaisesRegex(ValueError, "different prompt version"):
            run()
