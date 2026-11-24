import json
import unittest

from .prompts import prediction_messages
from .scoring import grade


class PredictionContractTests(unittest.TestCase):
    def test_condition_follows_payload(self):
        public = {"key": "K2", "inspection_pairs": {"K2": "CD"}, "before": ["AC", "CD"]}
        for extra, phrase in (({}, "best prediction"), ({"histories": []}, "supplied histories"),
                              ({"rules": {"K2": {"direct": "remove AC"}}}, "rules[key][relationship]")):
            data = {**public, **extra}
            system, user = prediction_messages(data)
            self.assertIn(phrase, system["content"])
            self.assertEqual("histories" in system["content"], "histories" in data)
            self.assertEqual(json.loads(user["content"]), data)

    def test_final_map_and_format_are_independent(self):
        for text, valid, semantic in (
            ('["DC"]', True, True),
            ('["AC"]', True, False),
            ('```json\n["CD"]\n```', False, True),
            ('Explanation.\nSo, the final answer is:\n\n["CD"]', False, True),
            ('<think>The final answer is ["CD"]', False, False),
            ('<think>The final answer is ["CD"]</think>\n["AC"]', False, False),
            ('The starting map is ["CD"]', False, False),
        ):
            with self.subTest(text=text):
                result = grade(text, ["CD"])
                self.assertEqual(result["format_valid"], valid)
                self.assertEqual(result["semantic_correct"], semantic)
                self.assertEqual(result["strict_correct"], valid and semantic)
