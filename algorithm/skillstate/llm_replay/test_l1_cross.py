"""Offline coverage of multi-select L1 counterexample checks."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from .. import l1_prompts
from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import group
from ..python_replay.python_triples import project_inputs
from . import l1_cross, synthesize_event_l2 as cli, synthesize_skills
from .l1_verification import verification_mode, verify_instance
from .test_replay import Model
from .test_selection_policy import archive, gb_cases, ol_cases, pack, proposal


def answer(verdict):
    return dict(verdict=verdict, claim="The stated reward applies.", reason="Checked the condition.")


class CrossReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_fresh_prompts_and_abstentions_across_families(self):
        from skill_experiments.family_inputs import FamilyInputs

        for family, iid, version, label in (
            ("boolean", "MX01", "boolean_correct_predict_text_v3", "priority-determination"),
            # The two action records below exclude episode completion steps.
            ("multi_select", "GB01", "condition_counts_model_skill_v1", "pack"),
            ("dependency", "CU01", "dependency_inventory_predict_v3", "processing"),
            ("state_prediction", "R03", "state_transition_predict_v4", "track_map_update"),
        ):
            with self.subTest(family=family):
                inputs = FamilyInputs(family, iid)
                rows = list(project_inputs(inputs, iid))
                tasks = build_tasks(group(rows), iid)
                siblings = l1_cross.siblings(tasks, family=family)
                first = next(t for t in tasks if siblings[t["id"]])
                pair = [first, siblings[first["id"]][0]]
                keys = {(t["evidence"][0]["case"], t["evidence"][0]["action_id"]) for t in pair}
                data = group(r for r in rows if (r["case"], r["action_id"]) in keys)
                args = SimpleNamespace(l1_check="predict_cross", l1_root=None, l1_rewrites=1,
                                       buckets=self.root / f"{iid}.json", output=self.root / iid,
                                       workers=1, gpu=0)
                args.buckets.write_text(json.dumps(data))
                instructions = {}

                class Capture(Model):
                    def generate(model, prompt, budget, metadata, **kwargs):
                        instructions[metadata["phase"]] = prompt[-1]["content"].rsplit("\n\n", 1)[0]
                        return super().generate(prompt, budget, metadata, **kwargs)

                def respond(payload, meta):
                    phase = meta["phase"]
                    if phase == "bucket_skill":
                        return label if family == "boolean" else {"skill": label}
                    if phase in ("l1_predict", "l1_cross_predict"):
                        self.assertEqual(payload["skill"], label)
                        self.assertFalse({"correct", "next_state", "reward", "operation_status"} & payload.keys())
                        return {"prediction": None}
                    if phase == "l1_cross_review":
                        return dict(verdict="uncertain", claim="No testable claim", reason="Only a label.")
                    self.assertEqual(phase, "l1_predict_rewrite")
                    self.assertIsNone(payload["in_bucket"][0]["prediction"])
                    if family == "boolean":
                        self.assertEqual(payload["cross_feedback"], [])
                    else:
                        self.assertEqual(payload["cross_feedback"][0]["verdict"], "uncertain")
                        self.assertEqual(payload["cross_feedback"][0]["claim"], "No testable claim")
                    return label if family == "boolean" else {"skill": label}

                def factory(_):
                    return Capture(respond)

                cards = synthesize_skills.load_l1(inputs, iid, args, factory, family, data)
                manifest = cli.read(args.output / "L1" / family / iid / "manifest.json")
                self.assertEqual(manifest["prompt_version"], version)
                _, receipt = verify_instance(inputs, iid, args, factory, data, cards)
                self.assertEqual((receipt["passed"], receipt["prediction_counts"]["unknown"]), (0, 2))
                abstained = "unknown" if family == "boolean" else "uncertain"
                self.assertEqual((receipt["cross_counts"][abstained], receipt["rewrites"]), (2, 2))
                if family == "multi_select":
                    self.assertIn("Cite supporting case and action IDs", instructions["bucket_skill"])
                else:
                    self.assertIn("selected for the same", instructions["bucket_skill"])
                self.assertIn(l1_prompts.BLIND, instructions["l1_predict"])
                if family == "boolean":
                    self.assertNotIn("l1_cross_review", instructions)
                    self.assertEqual(instructions["l1_predict"], instructions["l1_cross_predict"])
                else:
                    self.assertIn(l1_prompts.CHECK_CLAIM, instructions["l1_cross_review"])
                self.assertIn(l1_prompts.REBUILD, instructions["l1_predict_rewrite"])

    def test_multi_select_cross_uses_evidence_paragraphs_and_standard_json(self):
        from skill_experiments.family_inputs import FamilyInputs

        for iid in ("GB04", "PR05", "MR06", "OL07"):
            with self.subTest(instance=iid):
                inputs = FamilyInputs("multi_select", iid)
                data = group(project_inputs(inputs, iid))
                args = SimpleNamespace(l1_check="predict_cross", l1_root=None,
                                       buckets=self.root / f"{iid}.json", output=self.root,
                                       workers=1, gpu=0)
                args.buckets.write_text(json.dumps(data), encoding="utf-8")
                prompts = []

                class Capture(Model):
                    def generate(model, prompt, budget, metadata, **kwargs):
                        prompts.append(prompt[-1]["content"])
                        return super().generate(prompt, budget, metadata, **kwargs)

                def factory(_):
                    return Capture(lambda *_: {"skill": "A recorded action and its observed effect."})

                cards = synthesize_skills.load_l1(inputs, iid, args, factory, inputs.family, data)
                manifest = cli.read(self.root / "L1" / inputs.family / iid / "manifest.json")
                self.assertEqual(manifest["prompt_version"], "condition_counts_with_case_outcomes_v2")
                self.assertEqual(len(prompts), len(cards))
                self.assertTrue(prompts)
                for text in prompts:
                    instruction, payload = text.rsplit("\n\n", 1)
                    self.assertIn("skill field contains the finished paragraph", instruction)
                    self.assertIn("Give counts out of the full bucket", instruction)
                    self.assertIn("Cite supporting case and action IDs", instruction)
                    self.assertNotIn("Keep the response brief", instruction)
                    self.assertEqual(payload, json.dumps(json.loads(payload), ensure_ascii=False))

    def test_same_zero_reward_can_refute_a_universal_claim_or_lie_outside_a_condition(self):
        query = dict(state={"first_order": False}, action={"tool": "pack", "arguments": {"item": "d"}})
        items = {"R03/step/1": ("GB05-002", query, 0)}
        universal = "Packing d always earns 1."
        scoped = "Packing d earns 1 on first orders."
        judgments = {
            universal: dict(verdict="counterexample", claim=universal, reason="This valid pack earned 0."),
            scoped: dict(verdict="no_counterexample", claim=scoped, reason="This is a repeat order."),
        }

        def reply(data, meta):
            self.assertEqual(data, dict(skill=data["skill"], **query, reward=0))
            return judgments[data["skill"]]

        for n, (skill, result) in enumerate(judgments.items()):
            counts, reviews = l1_cross.review("Public context", skill, items, self.root / str(n),
                                              lambda _: Model(reply), {"round": n})
            self.assertEqual(counts[result["verdict"]], 1)
            self.assertEqual(reviews["R03/step/1"]["reason"], result["reason"])

    def test_blind_prediction_and_bidirectional_observed_reviews_rewrite_and_resume_before_l2(self):
        histories = gb_cases()
        histories["F"]["step/2"] = pack(0)
        inputs, args = archive(self.root, "GB01", histories)
        args.l1_check = "predict_cross"
        calls = []

        def respond(data, meta):
            phase = meta["phase"]
            if phase == "propose":
                self.assertEqual(data["buckets"][1]["skill"], "Reward 1 on birthdays.")
                self.assertNotIn("cross_reviews", json.dumps(data))
                return proposal(data)
            if phase == "l1_predict_rewrite":
                self.assertEqual(meta["bucket"], "GB01-002")
                self.assertEqual([r["expected"] for r in data["in_bucket"]], [1])
                self.assertEqual([r["reward"] for r in data["cross_feedback"]], [0, 0])
                self.assertEqual([r["verdict"] for r in data["cross_feedback"]], ["counterexample", "uncertain"])
                for row in data["cross_feedback"]:
                    self.assertEqual(set(row), {"state", "action", "reward", "verdict", "claim", "reason"})
                    self.assertEqual(row["claim"], answer(row["verdict"])["claim"])
                    self.assertEqual(row["reason"], answer(row["verdict"])["reason"])
                self.assertNotIn("GB01-001", json.dumps(data))
                return {"skill": "Reward 1 on birthdays."}
            self.assertEqual(data["action"], pack(1)["action"])
            self.assertEqual(set(data["state"]) - {"opening", "state", "previous_observations"}, set())
            birthday = data["state"]["opening"]["initial"]["order"]["birthday"]
            if phase == "l1_predict":
                self.assertEqual(set(data), {"skill", "state", "action"})
                return {"prediction": int(birthday)}
            self.assertEqual(phase, "l1_cross_review")
            self.assertEqual(set(data), {"skill", "state", "action", "reward"})
            self.assertEqual(data["reward"], int(birthday))
            calls.append((meta["bucket"], meta["round"], meta["record_id"]))
            if birthday or meta["round"] == 1:
                return answer("no_counterexample")
            return answer("counterexample" if meta["record_id"] == "F/step/1" else "uncertain")

        cli.run_instance(inputs, "GB01", args, lambda _: Model(respond))
        self.assertCountEqual(calls, [("GB01-001", 0, "S/step/1")] +
                              [("GB01-002", n, f"F/step/{i}") for n in (0, 1) for i in (1, 2)])
        manifest = cli.read(args.output / "L2/multi_select/GB01/manifest.json")
        self.assertFalse(manifest["replay"])
        receipt = manifest["l1_verification"]
        self.assertEqual(receipt["algorithm"], "l1_bucket_prediction_cross_v2")
        self.assertEqual((receipt["passed_initially"], receipt["passed"], receipt["rewrites"]), (1, 2, 1))
        self.assertEqual((receipt["prediction_counts"]["consistent"], receipt["cross_members"]), (3, 3))
        self.assertEqual(receipt["cross_counts"], dict(no_counterexample=3, counterexample=0, uncertain=0))
        folder = args.output / "L1-verified/multi_select/GB01/GB01-002"
        report = cli.read(folder / "report.json")
        self.assertEqual((report["selected_round"], report["sibling_buckets"]), (1, ["GB01-001"]))
        first = cli.read(folder / "round-0/scores.json")["cross_reviews"]["F/step/1"]
        self.assertEqual((first["bucket_id"], first["verdict"], first["reward"]), ("GB01-001", "counterexample", 0))
        self.assertNotIn("prediction", first)
        self.assertTrue((folder / "round-0" / first["source"] / "result.json").exists())
        cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))
        args.l1_check = "predict"
        with self.assertRaisesRegex(ValueError, "fresh output"):
            cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))

    def test_cli_groups_ol_reference_copies_and_leaves_literals_alone(self):
        histories = ol_cases()
        histories["Tuesday"]["step/2"]["observation"]["reward"] = 1
        inputs, args = archive(self.root, "OL01", histories)
        calls = []

        def reply(data, meta):
            slot = data["action"]["arguments"]["fields"]["access_slot"]
            if meta["phase"] == "l1_predict":
                return {"prediction": int(slot == "Tuesday")}
            self.assertEqual(meta["phase"], "l1_cross_review")
            self.assertEqual(data["reward"], int(slot == "Tuesday"))
            calls.append(slot)
            return answer("no_counterexample")

        module = SimpleNamespace(FamilyInputs=lambda *_: inputs, FAMILIES={"multi_select": ("OL",)})
        argv = ["writer", "OL01", "--l1-check", "predict_cross", "--family", "multi_select", "--gpu", "0",
                "--port", "19210", "--output", str(args.output), "--buckets", str(args.buckets),
                "--l1-root", str(args.l1_root), "--verify-l1-only"]
        with patch.dict("sys.modules", {"skill_experiments.family_inputs": module}), \
                patch.object(synthesize_skills, "model_factory", return_value=lambda _: Model(reply)), \
                patch("sys.argv", argv):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        self.assertCountEqual(calls, ["Monday", "Tuesday"])
        receipt = cli.read(args.output / "L1-verified/multi_select/OL01/manifest.json")
        self.assertEqual(receipt["mode"], "predict_cross")
        self.assertEqual((receipt["members"], receipt["cross_members"], receipt["passed"]), (4, 2, 3))
        self.assertEqual(len(receipt["without_cross_evidence"]), 1)
        self.assertFalse((args.output / "L2").exists())

    def test_cross_reviews_only_other_rewards_for_the_same_pr_check_and_preserves_mr_arguments(self):
        for iid in ("PR01", "MR01"):
            with self.subTest(instance=iid), TemporaryDirectory() as tmp:
                histories = {}
                cases = ("A", "B", "C", "D") if iid == "PR01" else ("A", "B", "C")
                for i, name in enumerate(cases):
                    if iid == "PR01":
                        args = dict(application_id=name, check_id="X" if i == 2 else "Y")
                        action = dict(tool="inspect", arguments=args)
                        observation = dict(reward=int(name != "D"), observation=dict(finding=f"finding-{name}"))
                    else:
                        action = dict(tool="set_device", arguments=dict(device="a", on=i != 2))
                        observation = dict(reward=i % 2)
                    histories[name] = {"initial": {"application": {"application_id": name}},
                                       "step/1": dict(action=action, observation=observation)}
                inputs, args = archive(Path(tmp), iid, histories)
                args.l1_check, args.verify_l1, args.no_replay = "predict_cross", "only", False
                seen = []

                def reply(data, meta):
                    name = meta["record_id"][0]
                    reward = histories[name]["step/1"]["observation"]["reward"]
                    if meta["phase"] == "l1_predict":
                        return {"prediction": reward}
                    self.assertEqual(meta["phase"], "l1_cross_review")
                    self.assertEqual(data["reward"], reward)
                    if iid == "PR01":
                        self.assertEqual(data["action"]["arguments"]["application_id"], name)
                        self.assertNotIn("finding-", json.dumps(data))
                    seen.append(name)
                    return answer("no_counterexample")

                receipt = cli.run_instance(inputs, iid, args, lambda _: Model(reply))
                expected = ["A", "B", "D"] if iid == "PR01" else ["A", "B"]
                self.assertCountEqual(seen, expected)
                self.assertEqual((receipt["cross_counts"]["no_counterexample"], receipt["passed"]), (len(expected), 3))

    def test_leaf_without_siblings_keeps_ordinary_prediction_rewrite(self):
        inputs, args = archive(self.root, "GB01", {"S": gb_cases()["S"]})
        args.l1_check, args.verify_l1, args.l1_rewrites = "predict_cross", "only", 3

        def reply(data, meta):
            if meta["phase"] == "l1_predict_rewrite":
                self.assertEqual(list(data["errors"]), ["S/step/1"])
                self.assertNotIn("cross_feedback", data)
                return {"skill": "Reward 1 on birthdays."}
            self.assertEqual(meta["phase"], "l1_predict")
            return {"prediction": meta["round"]}

        receipt = cli.run_instance(inputs, "GB01", args, lambda _: Model(reply))
        self.assertEqual(receipt["without_cross_evidence"], ["GB01-001"])
        self.assertEqual((receipt["cross_members"], receipt["passed"], receipt["rewrites"]), (0, 1, 1))
        self.assertEqual(sum(receipt["cross_counts"].values()), 0)

    def test_in_bucket_priority_then_fewer_counterexamples_then_earliest_tie(self):
        inputs, args = archive(self.root, "GB01", gb_cases())
        args.l1_check, args.verify_l1, args.l1_rewrites = "predict_cross", "only", 3

        def reply(data, meta):
            n = meta["round"]
            if meta["phase"] == "l1_predict_rewrite":
                return {"skill": f"Revision {n + 1}"}
            if meta["phase"] == "l1_predict":
                return {"prediction": 1 if meta["bucket"] == "GB01-002" or n == 1 else 0}
            if meta["bucket"] == "GB01-002":
                return answer("no_counterexample")
            return answer(["counterexample", "no_counterexample", "uncertain", "uncertain"][n])

        receipt = cli.run_instance(inputs, "GB01", args, lambda _: Model(reply))
        self.assertEqual(receipt["unresolved"], ["GB01-001"])
        self.assertEqual(receipt["selected_rounds"]["GB01-001"], 2)
        self.assertEqual((receipt["rewrites"], receipt["cross_counts"]["uncertain"]), (3, 1))

    def test_fewer_uncertain_cases_breaks_a_tie_even_if_no_draft_passes(self):
        histories = gb_cases()
        histories["F"]["step/2"] = pack(0)
        inputs, args = archive(self.root, "GB01", histories)
        args.l1_check, args.verify_l1, args.l1_rewrites = "predict_cross", "only", 1

        def reply(data, meta):
            if meta["phase"] == "l1_predict_rewrite":
                return {"skill": "Narrower condition."}
            if meta["phase"] == "l1_predict":
                return {"prediction": int(meta["bucket"] == "GB01-002")}
            if meta["bucket"] == "GB01-001" or (meta["round"] and meta["record_id"] == "F/step/1"):
                return answer("no_counterexample")
            return answer("uncertain")

        receipt = cli.run_instance(inputs, "GB01", args, lambda _: Model(reply))
        self.assertEqual(receipt["unresolved"], ["GB01-002"])
        self.assertEqual(receipt["selected_rounds"]["GB01-002"], 1)
        self.assertEqual(receipt["cross_counts"]["uncertain"], 1)

    def test_reject_other_families_and_invalid_or_legacy_reviews(self):
        with self.assertRaisesRegex(ValueError, "multi_select"):
            verification_mode(SimpleNamespace(l1_check="predict_cross"), "unsupported")
        for value in [dict(applicability="applicable", prediction=1, reason="Old protocol."),
                      answer("support"), answer("not_applicable"), dict(answer("uncertain"), prediction=1),
                      dict(verdict="counterexample", reason="Missing claim."),
                      dict(answer("counterexample"), claim=" "), dict(answer("uncertain"), reason=" ")]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                l1_cross.validate(value)
