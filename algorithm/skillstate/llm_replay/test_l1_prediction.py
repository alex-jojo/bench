"""Exercise predictive L1 scoring independently of the model and held-out cases."""
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from . import l1_prediction, synthesize_event_l2 as cli, synthesize_skills
from .l1_verification import verification_mode
from .test_replay import Model
from .test_selection_policy import archive, gb_cases, ol_cases, pack, proposal


class PredictionTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_blind_predictions_and_rechecks_feed_only_the_chosen_skill_to_l2(self):
        histories = gb_cases()
        histories["F"]["step/2"] = pack(0)
        inputs, args = archive(self.root, "GB01", histories)
        args.l1_check = "predict"
        seen = []

        def reply(data, meta):
            if meta["phase"] == "propose":
                self.assertEqual(data["buckets"][0]["skill"], "Revised skill")
                self.assertNotIn("predictions", data["buckets"][0])
                return proposal(data)
            if meta["phase"] == "l1_predict_rewrite":
                self.assertEqual(set(data["errors"]), {"F/step/2"})
                error = data["errors"]["F/step/2"]
                self.assertEqual((error["prediction"], error["expected"]), (1, 0))
                return {"skill": "Revised skill"}
            self.assertEqual(meta["phase"], "l1_predict")
            self.assertEqual(set(data), {"skill", "state", "action"})
            self.assertEqual(data["action"], pack(0)["action"])
            self.assertFalse({"after_state", "feedback", "effect", "reward", "case_outcomes", "refs",
                              "bucket_id", "record_id"} & data["state"].keys())
            rid = meta["record_id"]
            seen.append((rid, meta["round"]))
            return {"prediction": int(rid == "S/step/1" or (rid == "F/step/2" and meta["round"] == 0))}

        cli.run_instance(inputs, "GB01", args, lambda path: Model(reply))
        self.assertCountEqual(seen, [("F/step/1", 0), ("F/step/2", 0), ("S/step/1", 0),
                                     ("F/step/1", 1), ("F/step/2", 1)])
        m = cli.read(args.output / "L2/multi_select/GB01/manifest.json")
        self.assertIs(m["replay"], False)
        v = m["l1_verification"]
        self.assertEqual(v["mode"], "predict")
        self.assertEqual((v["passed_initially"], v["passed"], v["rewrites"]), (1, 2, 1))
        self.assertEqual(v["prediction_counts"], {"consistent": 3, "contradicted": 0, "unknown": 0})
        cli.run_instance(inputs, "GB01", args, lambda path: Model(self.fail))
        args.l1_check = "review"
        with self.assertRaisesRegex(ValueError, "fresh output"):
            cli.run_instance(inputs, "GB01", args, lambda path: Model(self.fail))

    def test_individual_concrete_actions_and_earliest_best_draft(self):
        inputs, args = archive(self.root, "OL01", ol_cases())
        args.l1_check, args.verify_l1, args.l1_rewrites = "predict", "only", 3
        counts = [0, 1, 0, 1]

        def reply(data, meta):
            n = meta["round"]
            if meta["phase"] == "l1_predict_rewrite":
                return {"skill": f"Draft {n + 1}"}
            slot = data["action"]["arguments"]["fields"]["access_slot"]
            self.assertIsInstance(slot, str)
            if slot == "wrong":
                return {"prediction": 0}
            self.assertEqual(slot, data["state"]["opening"]["work_order"]["reference"]["access_slot"])
            return {"prediction": 0 if slot == "Monday" and counts[n] else None}

        m = cli.run_instance(inputs, "OL01", args, lambda path: Model(reply))
        self.assertEqual(m["rewrites"], 3)
        self.assertEqual(m["passed"], 1)
        self.assertEqual(m["prediction_counts"], {"consistent": 3, "contradicted": 0, "unknown": 1})
        self.assertEqual(m["selected_rounds"][m["unresolved"][0]], 1)
        self.assertFalse((args.output / "L2").exists())

    def test_family_targets_and_programmatic_scoring(self):
        for iid, target, after, guess, ok in [
            ("MX01", "correct", False, False, True), ("HT01", "correct", True, None, False),
            ("PR01", "reward", 1, 0, False), ("MR01", "reward", 0, 0, True),
            ("P01", "colors", "0010", "0100", False),
            ("TK01", "levels", [1, 2], [2, 1], False),
            ("Q01", "queue", ["B", "A"], ["A", "B"], False),
            ("R01", "tracks", ["BC", "AB"], ["AB", "BC"], True),
            ("R02", "tracks", ["AB"], ["AB", "AB"], False),
        ]:
            with self.subTest(iid=iid):
                family = {"correct": "boolean", "reward": "multi_select"}.get(target, "state_prediction")
                profile = l1_prediction.profile(family, iid)
                self.assertEqual(profile[0], target)
                member = dict(case="R01", action_id="step/1", condition={"state": {"a": 1}, "effect": "hidden"},
                              after_state={"colors": after, "value": after}, refs={"id": "hidden"},
                              feedback={"terminal.feedback": {"correct": after}, "reward": after})
                bucket = dict(id=iid+"-001", event={"submitted": "A"}, evidence=[member], effect="hidden")

                def respond(data, meta):
                    self.assertEqual(data, dict(skill="Draft", state={"state": {"a": 1}}, action=bucket["event"]))
                    return {"prediction": guess}

                report = l1_prediction.predict_card("Public task", iid, bucket, "Draft", self.root / iid,
                                                    lambda _: Model(respond), 0, profile)
                self.assertEqual(report["passed"], ok)
                self.assertEqual(report["rounds"][0]["predictions"]["R01/step/1"]["expected"], after)

    def test_prediction_cannot_self_grade_or_coerce_boolean_to_reward(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        for n, value in enumerate([{"prediction": True}, {"prediction": 1, "passed": True}, {"verdict": "consistent"}]):
            args.output = self.root / str(n)
            args.verify_l1, args.l1_check = "only", "predict"
            with self.assertRaisesRegex(ValueError, "Invalid prediction"):
                cli.run_instance(inputs, "GB01", args, lambda _: Model(lambda data, meta: value))

    def test_exhausted_rewrite_truncation_preserves_verified_draft_and_cache(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.verify_l1, args.l1_check, args.l1_rewrites = "only", "predict", 3
        prompts = []

        class Truncates(Model):
            def generate(self, prompt, budget, metadata, **kwargs):
                if metadata["phase"] == "l1_predict_rewrite":
                    prompts.append(prompt[-1]["content"])
                    return SimpleNamespace(finish="length")
                return SimpleNamespace(skill=lambda: '{"prediction":1}')

        m = cli.run_instance(inputs, "GB01", args, lambda _: Truncates(None))
        self.assertEqual(len(prompts), 3)
        self.assertIn("Shorten", prompts[1])
        self.assertEqual(m["truncated_rewrites"], ["GB01-001"])
        self.assertEqual(m["unresolved"], ["GB01-001"])
        self.assertEqual(m["rewrites"], 0)
        self.assertEqual(m, cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail)))

    def test_cli_standalone_prediction_and_invalid_combinations(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        module = SimpleNamespace(FamilyInputs=lambda *_: inputs, FAMILIES={"multi_select": ("GB",)})
        argv = ["writer", "GB01", "--l1-check", "predict", "--family", "multi_select", "--gpu", "0",
                "--port", "19210", "--output", str(args.output), "--buckets", str(args.buckets),
                "--l1-root", str(args.l1_root)]
        with patch.dict("sys.modules", {"skill_experiments.family_inputs": module}), \
                patch.object(synthesize_skills, "model_factory", return_value=lambda _: Model(
                    lambda data, meta: {"prediction": None})), patch("sys.argv", argv + ["--verify-l1-only"]):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        receipt = cli.read(args.output / "L1-verified/multi_select/GB01/manifest.json")
        self.assertEqual((receipt["passed"], receipt["prediction_counts"]["unknown"]), (0, 2))
        self.assertEqual(receipt["max_rewrites"], 0)
        with patch("sys.argv", argv + ["--no-verify-l1"]), patch("sys.stderr", io.StringIO()), \
                self.assertRaises(SystemExit):
            cli.main(runner=cli.run_instance, allow_no_replay=True)
        self.assertEqual(verification_mode(SimpleNamespace(l1_check="predict"), "dependency"), "before_l2")
        with self.assertRaisesRegex(ValueError, "prediction target"):
            verification_mode(SimpleNamespace(l1_check="predict"), "unsupported")
