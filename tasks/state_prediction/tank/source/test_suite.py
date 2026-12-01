import json
import unittest
from collections import Counter
from itertools import combinations

from .build_suite import build_suite
from .engine import load_rules
from .public import CASES, DATA, INSTANCES, PAIRS, PROMPTS, PredictionSession, instance_dir, load_public
from .scoring import score


class SuiteTests(unittest.TestCase):
    def test_public_questions_and_instance_rules(self):
        reserved = set()
        for history in load_public("histories.json"):
            reserved.update((tuple(history["initial"]), tuple(history["goal"])))
            for step in history["steps"]:
                reserved.update((tuple(step["before"]), tuple(step["after"])))

        total = Counter()
        tables = []
        protocol, output = (PROMPTS / "direct.txt").read_text(encoding="utf-8").strip().rsplit("\n\n", 1)
        for instance in INSTANCES:
            with self.subTest(instance=instance):
                rules = load_rules(instance)
                gold = json.loads((instance_dir(instance) / "private/answers.json").read_text())
                cases = load_public("questions.json", instance)
                ids = {f"T{i:02}" for i in range(1, 13)}
                self.assertEqual(len(cases), 12)
                self.assertEqual({q["id"] for q in cases}, ids)
                self.assertEqual(set(gold), ids)
                counts, boundaries, predictions = Counter(), Counter(), []
                for q in cases:
                    self.assertEqual(q.get("instance_id", "TK01"), instance)
                    session = PredictionSession(q)
                    direct = session.initial("direct")
                    self.assertTrue(direct["protocol"].startswith(protocol + "\n\n"))
                    self.assertEqual(direct["instruction"], output)
                    given = session.initial("given_rules")
                    self.assertEqual(given["protocol"], direct["protocol"])
                    self.assertEqual(given["instruction"], direct["instruction"])
                    self.assertNotIn("rules", direct)
                    self.assertIn("rules[action][comparison_case]", direct["protocol"])
                    self.assertNotIn("{", direct["protocol"])
                    parsed = given["rules"]
                    for branches in parsed.values():
                        self.assertEqual(set(branches), set(CASES))
                        self.assertTrue(all(len(v) == 4 and set(v) <= {-1, 0, 1} and any(v)
                                            for v in branches.values()))
                    self.assertEqual(parsed, rules)
                    before, valve = q["before"], q["action"]
                    index = ("V1", "V2", "V3").index(valve)
                    left, right = before[index:index + 2]
                    branch = "LOW" if left < right else ("HIGH" if left > right else "EQUAL")
                    raw = [x + d for x, d in zip(before, parsed[valve][branch])]
                    after = [max(0, x) for x in raw]
                    self.assertEqual(after, gold[q["id"]])
                    self.assertNotEqual(before, after)
                    self.assertNotIn(tuple(before), reserved)
                    self.assertNotIn(tuple(after), reserved)
                    reserved.update((tuple(before), tuple(after)))
                    counts[valve, branch] += 1
                    boundaries["floor"] += min(raw) < 0
                    boundaries["above_ten"] += max(after) > 10
                    self.assertTrue(session.submit(json.dumps({"next_state": after}))["recorded"])
                    predictions.append(json.dumps({"id": q["id"], "next_state": after}))
                self.assertEqual(score(predictions, instance)["correct"], 12)
                self.assertEqual(sorted(counts.values()), [1] * 6 + [2] * 3)
                self.assertEqual([sum(counts[v, c] for c in CASES) for v in PAIRS], [4] * 3)
                self.assertEqual([sum(counts[v, c] for v in PAIRS) for c in CASES], [4] * 3)
                self.assertTrue(all(boundaries[b] >= 1 for b in ("floor", "above_ten")))
                tables.append([rules[v][c] for v in PAIRS for c in CASES])
                total.update(counts)
        self.assertEqual(total, {(v, c): 16 for v in PAIRS for c in CASES})
        self.assertTrue(all(a != b for a, b in combinations(tables, 2)))

    def test_reproducible_expansion(self):
        for name, value in build_suite().items():
            self.assertEqual(json.loads((DATA.parent / name).read_text(encoding="utf-8")), value)


if __name__ == "__main__":
    unittest.main()
