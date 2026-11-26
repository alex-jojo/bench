"""Check the published questions and recover their answers from training evidence."""
import json
import unittest
from collections import Counter
from itertools import combinations
from pathlib import Path

from .build_histories import BITS, KEYS, read_rules, shortest_distances, transitions


DATA = Path(__file__).resolve().parent / "data"
TRACKS = {"".join(edge) for edge in combinations("ABCDE", 2)}


def read(directory, file):
    return json.loads((directory / file).read_text(encoding="utf-8"))


def relationship(tracks, pair):
    if pair in tracks:
        return "direct"
    reached = {pair[0]}
    frontier = [pair[0]]
    while frontier:
        station = frontier.pop()
        for edge in tracks:
            if station in edge:
                neighbor = edge[1] if edge[0] == station else edge[0]
                if neighbor not in reached:
                    reached.add(neighbor)
                    frontier.append(neighbor)
    return "indirect" if pair[1] in reached else "disconnected"


class PredictionTests(unittest.TestCase):
    def track_set(self, values):
        self.assertIsInstance(values, list)
        tracks = frozenset("".join(sorted(value)) for value in values)
        self.assertEqual(len(tracks), len(values))
        self.assertTrue(tracks <= TRACKS)
        return tracks

    def test_cases_against_histories(self):
        training_maps, test_maps, result_maps = set(), set(), set()
        rules = read_rules()
        for i in range(1, 13):
            instance = f"R{i:02}"
            folder = DATA / instance
            pairs = read(folder, "public/inspection_pairs.json")
            graph, _ = transitions(rules[instance])
            by_reward = {0: {}, 1: {}}
            histories = read(folder, "public/histories.json")
            self.assertEqual(Counter(h["reward"] for h in histories), {0: 10, 1: 10})
            for history in histories:
                edits = by_reward[history["reward"]]
                state, goal = (self.track_set(history[k]) for k in ("initial", "goal"))
                budget = history["budget"]
                length = len(history["steps"])
                self.assertTrue(4 <= length <= budget <= 8)
                distances = shortest_distances(graph, sum(BITS[t] for t in state))
                self.assertTrue(4 <= distances[sum(BITS[t] for t in goal)] <= budget)
                visited = {state}
                training_maps.update(self.track_set(history[k]) for k in ("initial", "goal"))
                for step in history["steps"]:
                    before, after = (self.track_set(step[k]) for k in ("before", "after"))
                    training_maps.update((before, after))
                    self.assertEqual(state, before)
                    self.assertNotEqual(before, goal)
                    self.assertNotIn(after, visited)
                    visited.add(after)
                    state = after
                    self.assertEqual(len(before ^ after), 1)
                    key = step["key"]
                    condition = key, relationship(before, pairs[key])
                    successor = graph[sum(BITS[t] for t in before)][KEYS.index(key)]
                    self.assertEqual(successor, sum(BITS[t] for t in after))
                    edit = (after - before, before - after)
                    self.assertEqual(edits.setdefault(condition, edit), edit)
                self.assertEqual(history["reward"], int(state == goal))
                if not history["reward"]:
                    self.assertEqual(length, budget)
            edits = by_reward[1]
            self.assertEqual(len(edits), 9)
            self.assertEqual(edits, by_reward[0])

            questions = read(folder, "public/questions.json")
            answers = read(folder, "private/answers.json")
            ids = [f"T{j:02}" for j in range(1, 13)]
            self.assertEqual([q["id"] for q in questions], ids)
            self.assertEqual(set(answers), set(ids))
            keys, observable = Counter(), set()
            for q in questions:
                with self.subTest(instance=instance, question=q["id"]):
                    self.assertEqual(set(q), {"id", "instance_id", "before", "action"})
                    self.assertEqual(q["instance_id"], instance)
                    before = self.track_set(q["before"])
                    self.assertNotIn(before, test_maps)
                    test_maps.add(before)
                    key = q["action"]
                    condition = key, relationship(before, pairs[key])
                    keys[key] += 1
                    add, remove = edits[condition]
                    answer = self.track_set(answers[q["id"]])
                    self.assertEqual(answer, (before | add) - remove)
                    result_maps.add(answer)
                    if answer != before:
                        observable.add(condition)
            self.assertEqual(keys, {"K1": 4, "K2": 4, "K3": 4})
            self.assertEqual(observable, set(edits))
        self.assertEqual(len(test_maps), 144)
        self.assertFalse(training_maps & test_maps)
        self.assertFalse(training_maps & result_maps)
