import json
import unittest

from .prompts import prediction_messages
from .scoring import grade


class PredictionContractTests(unittest.TestCase):
    def test_conditions_share_the_system_prompt(self):
        public = {"action": "K2", "inspection_pairs": {"K2": "CD"}, "before": ["AC", "CD"]}
        expected, _ = prediction_messages(public)
        for extra in ({}, {"histories": []}, {"rules": {"K2": {"direct": "remove AC"}}},
                      {"reference_context": {"kind": "skill", "content": "learned skill"}}):
            data = {**public, **extra}
            system, user = prediction_messages(data)
            self.assertEqual(system, expected)
            self.assertEqual(json.loads(user["content"]), data)
            for relation in ("direct:", "indirect:", "disconnected:"):
                self.assertIn(relation, system["content"])
        self.assertIn("rules[action][relationship]", expected["content"])
        self.assertIn("The same action can have different effects in different states.", expected["content"])
        self.assertNotRegex(expected["content"], r"(?:add|remove) [A-E]{2}\b")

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
