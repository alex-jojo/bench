"""Offline tests for the pre-L2 training bucket check."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from . import prepare_event_suite, synthesize_event_l2 as cli, synthesize_skills
from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import group
from ..python_replay.public_steps import extract_steps
from .l1_verification import flag_pairs, task_guidance, verification_mode
from .test_event_l2 import action_rule
from .test_replay import Model, finding, review
from .test_selection_policy import archive, gb_cases, ol_cases, pack, proposal


class BucketReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_defaults_distinguish_railway_and_dependency_ledger(self):
        args = SimpleNamespace()
        self.assertEqual(verification_mode(args, "state_prediction"), "before_l2")
        self.assertIsNone(verification_mode(args, "dependency"))
        review = task_guidance("state_prediction", "R01")
        self.assertIn("pre-action state", review)
        for iid in ("P01", "Q01", "Q02", "TK01"):
            self.assertEqual(task_guidance("state_prediction", iid), review)
        self.assertEqual(task_guidance("dependency", "R01"), "")

    def test_suite_requires_full_review_coverage_only_for_the_planned_families(self):
        projects = [("multi_select", "GB01"), ("boolean", "CO01"),
                    ("state_prediction", "R01"), ("dependency", "R01")]
        for family, iid in projects:
            path = self.root / "inputs" / family / f"{iid[:-2]}-buckets.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({"instances": {iid: {}}, "families": {iid: family}}))
        inputs = SimpleNamespace(pyramid_context="Public context", training=lambda _: [], training_id=str)
        suite = SimpleNamespace(questions=range(12), protocol="interactive")
        training = dict(cards=2, records=3, groups=1, reuse_l1=True)
        with patch.dict("sys.modules", {
            "skill_experiments.family_inputs": SimpleNamespace(FamilyInputs=lambda *_: inputs),
            "evaluation.baseline_suites": SimpleNamespace(Suite=lambda *_: suite),
        }), patch.object(prepare_event_suite, "catalog", return_value=set(projects)), \
                patch.object(prepare_event_suite, "training_plan",
                             side_effect=lambda *a, cross, selection: dict(training, cross_members=3) if cross else training):
            plan = prepare_event_suite.build_plan(self.root)
            predictive = prepare_event_suite.build_plan(self.root, l1_check="predict")
            cross_plan = prepare_event_suite.build_plan(self.root, l1_check="predict_cross")
            first_plan = prepare_event_suite.build_plan(self.root, l1_check="predict_cross", dependency_no_replay=True)
        for job, blind, cross, first in zip(plan, predictive, cross_plan, first_plan, strict=True):
            if job["family"] == "boolean":
                self.assertEqual(cross["l1_verification"]["prediction_target"], "correct")
                self.assertFalse(cross["reuse_l1"])
            if job["family"] == "state_prediction":
                self.assertEqual(cross["l1_verification"]["prediction_target"], "tracks")
                self.assertFalse(cross["reuse_l1"])
            if job["family"] == "dependency":
                self.assertNotIn("l1_verification", job)
                self.assertEqual(blind["l1_verification"]["mode"], "predict")
                self.assertEqual(cross["l1_verification"]["prediction_target"], "operation_status")
                self.assertEqual(cross["l1_verification"]["cross_members"], 3)
                self.assertFalse(cross["reuse_l1"])
                self.assertTrue(first["no_replay"])
                self.assertEqual(first["l1_verification"]["mode"], "predict_cross")
                self.assertEqual(first["l1_verification"]["max_rewrites"], 3)
                self.assertIsNone(first["verification_protocol"])
                continue
            self.assertEqual(cross, first)
            self.assertEqual(job["l1_verification"]["max_rewrites"], 3)
            self.assertEqual(blind["l1_verification"]["mode"], "predict")
            folder = self.root / "L2" / job["family"] / job["instance"]
            folder.mkdir(parents=True)
            manifest = dict(status="completed", algorithm=job["algorithm"], family=job["family"],
                            instance=job["instance"],
                            groups=[dict(event_family="A", directory="A", bucket_ids=["B1", "B2"])],
                            selections=[dict(event_family="A", rules=1, operational_rules=1)])
            (folder / "A").mkdir()
            (folder / "A/refinement.json").write_text(json.dumps(
                dict(verification_protocol=job["verification_protocol"])))
            path = folder / "manifest.json"
            path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "L1 verification"):
                prepare_event_suite.validate_library(folder, job)
            receipt = dict(job["l1_verification"], cards=2, members=3, passed=1, unresolved=["B2"],
                           selected_rounds={"B1": 0, "B2": 2})
            for change in [dict(passed=2), dict(selected_rounds={"B1": 0}),
                           dict(selected_rounds={"B1": 0, "B2": 4}), dict(unresolved=["other"])]:
                path.write_text(json.dumps(dict(manifest, l1_verification=dict(receipt, **change))))
                with self.assertRaisesRegex(ValueError, "L1 verification"):
                    prepare_event_suite.validate_library(folder, job)
            path.write_text(json.dumps(dict(manifest, l1_verification=receipt)))
            (folder / "SKILL_LIBRARY.md").write_text("Checked library")
            prepare_event_suite.validate_library(folder, job)
            with self.assertRaisesRegex(ValueError, "L1 verification"):
                prepare_event_suite.validate_library(folder, blind)
            predicted = dict(receipt, **blind["l1_verification"])
            path.write_text(json.dumps(dict(manifest, l1_verification=predicted)))
            with self.assertRaisesRegex(ValueError, "prediction coverage"):
                prepare_event_suite.validate_library(folder, blind)
            predicted["prediction_counts"] = dict(consistent=2, contradicted=1, unknown=0)
            path.write_text(json.dumps(dict(manifest, l1_verification=predicted)))
            prepare_event_suite.validate_library(folder, blind)
            if job["family"] in ("multi_select", "state_prediction", "boolean"):
                self.assertEqual(cross["l1_verification"]["mode"], "predict_cross")
                checked = dict(receipt, **cross["l1_verification"], without_cross_evidence=[],
                               prediction_counts=dict(consistent=3, contradicted=0, unknown=0),
                               cross_counts=dict(no_counterexample=2, counterexample=1, uncertain=0))
                if job["family"] == "boolean":
                    checked["cross_counts"] = dict(no_counterexample=2, counterexample=1, unknown=0)
                    checked["cross_coverage"] = dict(predicted=2, total=3)
                    path.write_text(json.dumps(dict(manifest, l1_verification=checked)))
                    with self.assertRaisesRegex(ValueError, "cross-bucket prediction coverage"):
                        prepare_event_suite.validate_library(folder, cross)
                    checked["cross_coverage"] = dict(predicted=3, total=3)
                path.write_text(json.dumps(dict(manifest, l1_verification=checked)))
                prepare_event_suite.validate_library(folder, cross)
                checked["cross_counts"]["no_counterexample"] = 1
                path.write_text(json.dumps(dict(manifest, l1_verification=checked)))
                with self.assertRaisesRegex(ValueError, "cross-bucket coverage"):
                    prepare_event_suite.validate_library(folder, cross)
                checked["cross_counts"] = dict(support=1, counterexample=1, not_applicable=1, uncertain=0)
                path.write_text(json.dumps(dict(manifest, l1_verification=checked)))
                with self.assertRaisesRegex(ValueError, "cross-bucket verdicts"):
                    prepare_event_suite.validate_library(folder, cross)

    def test_boolean_and_transition_reviews_feed_the_checked_card_to_l2(self):
        histories = {
            "P01": ({"action": {"button": "B"}, "before": {"colors": "10"},
                     "after": {"colors": "00"}}, "state_diff"),
            "TK01": ({"valve": "V3", "before": [3, 1], "after": [2, 2]}, "level_delta"),
            "Q01": ({"key": "K2", "before": ["a", "b"], "after": ["b", "a"]}, "permutation"),
            "R01": ({"key": "K3", "before": ["AD"], "after": ["AD", "BC"]}, "state_diff"),
        }
        cases = [("state_prediction", iid, {"step/1": step}, kind)
                 for iid, (step, kind) in histories.items()]
        for prefix, field in (("MX", "email"), ("OD", "order"), ("CO", "path"), ("HT", "trip")):
            cases.append(("boolean", prefix + "01", {"input": {field: "Public example"},
                          "submitted": "B", "feedback": {"correct": False}}, None))
        for family, iid, history, kind in cases:
            data = group(extract_steps(family, iid, "H1", history))
            task, = build_tasks(data, iid)
            modes = [(False, False), (True, False)]
            if iid[:-2] in ("MX", "OD", "CO", "HT", "P", "TK", "Q", "R"):
                modes.append((True, True))
            for reuse, no_replay in modes:
                with self.subTest(instance=iid, reuse=reuse, no_replay=no_replay):
                    root = self.root / iid / f"{reuse}-{no_replay}"
                    root.mkdir(parents=True)
                    args = SimpleNamespace(output=root / "out", buckets=root / "inputs.json",
                                           l1_root=None, workers=1, gpu=0, max_reflections=0, no_replay=no_replay)
                    args.buckets.write_text(json.dumps(data))
                    if reuse:
                        args.l1_root = root / "old"
                        (args.l1_root / iid).mkdir(parents=True)
                        (args.l1_root / iid / "skills.json").write_text(json.dumps(
                            [{"bucket": task, "skill": "Draft"}]))
                    inputs = SimpleNamespace(family=family, training=lambda _: ["H1"],
                                             training_id=str, pyramid_context="Public task")
                    calls = []

                    def respond(data, meta):
                        phase = meta["phase"]
                        calls.append(phase)
                        if phase == "bucket_skill":
                            return {"skill": "Draft"}
                        if phase in ("l1_review", "l1_rewrite"):
                            self.assertEqual(data["effect"], task["effect"])
                            if kind:
                                self.assertEqual(data["effect"]["state"]["kind"], kind)
                                self.assertIn("after_state", data["records"]["H1/step/1"])
                            else:
                                self.assertEqual(data["event"], {"submitted": "B"})
                                self.assertFalse(data["records"]["H1/submitted"]["feedback"]
                                                 ["terminal.feedback"]["correct"])
                            if phase == "l1_rewrite":
                                return {"skill": "Checked observation"}
                            return review(data, "unsupported" if data["skill"] == "Draft" else "supported")
                        if phase == "propose":
                            self.assertEqual(data["buckets"][0]["skill"], "Checked observation")
                            return {"rules": [action_rule(data)], "unresolved": []}
                        return dict(finding(data, "support"), branch=1)

                    cli.run_instance(inputs, iid, args, lambda _: Model(respond))
                    self.assertEqual(calls, ([] if reuse else ["bucket_skill"]) +
                                     ["l1_review", "l1_rewrite", "l1_review", "propose"] +
                                     ([] if no_replay else ["verification"]))
                    folder = args.output / "L2" / family / iid
                    manifest = cli.read(folder / "manifest.json")
                    if no_replay:
                        self.assertFalse(manifest["replay"])
                        self.assertIn("## Action ", (folder / "SKILL.md").read_text(encoding="utf-8"))
                        self.assertFalse(list(folder.rglob("verification.json")))
                        self.assertFalse(list(folder.rglob("withheld-branches.json")))
                    receipt = manifest["l1_verification"]
                    self.assertEqual((receipt["max_rewrites"], receipt["passed"], receipt["rewrites"]), (3, 1, 1))

    def test_joint_support_counts_keep_missing_values_and_repeated_members(self):
        for tool, outer, inner in [("pack", "initial", "order"), ("write_section", "work_order", "flags"),
                                   ("add_section", "work_order", "flags"),
                                   ("enable_device", "booking", None), ("set_device", "booking", None)]:
            flags = [{"a": a, "b": b} for a, b in [
                (True, True), (True, False), (True, False), (False, True), (False, False), (True, None)]]
            flags.append({"b": True})
            bucket = dict(event=dict(tool=tool), evidence=[
                dict(condition={"opening": {outer: {inner: row} if inner else row}}) for row in flags])
            self.assertEqual(flag_pairs(bucket), [dict(left="a", right="b", both=1, left_only=2,
                                                       right_only=1, neither=1, unknown=2)])

    def test_standalone_audit_never_rewrites_a_rejected_draft_by_default(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.verify_l1 = "only"
        calls = []

        def reject(data, meta):
            calls.append(meta["phase"])
            return review(data, "unsupported")

        result = cli.run_instance(inputs, "GB01", args, lambda _: Model(reject))
        self.assertEqual(calls, ["l1_review", "l1_review"])
        root = args.output / "L1-verified/multi_select/GB01"
        self.assertEqual(cli.read(root / "manifest.json")["passed"], 0)
        self.assertEqual(result["selected_rounds"], {"GB01-001": 0, "GB01-002": 0})
        self.assertEqual(cli.read(root / "skills.json"), cli.read(args.l1_root / "GB01/skills.json"))
        self.assertFalse((args.output / "L2").exists())

    def test_only_own_members_and_outcomes_are_checked_before_action_grouping(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.verify_l1 = "only"
        calls = []

        def respond(data, meta):
            self.assertEqual(meta["phase"], "l1_review")
            self.assertEqual(data["condition_statistics"]["members"], 1)
            self.assertEqual(len(data["records"]), 1)
            rid, = data["records"]
            self.assertEqual([r["case"] for r in data["case_outcomes"]], ["S"] if rid.startswith("S") else [])
            calls.append(rid)
            return review(data)

        with patch.object(cli, "partition_actions", side_effect=AssertionError):
            result = cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
        self.assertCountEqual(calls, ["F/step/1", "S/step/1"])
        self.assertEqual(result["passed_initially"], 2)
        self.assertFalse((args.output / "L2").exists())
        self.assertEqual(cli.read(args.output / "L1-verified/multi_select/GB01/skills.json"),
                         cli.read(args.l1_root / "GB01/skills.json"))

    def test_archived_closing_card_is_skipped_and_ids_survive_reuse(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        path = args.l1_root / "GB01/skills.json"
        rows = cli.read(path)
        for n, row in enumerate(rows, 2):
            row["bucket"]["id"] = f"GB01-{n:03}"
            row["bucket"].pop("case_outcomes", None)
        closing = dict(bucket=dict(id="GB01-001", evidence=[dict(case="S", action_id="step/2")]),
                       skill="Archived closing action.")
        path.write_text(json.dumps([closing, *rows]))
        args.verify_l1 = "only"
        calls = []

        def respond(data, meta):
            calls.append(meta["bucket"])
            if "S/step/1" in data["records"]:
                self.assertEqual(data["case_outcomes"][0]["case"], "S")
            return review(data)

        cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
        self.assertCountEqual(calls, ["GB01-002", "GB01-003"])
        args.l1_root = args.output / "L1-verified/multi_select"
        args.output = self.root / "later"
        args.verify_l1 = "off"
        cli.run_instance(inputs, "GB01", args, lambda _: Model(lambda data, meta: proposal(data)))
        manifest = cli.read(args.output / "L2/multi_select/GB01/manifest.json")
        self.assertEqual(manifest["groups"][0]["bucket_ids"], ["GB01-002", "GB01-003"])

    def test_overgeneralization_requires_new_review_even_when_all_members_agree(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.verify_l1 = "before_l2"
        path = args.l1_root / "GB01/skills.json"
        original = cli.read(path)
        original[0].update(skill="Never pack c.", condition_ids=["obsolete"])
        path.write_text(json.dumps(original))
        corrected = "Packing c earned 0 in F/step/1."
        calls = []

        def respond(data, meta):
            calls.append(meta["phase"])
            if meta["phase"] == "l1_review":
                if data["skill"] == "Never pack c.":
                    return dict(review(data, "unsupported"), reason="One case cannot establish never.")
                return review(data)
            if meta["phase"] == "l1_rewrite":
                self.assertEqual(data["review"]["scope"], "unsupported")
                self.assertEqual(list(data["records"]), ["F/step/1"])
                return {"skill": corrected}
            self.assertEqual(meta["phase"], "propose")
            self.assertEqual([b["skill"] for b in data["buckets"]], [corrected, original[1]["skill"]])
            self.assertEqual(len(data["pre_action_states"]), 2)
            return proposal(data)

        cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
        self.assertCountEqual(calls, ["l1_review"] * 3 + ["l1_rewrite", "propose"])
        self.assertEqual(cli.read(path), original)
        root = args.output / "L1-verified/multi_select/GB01"
        self.assertNotIn("condition_ids", cli.read(root / "skills.json")[0])
        report = cli.read(root / "GB01-001/report.json")
        self.assertEqual([r["passed"] for r in report["rounds"]], [False, True])
        manifest = cli.read(args.output / "L2/multi_select/GB01/manifest.json")
        self.assertFalse(manifest["replay"])
        self.assertEqual(manifest["l1_verification"]["rewrites"], 1)
        cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))
        args.verify_l1 = "off"
        with self.assertRaisesRegex(ValueError, "fresh output"):
            cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))
        args.verify_l1 = "before_l2"
        original[0]["skill"] = "Changed input."
        path.write_text(json.dumps(original))
        with self.assertRaisesRegex(ValueError, "fresh output"):
            cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))

    def test_third_rewrite_is_the_last_chance_before_l2(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.verify_l1 = "before_l2"
        for passes in (False, True):
            with self.subTest(passes=passes):
                args.output = self.root / f"third-{passes}"
                calls = []

                def respond(data, meta):
                    phase = meta["phase"]
                    if phase == "propose":
                        expected = "Revision 3" if passes else "L1 hypothesis GB01-001."
                        self.assertEqual(data["buckets"][0]["skill"], expected)
                        return proposal(data)
                    if meta["bucket"] == "GB01-002":
                        self.assertEqual((phase, meta["round"]), ("l1_review", 0))
                        return review(data)
                    n = meta["round"]
                    calls.append((phase, n))
                    self.assertEqual(list(data["records"]), ["F/step/1"])
                    if n:
                        self.assertEqual(data["skill"], f"Revision {n}")
                    if phase == "l1_rewrite":
                        self.assertEqual(data["review"]["reason"], f"Review {n}")
                        return {"skill": f"Revision {n + 1}"}
                    scope = "supported" if passes and n == 3 else "unsupported"
                    return dict(review(data, scope), reason=f"Review {n}")

                cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
                self.assertEqual(calls, [
                    ("l1_review", 0), ("l1_rewrite", 0), ("l1_review", 1), ("l1_rewrite", 1),
                    ("l1_review", 2), ("l1_rewrite", 2), ("l1_review", 3)])
                root = args.output / "L1-verified/multi_select/GB01"
                manifest = cli.read(root / "manifest.json")
                self.assertEqual(manifest["max_rewrites"], 3)
                self.assertEqual(manifest["rewrites"], 3)
                self.assertEqual(manifest["unresolved"], [] if passes else ["GB01-001"])
                self.assertEqual(manifest["selected_rounds"]["GB01-001"], 3 if passes else 0)
                self.assertTrue((root / "skills.json").exists())
                self.assertTrue((args.output / "L2").exists())

    def test_rewrite_count_outside_zero_to_three_is_rejected(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.verify_l1 = "only"
        for limit in (-1, 4):
            args.l1_rewrites = limit
            with self.assertRaisesRegex(ValueError, "0 to 3"):
                cli.run_instance(inputs, "GB01", args, self.fail)
            argv = ["writer", "GB01", "--verify-l1-only", "--l1-rewrites", str(limit), "--gpu", "0",
                    "--port", "19210", "--output", str(args.output), "--buckets", str(args.buckets)]
            with patch("sys.argv", argv), patch("sys.stderr"), self.assertRaises(SystemExit) as caught:
                cli.main(runner=cli.run_instance, allow_no_replay=True)
            self.assertEqual(caught.exception.code, 2)
        self.assertFalse(args.output.exists())

    def test_unresolved_card_keeps_all_members_and_prefers_the_earliest_tie(self):
        histories = gb_cases()
        histories["F"]["step/2"] = pack(0)
        inputs, args = archive(self.root, "GB01", histories)
        args.verify_l1 = "before_l2"
        args.l1_rewrites = 1

        def respond(data, meta):
            if meta["phase"] == "propose":
                self.assertEqual(data["buckets"][0]["skill"], "L1 hypothesis GB01-001.")
                return proposal(data)
            if meta["phase"] == "l1_rewrite":
                return {"skill": "A revised observation."}
            self.assertEqual(meta["phase"], "l1_review")
            result = review(data)
            if "F/step/1" in data["records"]:
                self.assertIn("F/step/2", data["records"])
                result["checks"]["F/step/2"] = "unknown" if meta["round"] else "contradicted"
            return result

        cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
        root = args.output / "L1-verified/multi_select/GB01"
        report = cli.read(root / "manifest.json")
        self.assertEqual(report["status"], "completed")
        self.assertEqual(report["unresolved"], ["GB01-001"])
        self.assertEqual(report["selected_rounds"]["GB01-001"], 0)
        self.assertEqual(report["passed"], 1)
        self.assertEqual(report["members"], 3)
        self.assertEqual(report["rewrites"], 1)
        self.assertTrue((root / "skills.json").exists())
        self.assertTrue((args.output / "L2").exists())

    def test_scope_then_consistent_count_selects_an_intermediate_draft_for_l2(self):
        histories = gb_cases()
        histories["F"].update({"step/2": pack(0), "step/3": pack(0)})
        inputs, args = archive(self.root, "GB01", histories)
        for scopes, counts, expected in [
                (["unsupported", "supported", "incomplete", "supported"], [3, 2, 3, 1], 1),
                (["incomplete", "contradicted", "unsupported", "incomplete"], [1, 0, 3, 2], 2)]:
            with self.subTest(scopes=scopes):
                args.output = self.root / f"picked-{expected}"

                def respond(data, meta):
                    if meta["phase"] == "propose":
                        self.assertEqual(data["buckets"][0]["skill"], f"Revision {expected}")
                        self.assertNotIn("review", data["buckets"][0])
                        return proposal(data)
                    if meta["bucket"] == "GB01-002":
                        return review(data)
                    n = meta["round"]
                    if meta["phase"] == "l1_rewrite":
                        return {"skill": f"Revision {n + 1}"}
                    result = review(data, scopes[n])
                    self.assertEqual(len(result["checks"]), 3)
                    for rid in list(result["checks"])[counts[n]:]:
                        result["checks"][rid] = "unknown"
                    return result

                cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
                root = args.output / "L1-verified/multi_select/GB01"
                report = cli.read(root / "GB01-001/report.json")
                self.assertEqual(report["selected_round"], expected)
                self.assertFalse(report["passed"])
                self.assertEqual([r["counts"]["consistent"] for r in report["rounds"]], counts)
                self.assertEqual(cli.read(root / "skills.json")[0]["skill"], f"Revision {expected}")
                receipt = cli.read(args.output / "L2/multi_select/GB01/manifest.json")["l1_verification"]
                self.assertEqual(receipt["selected_rounds"]["GB01-001"], expected)
                self.assertEqual(receipt["scope_supported"], 1 + int("supported" in scopes))
                self.assertEqual(receipt["unresolved"], ["GB01-001"])
                cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))

    def test_missing_or_foreign_record_fails_even_for_a_supported_scope(self):
        inputs, args = archive(self.root, "OL01", ol_cases())
        args.verify_l1 = "only"
        args.l1_rewrites = 0
        calls = []

        def respond(data, meta):
            self.assertEqual(meta["phase"], "l1_review")
            self.assertEqual(len(data["records"]), 2)
            self.assertEqual(len({key.split("/")[-1] for key in data["records"]}), 1)
            result = review(data)
            if meta["bucket"] == "OL01-001":
                calls.append(meta["bucket"])
                result["checks"].pop("Tuesday/step/1")
                result["checks"]["Tuesday/step/2"] = "consistent"
            return result

        with self.assertRaisesRegex(ValueError, "Invalid L1 review"):
            cli.run_instance(inputs, "OL01", args, lambda _: Model(respond))
        self.assertEqual(len(calls), 3)
        self.assertFalse((args.output / "L1-verified/multi_select/OL01/skills.json").exists())

    def test_audit_only_cli_and_newly_generated_cards(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        module = SimpleNamespace(FamilyInputs=lambda *_: inputs, FAMILIES={"multi_select": ("GB", "OL")})
        argv = ["writer", "GB01", "--verify-l1-only", "--l1-rewrites", "0", "--family", "multi_select",
                "--gpu", "0", "--port", "19210", "--output", str(args.output), "--buckets", str(args.buckets)]
        calls = []

        def respond(data, meta):
            calls.append(meta["phase"])
            if meta["phase"] == "bucket_skill":
                return {"skill": "A first observation."}
            self.assertEqual(data["skill"], "A first observation.")
            return review(data)

        with patch.dict("sys.modules", {"skill_experiments.family_inputs": module}), \
                patch.object(synthesize_skills, "model_factory", return_value=lambda _: Model(respond)), \
                patch("sys.argv", argv):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        self.assertCountEqual(calls, ["bucket_skill"] * 2 + ["l1_review"] * 2)
        self.assertTrue((args.output / "L1/multi_select/GB01/skills.json").exists())
        self.assertFalse((args.output / "L2").exists())

    def test_training_split_guard_precedes_any_review(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        inputs.training = lambda _: ["F"]
        args.verify_l1 = "only"
        with self.assertRaisesRegex(ValueError, "training cases"):
            cli.run_instance(inputs, "GB01", args, self.fail)
