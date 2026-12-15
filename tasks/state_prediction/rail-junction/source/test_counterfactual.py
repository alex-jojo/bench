"""Audit counterfactual prompts and independently infer the answers from histories."""
import json
import unittest
from collections import defaultdict

from state_transition_protocol import REFERENCE_GUIDE

from .counterfactual import OUT, ROOT, WORLD, messages, native_test_maps, read, encode
from .test_questions import relationship


class CounterfactualTests(unittest.TestCase):
    def test_native_inputs_exclude_training_and_regular_test_maps(self):
        from .build_questions import training_maps
        training = training_maps(WORLD)
        displayed = read(OUT / "public/questions.json")
        self.assertTrue(training.isdisjoint(encode(q["before"]) for q in displayed.values()))
        for instance, maps in native_test_maps().items():
            questions = read(ROOT / "data" / instance / "public/questions.json")
            self.assertTrue(maps.isdisjoint(training))
            self.assertTrue(maps.isdisjoint(encode(q["before"]) for q in questions))

    def test_default_runners_use_the_published_split(self):
        from skill_experiments.family_inputs import FamilyInputs
        from .counterfactual import PAIRS, world_data
        from .build_histories import read_rules
        from .run_baselines import build_cases

        assigned = read(OUT / "private/cases.json")
        expected = {(world, row["stimulus"]): row["after"]
                    for world, rows in assigned.items() for row in rows}
        jobs = build_cases()
        self.assertEqual(len(jobs), 2 * len(expected))
        direct = {}
        for condition, world, stimulus, prompt, seed, answer in jobs:
            self.assertEqual(answer, expected[world, stimulus])
            if condition == "direct":
                self.assertEqual(direct.setdefault(stimulus, (prompt, seed)), (prompt, seed))
        self.assertEqual(len(direct), 30)
        for world, native in read_rules().items():
            adapter = FamilyInputs("state_prediction", world)
            self.assertEqual(adapter.histories, world_data(world, native)[2])
            self.assertEqual(adapter.instructions["inspection_pairs"], PAIRS)
            cases = adapter.public_cases()
            self.assertEqual(set(cases), {r["stimulus"] for r in assigned[world]})
            context = adapter.merge_context()
            prompts = [adapter.induction_messages(world, h["id"]) for h in adapter.histories]
            for stimulus, neutral in cases.items():
                self.assertEqual(neutral, direct[stimulus][0])
                prompts.extend((adapter.history_messages(stimulus),
                                adapter.skill_messages(stimulus, neutral, "sample skill")))
            for system, user in prompts:
                shared = system["content"].replace(REFERENCE_GUIDE + "\n\n", "", 1)
                self.assertTrue(shared.startswith(context))
                self.assertEqual(shared.count(context), 1)
                self.assertNotIn(context, user["content"])

    def test_public_inputs_and_training_evidence(self):
        questions = read(OUT / "public/questions.json")
        cases = read(OUT / "private/cases.json")
        self.assertEqual(set(cases), set(WORLD))
        by_prompt = defaultdict(list)
        seen = set()
        for instance, rows in cases.items():
            self.assertEqual(len({row["stimulus"] for row in rows}), 12)
            self.assertEqual(len(rows), 12)
            first = rows[0]["stimulus"]
            user = json.loads(messages(instance, first, "histories")[1]["content"])
            evidence = json.loads(user["reference_context"]["content"])
            self.assertEqual(len(evidence["trajectories"]), 20)
            self.assertEqual(len({(frozenset(h["initial"]), frozenset(h["goal"]))
                                  for h in evidence["trajectories"]}), 20)
            edits = {}
            for history in evidence["trajectories"]:
                self.assertNotIn("instance_id", history)
                seen.update(frozenset(history[k]) for k in ("initial", "goal"))
                for step in history["steps"]:
                    before, after = (frozenset(step[k]) for k in ("before", "after"))
                    seen.update((before, after))
                    key = step["key"]
                    cond = key, relationship(before, questions[first]["inspection_pairs"][key])
                    change = after - before, before - after
                    self.assertEqual(edits.setdefault(cond, change), change)
            self.assertEqual(len(edits), 9)
            for row in rows:
                stimulus = row["stimulus"]
                prompt = messages(instance, stimulus, "direct")
                q = json.loads(prompt[1]["content"])
                self.assertEqual(q, {k: questions[stimulus][k] for k in ("before", "action")})
                self.assertEqual(set(q), {"before", "action"})
                before, gold = frozenset(q["before"]), frozenset(row["after"])
                pair = questions[stimulus]["inspection_pairs"][q["action"]]
                cond = q["action"], relationship(before, pair)
                add, remove = edits[cond]
                self.assertEqual((before | add) - remove, gold)
                self.assertEqual(len(before ^ gold), 1)
                self.assertNotIn(pair, before ^ gold)
                given = json.loads(messages(instance, stimulus, "given_rules")[1]["content"])
                op, target = given["rules"][q["action"]][cond[1]].split()
                self.assertEqual(gold, before | {target} if op == "add" else before - {target})
                by_prompt[json.dumps(prompt)].append(gold)
        self.assertEqual(len(by_prompt), len(questions))
        for answers in by_prompt.values():
            self.assertGreaterEqual(len(answers), 4)
            self.assertEqual(len(set(answers)), len(answers))
        self.assertTrue(all(frozenset(q["before"]) not in seen for q in questions.values()))
