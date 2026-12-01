"""Replay the full suite and check identifiability within the simulator's effect family."""
import itertools
import json
import tempfile
import unittest
from collections import Counter, deque
from pathlib import Path
from unittest.mock import patch

from .build import build, check_history_split
from .engine import EFFECTS, SLOT_ORDERS, GoalEpisode, advance, given_rules_context, load_rules
from .public import BRANCHES, KEYS, INSTANCES, PredictionSession, inspection_colors, instance_path, load_public, valid_queue
from .scoring import score


def color_order(queue):
    return tuple(card[0] for card in queue)


def possibilities(queue, key, instance):
    """Independent reconstruction using card IDs and the author movement definitions."""
    matches = [card for card in queue if card.startswith(inspection_colors(instance)[key])]
    left, right = matches
    if right in queue[:3]:
        case = "BOTH_LEFT"
    elif left in queue[3:]:
        case = "BOTH_RIGHT"
    else:
        case = "SPLIT"
    if instance != "Q01":
        options = {}
        for i, j in itertools.combinations(range(6), 2):
            cards = list(queue)
            cards[i], cards[j] = cards[j], cards[i]
            options[f"swap_{i+1}_{j+1}"] = tuple(cards)
        for i, card in enumerate(queue):
            rest = tuple(other for other in queue if other != card)
            if i:
                options[f"slot_{i+1}_to_front"] = (card,) + rest
            if i < 5:
                options[f"slot_{i+1}_to_back"] = rest + (card,)
        return case, options
    exchange = {left: right, right: left}
    options = {"swap": tuple(exchange.get(card, card) for card in queue)}
    for label, card in zip(("left", "right"), matches):
        rest = tuple(other for other in queue if other != card)
        options[label + "_to_front"] = (card,) + rest
        options[label + "_to_back"] = rest + (card,)
    return case, options


def matching(options, after):
    return {name for name, state in options.items() if state == tuple(after)}


def shortest(initial, goal, rules, budget):
    target = tuple(goal)
    start = tuple(initial)
    pending = deque([(start, 0)])
    seen = {start}
    while pending:
        queue, depth = pending.popleft()
        if queue == target:
            return depth
        if depth < budget:
            for key in KEYS:
                case, options = possibilities(queue, key, rules.instance)
                after = options[rules[key][case]]
                if after not in seen:
                    seen.add(after)
                    pending.append((after, depth + 1))
    return None


class QueueSuite(unittest.TestCase):
    def test_published_split_and_leak_detection(self):
        histories = {i: load_public(i, "histories.json") for i in INSTANCES}
        questions = {i: load_public(i, "questions.json") for i in INSTANCES}
        check_history_split(histories, questions)

        test = ["R1", "R2", "B1", "B2", "G1", "G2"]
        renamed = ["R7", "R8", "B7", "B8", "G7", "G8"]
        clean = ["R7", "B7", "G7", "R8", "B8", "G8"]
        qs = {"Q01": [{"id": "T01", "before": test, "action": "K1"}], "Q02": []}
        for inst, state in (("Q01", renamed), ("Q02", test)):
            for field in ("initial", "goal", "before", "after"):
                with self.subTest(instance=inst, field=field):
                    step = {"before": clean, "key": "K3", "after": clean}
                    h = {"id": "H01", "initial": clean, "goal": clean, "steps": [step]}
                    record = step if field in step else h
                    record[field] = state
                    with self.assertRaisesRegex(ValueError, f"Q01/T01.*{inst}/H01.*{field}"):
                        check_history_split({inst: [h]}, qs)

    def test_failed_build_does_not_publish_a_partial_suite(self):
        leaked = load_public("Q01", "questions.json")[0]["before"]
        def synthetic_pack(instance, rules, rng, questions):
            rows = [{"id": "H01", "initial": leaked, "goal": leaked, "steps": []}] if instance == "Q12" else []
            return {"public/histories.json": rows}

        with tempfile.TemporaryDirectory() as folder, patch("queue_editor_env.build.build_instance", synthetic_pack):
            out = Path(folder) / "fixtures"
            with self.assertRaisesRegex(ValueError, "Q01/T01.*Q12/H01"):
                build(out)
            self.assertFalse(out.exists())

    def test_histories_and_held_out_predictions(self):
        suite_groups = Counter()
        tables = set()
        for instance in INSTANCES:
            with self.subTest(instance=instance):
                rules = load_rules(instance)
                tables.add(json.dumps(rules, sort_keys=True))
                for row in rules.values():
                    self.assertEqual(set(row), set(BRANCHES))
                    self.assertEqual(len(set(row.values())), 3)
                histories = load_public(instance, "histories.json")
                self.assertEqual({h["id"] for h in histories}, {f"H{i:02}" for i in range(1, 21)})
                questions = {(color_order(h["initial"]), tuple(h["initial"].index(card) for card in h["goal"]))
                             for h in histories}
                self.assertEqual(len(questions), 20)
                self.assertEqual(Counter(h["reward"] for h in histories), {0: 10, 1: 10})
                self.assertGreater(len({len(h["steps"]) for h in histories}), 1)
                self.assertGreater(len({h["budget"] for h in histories}), 1)
                effects = EFFECTS if instance == "Q01" else SLOT_ORDERS
                inferred = {(r,k,b): set(effects) for r,k,b in itertools.product((0,1), KEYS, BRANCHES)}
                train_shapes, train_cards = set(), set()
                for h in histories:
                    self.assertEqual(h["instance_id"], instance)
                    self.assertGreaterEqual(len(h["steps"]), 4)
                    self.assertLessEqual(h["budget"], 8)
                    queues = [tuple(h["initial"]), *(tuple(s["after"]) for s in h["steps"])]
                    self.assertEqual(len(set(queues)), len(queues))
                    distance = shortest(h["initial"], h["goal"], rules, h["budget"])
                    self.assertIsNotNone(distance)
                    self.assertGreaterEqual(distance, 4)
                    game = GoalEpisode(rules, h["initial"], h["goal"], h["budget"])
                    train_shapes.add(color_order(h["goal"]))
                    train_cards.update(h["initial"])
                    for index, s in enumerate(h["steps"], 1):
                        self.assertEqual(s["before"], list(game.queue))
                        case, options = possibilities(s["before"], s["key"], instance)
                        inferred[h["reward"], s["key"], case] &= matching(options, s["after"])
                        obs = game.press(s["key"])
                        self.assertEqual(s["after"], obs["queue"])
                        self.assertEqual(obs["remaining"], h["budget"] - index)
                        self.assertEqual(obs["terminal"], index == len(h["steps"]))
                        train_shapes.update(map(color_order, (s["before"], s["after"])))
                    self.assertEqual(obs["reward"], h["reward"])
                    if not h["reward"]:
                        self.assertEqual(obs["remaining"], 0)
                    with self.assertRaises(ValueError):
                        game.press("K1")
                for (_, key, case), effects in inferred.items():
                    self.assertEqual(effects, {rules[key][case]})
                questions = load_public(instance, "questions.json")
                self.assertEqual({q["id"] for q in questions}, {f"T{i:02}" for i in range(1, 13)})
                self.assertEqual(len({color_order(q["before"]) for q in questions}), 12)
                answers = json.loads((instance_path(instance) / "private/answers.json").read_text())
                self.assertEqual(set(answers), {q["id"] for q in questions})
                groups = Counter()
                for q in questions:
                    self.assertEqual(q["instance_id"], instance)
                    self.assertEqual(set(q), {"id", "instance_id", "action", "before"})
                    self.assertTrue(valid_queue(q["before"]))
                    self.assertTrue(train_cards.isdisjoint(q["before"]))
                    self.assertNotIn(color_order(q["before"]), train_shapes)
                    case, options = possibilities(q["before"], q["action"], instance)
                    groups[q["action"], case] += 1
                    inferred_effect, = inferred[1, q["action"], case]
                    self.assertEqual(list(options[inferred_effect]), answers[q["id"]])
                    self.assertEqual(matching(options, answers[q["id"]]), {inferred_effect})
                self.assertEqual(set(groups), set(itertools.product(KEYS, BRANCHES)))
                suite_groups.update(groups)
                lines = [json.dumps({"id": ident, "next_state": value}) for ident, value in answers.items()]
                scored = score(lines, instance)
                self.assertEqual(scored["correct"], 12)
                for (key, case), count in groups.items():
                    self.assertEqual(scored["by_branch"][key][case], {"correct": count, "total": count})
        self.assertEqual(len(tables), len(INSTANCES))
        self.assertEqual(set(suite_groups.values()), {16})

    def test_matched_cross_history_conflicts(self):
        for instance in INSTANCES:
            hs = {h["id"]: h for h in load_public(instance, "histories.json")}
            pairs = json.loads((instance_path(instance) / "private/contrasts.json").read_text())
            seen = set()
            used = set()
            for pair in pairs:
                self.assertTrue(used.isdisjoint(pair["histories"]))
                used.update(pair["histories"])
                a, b = (hs[i] for i in pair["histories"])
                self.assertNotEqual(a["reward"], b["reward"])
                key = pair["key"]
                idx = pair["step"] - 1
                left, right = a["steps"][idx], b["steps"][idx]
                self.assertEqual(left["key"], key)
                self.assertEqual(right["key"], key)
                expected = list(left["before"])
                expected[2], expected[3] = expected[3], expected[2]
                self.assertEqual(expected, right["before"])
                case_a, opts_a = possibilities(left["before"], key, instance)
                case_b, opts_b = possibilities(right["before"], key, instance)
                self.assertNotEqual(case_a, case_b)
                first = matching(opts_a, left["after"])
                second = matching(opts_b, right["after"])
                self.assertEqual((len(first), len(second)), (1, 1))
                self.assertTrue(first.isdisjoint(second))
                for history, case, effects in ((a, case_a, first), (b, case_b, second)):
                    compatible = set(opts_a)
                    for step in history["steps"]:
                        if step["key"] == key:
                            observed_case, options = possibilities(step["before"], key, instance)
                            self.assertEqual(observed_case, case)
                            compatible &= matching(options, step["after"])
                    self.assertEqual(compatible, effects)
                seen.add((key, case_a, case_b))
            self.assertEqual(seen, {(k,a,b) for k in KEYS for a,b in zip(BRANCHES, BRANCHES[1:])})
            self.assertEqual(len(used), 12)

    def test_public_submission_and_scoring(self):
        question = load_public("Q01", "questions.json")[0]
        payload = json.dumps({"next_state": question["before"]})
        session = PredictionSession(question)
        prompt = session.initial()
        self.assertNotIn("rules", prompt)
        self.assertEqual(prompt["effect_guide"], given_rules_context("Q01")["effect_guide"])
        for case in BRANCHES:
            self.assertIn(case, prompt["branch_guide"])
        self.assertIn("The same action can have different effects in different states.", prompt["protocol"])
        for name in EFFECTS:
            self.assertNotIn(f'"{name}"', json.dumps(prompt))
        self.assertEqual(session.submit(payload), {"recorded": True, "terminal": True})
        with self.assertRaises(ValueError):
            session.submit(payload)
        for bad in ("", "null", '{"next_state":[]}', '{"next_state":[], "next_state":[]}', '{"next_state":NaN}',
                    json.dumps({"next_state": ["R1", "R2", "B1", "B2", "G999", "G998"]})):
            session = PredictionSession(question)
            self.assertEqual(session.submit(bad), {"recorded": False, "terminal": True})
            self.assertTrue(session.done)
        invalid = json.dumps({"id": "T01", "next_state": []})
        result = score([invalid], "Q01")
        self.assertEqual((result["invalid"], result["missing"], result["correct"]), (1, 11, 0))
        for bad in ([invalid, invalid], ['{"id":"T99"}'], ["bad JSON"]):
            with self.assertRaises(ValueError):
                score(bad, "Q01")

    def test_boundaries_and_noop(self):
        initial = ["R1", "B1", "R2", "B2", "G1", "G2"]
        goal = ["B1", "R1", "R2", "B2", "G1", "G2"]
        rules = {"K1": {"BOTH_LEFT": "left_to_front"}, "K2": {"SPLIT": "left_to_front"}}
        game = GoalEpisode(rules, initial, goal, 2)
        self.assertEqual(game.press("K1"), {"queue": initial, "goal": goal, "remaining": 1,
                                            "terminal": False, "reward": None})
        self.assertEqual(game.press("K2")["reward"], 1)
        self.assertEqual(GoalEpisode(rules, initial, goal, 1).press("K1")["reward"], 0)

    def test_given_rules_predict_held_out_queues(self):
        for instance in INSTANCES:
            context = given_rules_context(instance)
            answers = json.loads((instance_path(instance) / "private/answers.json").read_text())
            for q in load_public(instance, "questions.json"):
                with self.subTest(instance=instance, case=q["id"]):
                    before, key = q["before"], q["action"]
                    matches = [c for c in before if c[0] == context["inspection_colors"][key]]
                    count = sum(card in before[:3] for card in matches)
                    entry = context["rules"][key][("BOTH_RIGHT", "SPLIT", "BOTH_LEFT")[count]]
                    if instance == "Q01":
                        cards = dict(zip(("leftmost_match", "rightmost_match"), matches))
                        if entry["operation"] == "swap":
                            a, b = (cards[label] for label in entry["cards"])
                            result = [{a: b, b: a}.get(c, c) for c in before]
                        else:
                            self.assertEqual(entry["operation"], "move")
                            c = cards[entry["card"]]
                            result = [other for other in before if other != c]
                            result.insert({"front": 0, "back": len(result)}[entry["to"]], c)
                    else:
                        self.assertEqual(sorted(entry), [1, 2, 3, 4, 5, 6])
                        result = [before[p - 1] for p in entry]
                    self.assertEqual(result, answers[q["id"]])

    def test_inspection_and_action_targets(self):
        before = ("B1", "R1", "B2", "R2", "G1", "G2")
        expected = ("B1", "G1", "B2", "R2", "R1", "G2")
        self.assertEqual(advance(load_rules("Q02"), before, "K1"), expected)
        for key in KEYS:
            self.assertEqual(Counter(inspection_colors(i)[key] for i in INSTANCES),
                             {"R": 4, "B": 4, "G": 4})
        for instance in INSTANCES:
            question = load_public(instance, "questions.json")[0]
            prompt = PredictionSession(question).initial()
            self.assertEqual(prompt["inspection_colors"], load_public(instance, "inspection_colors.json"))


if __name__ == "__main__":
    unittest.main()
