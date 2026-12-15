"""Check the public interface and exact-set scoring across all four datasets."""
import json
import unittest
from unittest.mock import patch

from . import INSTANCES, histories, messages, policy, profile_for_record, question, required_ids, score
from .verify_rules import selected_ids


class SelectionTests(unittest.TestCase):
    def test_given_rules_match_both_protocols_and_all_answer_keys(self):
        from experiments.four_systems.experiment import Env

        for instance in INSTANCES:
            rules = policy(instance)
            env = Env(instance)
            self.assertEqual(env.rules(), rules, instance)
            for case in env.tests:
                with self.subTest(instance=instance, case=case["id"]):
                    public = question(instance, case["id"])
                    actual = selected_ids(rules, public["catalog"], public["profile"])
                    self.assertEqual(actual, required_ids(instance, case["id"]))
                    _, user = env.case_opening(case, "given_rules", rules, show_step_rewards=False)
                    self.assertEqual(user["content"].count("### Reference material (rules)\n\n" + rules), 1)

    def test_suite(self):
        self.assertEqual(len(INSTANCES), 48)
        for instance in INSTANCES:
            records = histories(instance)
            self.assertEqual(len({r["id"] for r in records}), 20)
            training = {frozenset(profile_for_record(instance[:2], row).items()) for row in records}
            self.assertEqual(len(training), 20, instance)
            for n in range(1, 13):
                case = f"Q{n:02d}"
                with self.subTest(instance=instance, case=case):
                    public = question(instance, case)
                    self.assertNotIn(frozenset(public["profile"].items()), training)
                    self.assertEqual(len(public["profile"]), 5)
                    self.assertEqual(set(public), {"instance", "case", "profile", "catalog"})
                    with patch("multi_select.policy", side_effect=AssertionError), \
                         patch("multi_select.required_ids", side_effect=AssertionError):
                        direct = messages(instance, case)
                    given = messages(instance, case, "given_rules")
                    self.assertEqual(direct[0], given[0])
                    scene = direct[1]["content"]
                    self.assertTrue(scene.startswith("# "))
                    self.assertIn(f"{instance}/{case}", scene)
                    for key, name in public["catalog"].items():
                        self.assertIn(f"| {key} | {name} |", scene)
                    self.assertEqual(given[1]["content"], scene + "\n\n### Reference material (rules)\n\n" + policy(instance))
                    self.assertIn(policy(instance), given[1]["content"])
                    gold = sorted(required_ids(instance, case), reverse=True)
                    self.assertTrue(score(instance, case, json.dumps({"selected": gold}))["exact"])
                    self.assertFalse(score(instance, case, json.dumps({"selected": gold[1:]}))["exact"])

    def test_answer_format(self):
        for response in ('{"selected":["a","b","b"]}', '{"selected":["A","B"]}',
                         '{"selected":["a","b","x"]}', '{"selected":"ab"}', '{"selected":[]}',
                         '{"selected":[],"selected":["a","b"]}', '{"selected":["a","b"],"extra":1}',
                         '{"selected":["a","b"]} {}', '```json\n{"selected":["a","b"]}\n```'):
            self.assertFalse(score("GB01", "Q01", response)["exact"], response)

    def test_reference_conditions(self):
        text = messages("PR01", "Q01", "direct20")[1]["content"]
        self.assertIn('"id":"R20"', text)
        text = messages("OL01", "Q01", "skill", skill="Learned conditions.")[1]["content"]
        self.assertIn("Learned conditions.", text)
        with self.assertRaises(ValueError):
            messages("OL01", "Q01", "skill")
