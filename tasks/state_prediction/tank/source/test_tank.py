import json
import unittest
from collections import Counter

from .build import BRANCHES, build
from .engine import GoalEpisode, advance, load_rules
from .public import DATA, PAIRS, PredictionSession, comparison, load_public
from .scoring import score


class TankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load_public("histories.json")
        cls.cases = load_public("questions.json")
        cls.gold = json.loads((DATA / "private" / "answers.json").read_text())
        cls.rules = load_rules()

    def test_worked_example(self):
        row = self.rows[0]
        self.assertEqual((row["id"], row["initial"], row["goal"], row["reward"]),
                         ("H01", [8, 4, 2, 3], [8, 6, 2, 7], 1))
        self.assertEqual([s["valve"] for s in row["steps"]], ["V1", "V2", "V3"] * 2)
        self.assertEqual([s["after"] for s in row["steps"]], [
            [9, 4, 3, 3], [9, 5, 3, 4], [8, 5, 2, 5],
            [9, 5, 3, 5], [9, 6, 3, 6], [8, 6, 2, 7]])

    def test_history_replay_and_reachable_goals(self):
        self.assertEqual(Counter(r["reward"] for r in self.rows), {0: 10, 1: 10})
        self.assertEqual({r["id"] for r in self.rows}, {f"H{i:02}" for i in range(1, 21)})
        counts = Counter()
        for row in self.rows:
            reachable = {tuple(row["initial"])}
            for _ in range(row["budget"]):
                if tuple(row["goal"]) in reachable:
                    break
                reachable = {tuple(advance(self.rules, list(s), v)) for s in reachable for v in PAIRS}
            self.assertIn(tuple(row["goal"]), reachable, row["id"])
            episode = GoalEpisode(self.rules, row["initial"], row["goal"], row["budget"])
            for s in row["steps"]:
                self.assertEqual(episode.levels, s["before"])
                counts[row["reward"], s["valve"], comparison(s["before"], s["valve"])] += 1
                obs = episode.open(s["valve"])
                self.assertEqual(obs["levels"], s["after"])
            self.assertTrue(obs["terminal"])
            self.assertEqual(obs["reward"], row["reward"])
            if not row["reward"]:
                self.assertEqual(obs["remaining"], 0)
                self.assertNotEqual(obs["levels"], row["goal"])
            with self.assertRaises(ValueError):
                episode.open("V1")
        self.assertTrue(all(counts[r, v, b] >= 4 for r in (0, 1) for v, b in BRANCHES))

    def test_held_out_inputs_and_coverage(self):
        seen = {tuple(r["goal"]) for r in self.rows}
        for r in self.rows:
            for s in r["steps"]:
                seen.update((tuple(s["before"]), tuple(s["after"])))
        self.assertEqual(len(self.cases), 12)
        self.assertEqual(set(self.gold), {f"T{i:02}" for i in range(1, 13)})
        endpoints = {tuple(q["before"]) for q in self.cases} | {tuple(v) for v in self.gold.values()}
        self.assertEqual(len(endpoints), 24)
        self.assertTrue(endpoints.isdisjoint(seen))
        history_steps = {(tuple(s["before"]), s["valve"], tuple(s["after"]))
                         for row in self.rows for s in row["steps"]}
        test_steps = {(tuple(q["before"]), q["action"], tuple(self.gold[q["id"]])) for q in self.cases}
        self.assertTrue(test_steps.isdisjoint(history_steps))
        counts = Counter((q["action"], comparison(q["before"], q["action"])) for q in self.cases)
        self.assertEqual(set(counts), set(BRANCHES))
        self.assertEqual(Counter(q["action"] for q in self.cases), {v: 4 for v in PAIRS})
        self.assertEqual(Counter(comparison(q["before"], q["action"]) for q in self.cases),
                         {"HIGH": 4, "EQUAL": 4, "LOW": 4})
        self.assertEqual(set(self.gold), {q["id"] for q in self.cases})
        for q in self.cases:
            self.assertEqual(set(q), {"id", "before", "action"})
            self.assertEqual(advance(self.rules, q["before"], q["action"]), self.gold[q["id"]])

    def test_all_answers_inferable_from_public_histories(self):
        # At positive starting levels the floor cannot mask a unit decrease.
        inferred = {}
        for r in self.rows:
            for s in r["steps"]:
                if min(s["before"]) > 0:
                    key = (s["valve"], comparison(s["before"], s["valve"]))
                    delta = tuple(a - b for a, b in zip(s["after"], s["before"]))
                    self.assertEqual(inferred.setdefault(key, delta), delta)
        self.assertEqual(set(inferred), set(BRANCHES))
        self.assertEqual(inferred["V1", "HIGH"], inferred["V3", "HIGH"])
        predictions = []
        for q in self.cases:
            key = (q["action"], comparison(q["before"], q["action"]))
            after = [max(0, x + d) for x, d in zip(q["before"], inferred[key])]
            predictions.append(json.dumps({"id": q["id"], "next_state": after}))
        self.assertEqual(score(predictions)["correct"], 12)

    def test_prompt_conditions_use_the_approved_rules(self):
        session = PredictionSession(self.cases[0])
        direct, given = (session.initial(c) for c in ("direct", "given_rules"))
        public_protocol, guide = given["protocol"].split("\n\nFor TK01, ", 1)
        self.assertEqual(direct["protocol"], public_protocol)
        self.assertEqual(direct["instruction"], given["instruction"])
        self.assertEqual({k: given[k] for k in self.cases[0]}, self.cases[0])
        from .public import PROTOCOL
        for text in (direct["protocol"], PROTOCOL):
            self.assertIn("Compare the assigned tanks before opening the valve", text)
            for assignment in ("V1 is assigned to tanks A and B", "V2 to B and C", "V3 to C and D"):
                self.assertIn(assignment, text)
            self.assertTrue(all(branch in text for branch in ("HIGH", "EQUAL", "LOW")))
        for valve in PAIRS:
            self.assertEqual(set(given["rules"][valve]), {"HIGH", "EQUAL", "LOW"})
        self.assertIn("rules[action][comparison_case]", guide)
        self.assertNotIn("rules", direct)
        self.assertEqual(given["rules"], self.rules)

    def test_single_submission_and_grading(self):
        case = self.cases[0]
        for line in ('{"next_state":[true,2,3,4]}', '{"next_state":[1,2,3]}',
                     '{"next_state":[1,2,3,-1]}', '{"next_state":[1,2,3,4],"goal":[]}',
                     '{"next_state":[],"next_state":[1,2,3,4]}', 'null', ''):
            session = PredictionSession(case)
            self.assertEqual(session.submit(line), {"recorded": False, "terminal": True})
            with self.assertRaises(ValueError):
                session.submit('{"next_state":[0,0,0,0]}')
        session = PredictionSession(case)
        self.assertEqual(session.submit('{"next_state":[0,0,0,0]}'), {"recorded": True, "terminal": True})
        row = json.dumps({"id": case["id"], "next_state": self.gold[case["id"]]})
        self.assertEqual(score([row])["correct"], 1)
        self.assertEqual(score(['{"id":"T01","next_state":[true,2,3,4]}'])["correct"], 0)
        with self.assertRaises(ValueError):
            score([row, row])

    def test_floor_and_goal_termination(self):
        self.assertEqual(advance(self.rules, [0, 1, 5, 8], "V1"), [0, 2, 4, 8])
        self.assertEqual(advance(self.rules, [10, 6, 4, 8], "V1"), [11, 6, 5, 8])
        ep = GoalEpisode(self.rules, [0, 0, 0, 0], [0, 1, 0, 0], 3)
        self.assertEqual(ep.open("V1"), {"levels": [0, 1, 0, 0], "goal": [0, 1, 0, 0],
                                         "remaining": 2, "terminal": True, "reward": 1})
        with self.assertRaises(ValueError):
            ep.open("V1")

    def test_reproducible_fixtures(self):
        for name, generated in build().items():
            self.assertEqual(json.loads((DATA / name).read_text(encoding="utf-8")), generated)


if __name__ == "__main__":
    unittest.main()
