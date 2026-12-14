"""Check skill-stage public inputs independently of learned text and held-out answers."""
import json
import unittest

from multi_select import question
from skill_experiments import bool_protocol
from skill_experiments.bool_skills import evidence
from skill_experiments.family_inputs import FamilyInputs
from skill_experiments.public_rules import skill_rules
from skillopt_bench.benchmarks import history


class LearningContextTests(unittest.TestCase):
    def test_boolean_public_context_matches_single_induction(self):
        for family in bool_protocol.TASKS:
            for n in range(1, 13):
                iid = f"{family}{n:02}"
                adapter = evidence(iid)
                rows = adapter.training(iid)
                shared = skill_rules(adapter, iid, rows)
                expected = rows[0]["initial_observation"]["options"]
                with self.subTest(instance=iid):
                    self.assertIn(bool_protocol.allowed_labels(expected), shared)
                    for row in rows:
                        self.assertIn(shared, adapter.induction_messages(iid, row["id"])[0]["content"])
                    changed = {**rows[-1]["initial_observation"], "options": list(reversed(expected))}
                    with self.assertRaises(ValueError):
                        skill_rules(adapter, iid, [rows[0], {**rows[-1], "initial_observation": changed}])

    def test_catalog_visibility_across_skill_stages(self):
        for protocol in ("interactive", "selection"):
            for family in ("GB", "PR", "MR", "OL"):
                iid = family + "01"
                adapter = FamilyInputs("multi_select", iid, protocol=protocol)
                env = adapter.selection
                rules = skill_rules(env, iid)
                names = list(question(iid, "Q01")["catalog"].values())
                visible = family != "PR" or protocol == "interactive"
                case = adapter.public_cases()["Q01"]
                creation = adapter.creation_inputs(case)
                with self.subTest(protocol=protocol, instance=iid):
                    self.assertEqual(visible, all(v.casefold() in rules.casefold() for v in names))
                    self.assertEqual(rules, adapter.merge_context())
                    self.assertEqual(rules, creation["context"])
                    self.assertNotRegex(str(creation).lower(), r"one json object per turn|example action shape|send the final action on its own turn")
                    self.assertEqual(visible, all(v.casefold() in str(creation).casefold() for v in names))
                    self.assertTrue(all(v.casefold() in str(case).casefold() for v in names))
                    for rollout, events in history(family.lower(), env, iid):
                        induction = env.induction(rollout["id"])
                        self.assertEqual(visible, all(v.casefold() in str(induction).casefold() for v in names))
                        self.assertEqual(rules, rollout["target_system_prompt"])
                        reflection = str([rules, events]).casefold()
                        self.assertEqual(visible, all(v.casefold() in reflection for v in names))
                        if family in ("MR", "OL"):
                            initial = json.loads(events[0]["content"])
                            self.assertIsInstance(initial["request"], str)
                            self.assertEqual(initial["on" if family == "MR" else "draft"], [])
                            self.assertNotIn("flags", initial)
                            self.assertNotIn("booking", initial)
