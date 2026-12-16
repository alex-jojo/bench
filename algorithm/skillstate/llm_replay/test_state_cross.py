"""Offline state prediction checks using public histories and a scripted writer."""
import json
import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from .. import transition_evidence
from ..event_library import training_scope
from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import group
from ..python_replay.prepare_suite import prepare
from ..python_replay.python_triples import project_inputs
from . import l1_cross, l1_prediction, prepare_event_suite, selection_policy, synthesize_skills
from . import synthesize_event_l2 as cli
from . import l2_prompts
from .test_event_l2 import action_rule
from .test_replay import Model


FAMILY = "state_prediction"
TARGETS = {"P01": "colors", "TK01": "levels", "Q01": "queue", "R01": "tracks"}


class StateCross(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_family_plan_uses_all_public_steps_and_fresh_cards(self):
        from skill_experiments.family_inputs import FamilyInputs

        instances = {(FAMILY, iid) for iid in TARGETS}
        audit = prepare(self.root / "inputs", instances=instances)
        with patch.object(prepare_event_suite, "catalog", return_value=instances | {("dependency", "R01")}):
            jobs = prepare_event_suite.build_plan(self.root, "predict_cross", only_family=FAMILY,
                                                  state_no_replay=True)
        self.assertCountEqual([job["instance"] for job in jobs], TARGETS.keys())
        for job in jobs:
            iid = job["instance"]
            self.assertEqual(job["training_cases"], 20)
            self.assertEqual(job["records"], audit[f"{FAMILY}/{iid}"]["actions"])
            self.assertEqual(job["groups"], 9 if iid == "P01" else 3)
            self.assertEqual(job["algorithm"], selection_policy.STATE_VERSION)
            self.assertTrue(job["no_replay"])
            self.assertFalse(job["reuse_l1"])
            check = job["l1_verification"]
            self.assertEqual(check["prediction_target"], TARGETS[iid])
            self.assertEqual(check["algorithm"], l1_cross.VERSION)
            self.assertGreater(check["cross_members"], 0)

        rail = cli.read(self.root / "inputs" / FAMILY / "R-buckets.json")
        row = rail["instances"]["R01"]["buckets"][0]["event_buckets"][0]["members"][0]
        row["condition"]["state"]["value"] = ["stale map"]
        with self.assertRaisesRegex(ValueError, "rebuild.*counterfactual"):
            training_scope(FamilyInputs(FAMILY, "R01"), "R01", rail, selection=True)

    def test_cli_blind_review_rewrite_and_first_proposal(self):
        from skill_experiments.family_inputs import FamilyInputs

        shared_instructions = {}
        for iid, target in {**TARGETS, "Q02": "queue"}.items():
            with self.subTest(instance=iid):
                inputs = FamilyInputs(FAMILY, iid)
                public = inputs.public_rules(iid)
                self.assertTrue(inputs.induction_messages(iid)[0]["content"].startswith(public + "\n\n"))
                rows = list(project_inputs(inputs, iid))
                # Take one record from each of two leaves of the same concrete action.
                tasks = build_tasks(group(rows), iid)
                siblings = l1_cross.siblings(tasks)
                first = next(t for t in tasks if siblings[t["id"]])
                pair = [first, siblings[first["id"]][0]]
                members = [t["evidence"][0] for t in pair]
                subset = [r for r in rows if any((r["case"], r["action_id"]) == (m["case"], m["action_id"])
                                                 for m in members)]
                self.assertEqual(len(subset), 2)
                field = "colors" if target == "colors" else "value"
                expected = {json.dumps(r["condition"]["state"][field]): r["after_state"][field] for r in subset}
                self.assertEqual(len(expected), 2)
                source = self.root / f"{iid}.json"
                source.write_text(json.dumps(group(subset)))
                out = self.root / iid
                calls = Counter()

                def reply(data, meta):
                    phase = meta["phase"]
                    calls[phase] += 1
                    for key in ("reward", "opening", "goal", "terminal", "case", "action_id"):
                        self.assertNotIn(json.dumps(key) + ":", json.dumps(data))
                    if phase == "bucket_skill":
                        self.assertEqual(set(data), {"action", "effect", "transitions"})
                        self.assertEqual(len(data["transitions"]), 1)
                        return {"skill": "track_map_update" if iid == "R01" else "Draft"}
                    if phase in ("l1_predict", "l1_cross_review"):
                        self.assertEqual(data["action"], transition_evidence.action_name(first["event"]))
                        after = expected[json.dumps(data["before"])]
                        if phase == "l1_predict":
                            self.assertEqual(set(data), {"before", "action", "skill"})
                            # A correct guess with a bare label still needs a rewrite on an uncertain review.
                            return {"prediction": after if meta["round"] or iid == "R01" else None}
                        self.assertEqual(set(data), {"before", "action", "skill", "next_state"})
                        self.assertEqual(data["next_state"], after)
                        if not meta["round"]:
                            return dict(verdict="uncertain", claim="No testable claim",
                                        reason="A label alone gives no condition or update.")
                        return dict(verdict="no_counterexample", claim="Revised update", reason="Checked the state.")
                    if phase == "l1_predict_rewrite":
                        own, = data["in_bucket"]
                        other, = data["cross_feedback"]
                        self.assertEqual((other["verdict"], other["claim"]), ("uncertain", "No testable claim"))
                        self.assertEqual(own["expected"], expected[json.dumps(own["before"])])
                        self.assertEqual(other["next_state"], expected[json.dumps(other["before"])])
                        self.assertNotEqual(own["before"], other["before"])
                        return {"skill": "Revised update"}
                    self.assertEqual((phase, meta["round"]), ("propose", 0))
                    self.assertEqual(set(data), {"action", "buckets"})
                    self.assertEqual([b["skill"] for b in data["buckets"]], ["Revised update"] * 2)
                    self.assertCountEqual([r for b in data["buckets"] for r in b["transitions"]],
                                          [transition_evidence.transition(r) for r in subset])
                    return dict(rules=[action_rule(data)], unresolved=[])

                class Writer(Model):
                    def generate(model, prompt, budget, metadata, **kwargs):
                        system, user = prompt
                        self.assertEqual(system["role"], "system")
                        phase = metadata["phase"]
                        if phase == "propose":
                            self.assertEqual(system["content"], l2_prompts.SYSTEM)
                            ref = l2_prompts.reference(FAMILY, public)
                            self.assertEqual(user["content"].count(ref), 1)
                            template = (system["content"], user["content"].rsplit("\n\n", 1)[0].removeprefix(ref))
                        else:
                            self.assertEqual(system["content"].count(public), 1)
                            self.assertTrue(system["content"].endswith(public))
                            self.assertNotIn(public, user["content"])
                            template = (system["content"][:-len(public)], user["content"].rsplit("\n\n", 1)[0])
                        if phase != "l1_predict":  # Prediction has a target-specific output type.
                            self.assertEqual(template, shared_instructions.setdefault(phase, template))
                        instruction = " ".join(prompt[-1]["content"].rsplit("\n\n", 1)[0].split())
                        if metadata["phase"] == "bucket_skill":
                            self.assertIn("selected for the same action and effect", instruction)
                            self.assertIn("a condition testable on before", instruction)
                            self.assertIn("one concise English paragraph", instruction)
                            self.assertNotRegex(instruction, r"\b\d+\s+words?\b")
                        elif metadata["phase"] == "l1_cross_review":
                            self.assertIn("only claims explicitly stated in the skill", instruction)
                            self.assertIn('return uncertain with claim "No testable claim"', instruction)
                        elif metadata["phase"] == "l1_predict_rewrite":
                            self.assertIn("positive examples", instruction)
                            self.assertIn("check the revised rule against both groups", instruction)
                            self.assertRegex(instruction, r"at most\s+150 words")
                        elif metadata["phase"] == "propose":
                            self.assertIn("Write one rule for the supplied action", instruction)
                        return super().generate(prompt, budget, metadata, **kwargs)

                argv = ["writer", iid, "--family", FAMILY, "--buckets", str(source), "--output", str(out),
                        "--l1-check", "predict_cross", "--no-replay", "--gpu", "0", "--port", "19210"]
                with patch("sys.argv", argv), patch.object(synthesize_skills, "model_factory",
                                                           return_value=lambda _: Writer(reply)), \
                        patch("algorithm.skillstate.python_replay.python_triples.project_inputs", return_value=subset):
                    self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
                self.assertEqual(calls, dict(bucket_skill=2, l1_predict=4, l1_cross_review=4,
                                             l1_predict_rewrite=2, propose=1))
                self.assertEqual(cli.read(out / "L1" / FAMILY / iid / "manifest.json")["prompt_version"],
                                 "state_transition_predict_v4")
                folder = out / "L2" / FAMILY / iid
                job = dict(family=FAMILY, instance=iid, cards=2, records=2, groups=1, no_replay=True,
                           algorithm=selection_policy.STATE_VERSION, verification_protocol=None,
                           l1_verification=dict(mode="predict_cross", algorithm=l1_cross.VERSION,
                                                max_rewrites=3, prediction_target=target, cross_members=2))
                self.assertEqual(prepare_event_suite.validate_library(folder, job), (folder / "SKILL.md").read_bytes())
                check = cli.read(folder / "manifest.json")["l1_verification"]
                self.assertEqual((check["passed_initially"], check["passed"], check["rewrites"]), (0, 2, 2))
                self.assertFalse(list(folder.rglob("verification.json")))

    def test_track_order_and_direction_only_are_immaterial(self):
        self.assertTrue(l1_prediction.matches("tracks", ["CB", "BA"], ["AB", "BC"]))
        self.assertTrue(l1_prediction.matches("tracks", [], []))
        self.assertFalse(l1_prediction.matches("tracks", ["AB", "BA"], ["AB"]))
        self.assertFalse(l1_prediction.matches("tracks", ["AC"], ["AB"]))
        self.assertFalse(l1_prediction.matches("queue", ["B1", "B2"], ["B2", "B1"]))
        self.assertFalse(l1_prediction.matches("levels", [1, 2, 0, 1], [2, 1, 0, 1]))
        self.assertFalse(l1_prediction.matches("colors", "000011001", "000011010"))
