"""Check model-facing context placement across all five state prediction conditions."""
import json
import unittest

from skill_experiments.family_inputs import FamilyInputs
from skill_experiments.qwen_merge20 import PROMPT, merge_messages


class StatePromptTests(unittest.TestCase):
    def test_public_context_is_the_first_and_only_copy(self):
        for prefix in ("P", "TK", "Q", "R"):
            for n in range(1, 13):
                iid = f"{prefix}{n:02}"
                with self.subTest(instance=iid):
                    a = FamilyInputs("state_prediction", iid)
                    public = a.merge_context()
                    def check(messages):
                        system, user = messages
                        self.assertEqual((system["role"], user["role"]), ("system", "user"))
                        self.assertTrue(system["content"].startswith(public + "\n\n"))
                        for section in public.split("\n\n"):
                            self.assertEqual(system["content"].count(section), 1, section)
                            self.assertNotIn(section, user["content"])
                        return user["content"]

                    for trace in [None, *(r["id"] for r in a.histories)]:
                        body = json.loads(check(a.induction_messages(iid, trace)))
                        self.assertEqual(body, {"trajectories": a.histories if trace is None else
                                                [next(r for r in a.histories if r["id"] == trace)]})
                    parts = [(r["id"], "learned effect") for r in a.histories]
                    check(merge_messages(iid, parts, PROMPT.read_text(), public_context=public, public_first=True))
                    given = a.prediction_cases(given_rules=True)
                    for qid, opening in a.public_cases().items():
                        question = json.loads(check(opening))
                        for field in ("layout", "inspection_colors", "inspection_pairs", "branch_guide", "protocol"):
                            self.assertNotIn(field, question)
                        oracle = json.loads(check(given[qid]))
                        self.assertTrue(oracle.pop("rules"))
                        self.assertEqual(oracle, question)
                        logs = json.loads(check(a.history_messages(qid)))
                        evidence = logs.pop("reference_context")
                        self.assertEqual(json.loads(evidence["content"]), {"trajectories": a.histories})
                        self.assertEqual(logs, question)
                        for skill in ("pooled skill", "merged skill", "retrieved skills"):
                            body = json.loads(check(a.skill_messages(qid, opening, skill)))
                            self.assertEqual(body.pop("reference_context"), {"kind":"skill", "content":skill})
                            self.assertEqual(body, question)

