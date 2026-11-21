"""Check the public interface and both scoring metrics across all four datasets."""
import json
import unittest
from unittest.mock import patch

from . import INSTANCES, histories, messages, policy, question, required_ids, score


class SelectionTests(unittest.TestCase):
    def test_suite(self):
        self.assertEqual(len(INSTANCES), 48)
        for instance in INSTANCES:
            records = histories(instance)
            self.assertEqual(len({r["id"] for r in records}), 20)
            for n in range(1, 13):
                case = f"Q{n:02d}"
                with self.subTest(instance=instance, case=case):
                    public = question(instance, case)
                    self.assertEqual(len(public["profile"]), 5)
                    self.assertEqual(set(public), {"instance", "case", "profile", "catalog"})
                    with patch("multi_select.policy", side_effect=AssertionError), \
                         patch("multi_select.required_ids", side_effect=AssertionError):
                        direct = messages(instance, case)
                    given = messages(instance, case, "given_rules")
                    self.assertEqual(direct[0], given[0])
                    self.assertEqual(json.loads(direct[1]["content"]), public)
                    self.assertTrue(given[1]["content"].endswith(direct[1]["content"]))
                    self.assertIn(policy(instance), given[1]["content"])
                    gold = sorted(required_ids(instance, case), reverse=True)
                    full = score(instance, case, json.dumps({"selected": gold}))
                    self.assertEqual((full["exact"], full["partial_score"]), (True, 1.0))
                    if gold:
                        subset = score(instance, case, json.dumps({"selected": gold[1:]}))
                        self.assertEqual((subset["exact"], subset["partial_score"]),
                                         (False, (len(gold) - 1) / len(gold)))

    def test_answer_format(self):
        for response in ('{"selected":["a","b","b"]}', '{"selected":["A","B"]}',
                         '{"selected":["a","b","x"]}', '{"selected":"ab"}', '{"selected":[]}',
                         '{"selected":[],"selected":["a","b"]}', '{"selected":["a","b"],"extra":1}',
                         '{"selected":["a","b"]} {}', '```json\n{"selected":["a","b"]}\n```'):
            result = score("GB01", "Q01", response)
            self.assertEqual((result["exact"], result["partial_score"]), (False, 0.0), response)

    def test_extra_ids_and_empty_target(self):
        for chosen in (["a", "b", "c"], ["a", "c"]):
            result = score("GB01", "Q01", json.dumps({"selected": chosen}))
            self.assertIsNone(result["format_error"])
            self.assertEqual((result["exact"], result["partial_score"]), (False, 0.0))
        with patch("multi_select.required_ids", return_value=set()):
            for chosen, exact in (([], True), (["a"], False)):
                result = score("GB01", "Q01", json.dumps({"selected": chosen}))
                self.assertEqual((result["exact"], result["partial_score"]), (exact, float(exact)))

    def test_reference_conditions(self):
        text = messages("PR01", "Q01", "direct20")[1]["content"]
        self.assertIn('"id":"R20"', text)
        text = messages("OL01", "Q01", "skill", skill="Learned conditions.")[1]["content"]
        self.assertIn("Learned conditions.", text)
        with self.assertRaises(ValueError):
            messages("OL01", "Q01", "skill")
