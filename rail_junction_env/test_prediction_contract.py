import json
import unittest

from .prompts import prediction_messages
from .scoring import grade


class PredictionContractTests(unittest.TestCase):
    def test_condition_follows_payload(self):
        public = {"action": "K2", "inspection_pairs": {"K2": "CD"}, "before": ["AC", "CD"]}
        for extra, phrase in (({}, "best prediction"), ({"histories": []}, "supplied histories"),
                              ({"rules": {"K2": {"direct": "remove AC"}}}, "rules[action][relationship]")):
            data = {**public, **extra}
            system, user = prediction_messages(data)
            self.assertIn(phrase, system["content"])
            self.assertEqual("histories" in system["content"], "histories" in data)
            self.assertEqual(json.loads(user["content"]), data)
            if "rules" in data:
                for relation in ("direct:", "indirect:", "disconnected:"):
                    self.assertIn(relation, system["content"])
            else:
                self.assertIn("The same action can have different effects in different states.", system["content"])
                self.assertNotRegex(system["content"].lower(), r"relationship|branch|route|connected|direct:")

    def test_empty_and_reordered_maps(self):
        self.assertTrue(grade('{"next_state":[]}', [])["strict_correct"])
        self.assertTrue(grade('{"next_state":["EC","BA"]}', ["AB", "CE"])["strict_correct"])

    def test_final_map_and_format_are_independent(self):
        for text, valid, semantic in (
            ('{"next_state":["DC"]}', True, True),
            ('{"next_state":["AC"]}', True, False),
            ('["DC"]', False, False),
            ('{"next_state":["CD"],"reason":"ok"}', False, False),
            ('{"next_state":[],"next_state":["CD"]}', False, False),
            ('{"next_state":["CD","DC"]}', False, False),
            ('{"next_state":["AA"]}', False, False),
            ('```json\n{"next_state":["CD"]}\n```', False, True),
            ('Explanation.\nSo, the final answer is:\n\n{"next_state":["CD"]}', False, True),
            ('<think>The final answer is {"next_state":["CD"]}', False, False),
            ('<think>The final answer is {"next_state":["CD"]}</think>\n{"next_state":["AC"]}', False, False),
            ('The starting map is {"next_state":["CD"]}', False, False),
        ):
            with self.subTest(text=text):
                result = grade(text, ["CD"])
                self.assertEqual(result["format_valid"], valid)
                self.assertEqual(result["semantic_correct"], semantic)
                self.assertEqual(result["strict_correct"], valid and semantic)
