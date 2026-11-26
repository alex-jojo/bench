"""Check the published short-history suites at their public evaluation entry points."""
import json
import unittest
from collections import Counter

from skill_experiments.family_inputs import FamilyInputs
from state_prediction_env import short_histories as board
from state_prediction_env.core import advance, BUTTONS
from state_prediction_env.dataset import CLICK_VALUE_GUIDE, PuzzleDataset
from state_prediction_env.instances import PuzzleInstance
from tank_env import short_histories as tank
from tank_env.engine import GoalEpisode
from tank_env.public import CASES, PAIRS, INSTANCES, comparison, instance_dir, load_public


class ShortHistoryTests(unittest.TestCase):
    def check_pack(self, rows, reward):
        self.assertEqual(len(rows), 20)
        self.assertEqual({len(h["steps"]) for h in rows}, set(range(4, 9)))
        self.assertEqual(Counter(h[reward] for h in rows), {0: 10, 1: 10})

    def test_board_replay_identification_and_holdout(self):
        reserved = board.reserved_states()
        for folder in sorted(board.SOURCE.glob("P??")):
            instance = folder.name
            with self.subTest(instance=instance):
                adapter = FamilyInputs("state_prediction", instance)
                data = PuzzleDataset(board.SUITE / instance)
                model = PuzzleInstance.from_data(data.root)
                layout = [tile["glyph"] for tile in data.layout()["tiles"]]
                rows = adapter.training(instance)
                self.check_pack(rows, "terminal_reward")
                self.assertIn(CLICK_VALUE_GUIDE, str(adapter.induction_messages(instance)))
                self.assertIn(CLICK_VALUE_GUIDE, str(adapter.public_cases()["T01"]))
                inferred = board.unique_rules(layout, rows)
                self.assertIsNotNone(inferred)
                for row in rows:
                    initial = row["initial_observation"]
                    state = initial["colors"]
                    remaining = initial["remaining_clicks"]
                    self.assertNotIn(board.number(state), reserved)
                    self.assertNotIn(board.number(initial["goal_colors"]), reserved)
                    for s in row["steps"]:
                        self.assertEqual(s["before"]["colors"], state)
                        self.assertEqual(s["before"]["remaining_clicks"], remaining)
                        state = model.predict(state, s["action"]["button"])
                        remaining -= 1
                        self.assertEqual(s["after"]["colors"], state)
                        self.assertNotIn(board.number(state), reserved)
                        self.assertEqual(s["after"]["remaining_clicks"], remaining)
                    self.assertEqual(row["terminal_reward"], int(state == initial["goal_colors"]))
                    self.assertTrue(row["terminal_reward"] or remaining == 0)
                gold = data.answers()
                for q in data.questions():
                    key = q["action"]
                    rule = inferred[layout[BUTTONS.index(key)]]
                    self.assertEqual(advance(q["before"], key, rule), gold[q["id"]]["next_state"])

    def test_tank_replay_identification_and_holdout(self):
        reserved = tank.held_out()
        for instance in INSTANCES:
            with self.subTest(instance=instance):
                adapter = FamilyInputs("state_prediction", instance)
                rows = adapter.training(instance)
                self.check_pack(rows, "reward")
                self.assertIn("Use HIGH", str(adapter.induction_messages(instance)))
                self.assertIn("Use HIGH", str(adapter.public_cases()["T01"]))
                gold = json.loads((instance_dir(instance) / "private/answers.json").read_bytes())
                for reward in (0, 1):
                    subset = [h for h in rows if h["reward"] == reward]
                    effects = tank.recover(subset)
                    self.assertEqual(set(effects), set(tank.BRANCHES))
                    table = {v: {b: effects[v, b] for b in CASES} for v in PAIRS}
                    for h in subset:
                        ep = GoalEpisode(table, h["initial"], h["goal"], h["budget"])
                        self.assertNotIn(tuple(h["initial"]), reserved)
                        self.assertNotIn(tuple(h["goal"]), reserved)
                        for step in h["steps"]:
                            self.assertEqual(ep.levels, step["before"])
                            result = ep.open(step["valve"])
                            self.assertEqual(result["levels"], step["after"])
                            self.assertNotIn(tuple(step["after"]), reserved)
                        self.assertTrue(result["terminal"])
                        self.assertEqual(result["reward"], reward)
                    for q in load_public("questions.json", instance):
                        old, valve = q["before"], q["action"]
                        delta = effects[valve, comparison(old, valve)]
                        self.assertEqual([max(0, x+d) for x, d in zip(old, delta)], gold[q["id"]])
