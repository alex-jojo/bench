"""Regression checks for counterexample selection and time-local policy replay."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from .bucket_skills import build_tasks
from .effect_buckets import group
from .l2_refinement import assess_record, override_closure, prediction_schema, refine, render, unique_keys, validate_policy, verify
from .l2_refinement import request, restore_exact_events, scoped_policy_schema, support_regressions


def reward(value):
    return {"reward": {"kind": "feedback", "value": value}}


def pack_rule(rule_id, value, *, item="x", overrides=()):
    return {"id": rule_id, "event": {"tool": "pack", "item": item}, "when": "gift_wrap is true",
            "result": {"fixed": reward(value)}, "overrides": list(overrides), "bucket_ids": ["B1"]}


def answer(applies):
    return {"applies": applies, "reason": "Check the order's gift_wrap flag."}


class RefinementTests(unittest.TestCase):
    def test_truncated_replay_retries_without_guidance_and_revalidates(self):
        attempts = []
        def truncated():
            raise ValueError("incomplete generation")

        replies = iter([SimpleNamespace(finish="length", skill=truncated),
                        SimpleNamespace(finish="stop", skill=lambda: '{"x":false}'),
                        SimpleNamespace(finish="stop", skill=lambda: '{"x":true}')])

        class Judge:
            settings = SimpleNamespace(extraction_tokens=16384)

            def generate(self, prompt, budget, metadata, **options):
                attempts.append((options["response_format"], prompt[-1]["content"]))
                return next(replies)

        schema = {"type": "object", "properties": {"x": {"const": True}}, "required": ["x"]}
        with tempfile.TemporaryDirectory() as tmp:
            result = request(lambda path: Judge(), Path(tmp), [{"role": "user", "content": "Replay."}],
                             schema, lambda value: value, {"phase": "verification"})
        self.assertEqual(result, {"x": True})
        self.assertEqual([mode for mode, _ in attempts], [{"type": "json_object"}, None, None])
        self.assertIn("output limit", attempts[1][1])
        self.assertIn("schema mismatch", attempts[2][1])

    def test_replay_checks_schema_and_retries_with_error(self):
        schema = {"type": "object", "properties": {"prediction": {"anyOf": [
            {"type": "null"}, {"type": "array", "items": {"type": "integer", "minimum": 1}}]}},
            "required": ["prediction"], "additionalProperties": False}
        prompts = []
        responses = iter(['{"prediction":[0]}', '{"prediction":null,"extra":1}', '{"prediction":[1]}'])
        class Judge:
            settings = SimpleNamespace(extraction_tokens=16384)
            def __init__(self, path):
                pass
            def generate(self, prompt, budget, metadata, **options):
                self_outer.assertEqual(options["response_format"], {"type": "json_object"})
                self_outer.assertEqual(budget, 16384)
                prompts.append(prompt[-1]["content"])
                return SimpleNamespace(skill=lambda: next(responses))
        self_outer = self
        with tempfile.TemporaryDirectory() as tmp:
            value = request(Judge, Path(tmp), [{"role":"user", "content":"Check the record."}],
                            schema, lambda x: x, {"phase":"verification"})
        self.assertEqual(value, {"prediction":[1]})
        self.assertIn('"minimum":1', prompts[0])
        self.assertIn("schema mismatch", prompts[1])
        self.assertIn("extra", prompts[2])

    def test_label_candidate_grammar_and_citation_normalization(self):
        cards = [{"bucket_id": key, "event": {"submitted": key}, "effect":
                  {"correct": {"kind": "feedback", "value": yes}}} for key, yes in [("P0", True), ("P2", False)]]
        variants = scoped_policy_schema(cards)["properties"]["rules"]["items"]["anyOf"]
        self.assertEqual(len(variants), 1)
        self.assertEqual(variants[0]["properties"]["event"]["properties"]["submitted"]["enum"], ["*"])
        rule = {"id": "r", "when": "example", "event": {"submitted": "*"}, "result": {"choose": "P0"},
                "supporting_buckets": ["P0", "P0"], "contrast_buckets": ["P2", "P2"], "overrides": []}
        policy = validate_policy({"rules": [rule], "unresolved": []}, cards)
        self.assertEqual(policy["rules"][0]["supporting_buckets"], ["P0"])
        self.assertEqual(policy["rules"][0]["contrast_buckets"], ["P2"])
        for event, result in [({"submitted": "P0"}, {"derive": "Predict correctness."}),
                              ({"submitted": "*"}, {"derive": "Predict correctness."}),
                              ({"submitted": "P0"}, {"choose": "P0"})]:
            with self.assertRaisesRegex(ValueError, "Label decisions require"):
                validate_policy({"rules": [{**rule, "event": event, "result": result}]}, cards)
        self.assertEqual(scoped_policy_schema(cards[1:])["properties"]["rules"]["maxItems"], 0)

    def test_regression_tracks_records_and_restores_only_independent_scopes(self):
        rules = [pack_rule("first", 1), {**pack_rule("second", 1, item="a"), "bucket_ids": ["B2"]}]
        cards = [{"bucket_id": rule["bucket_ids"][0], "event": rule["event"], "effect": reward(1)}
                 for rule in rules]

        def candidate(n, names, judgments):
            policy = {"rules": [{**rule, "id": name, "when": f"predicate {n}"} for rule,name in zip(rules,names)],
                      "unresolved": []}
            rows = []
            for rule, applies in zip(policy["rules"], judgments):
                bucket = rule["bucket_ids"][0]
                record = {"record_id": bucket, "source": {"event": rule["event"]}, "bucket_id": bucket,
                          "effect": reward(1)}
                rows.append(assess_record(record, [rule], {rule["id"]: answer(applies)}, override_closure([rule])))
            return {"round": n, "policy": policy, "report": {"records": rows}}

        old = candidate(0, ["old", "second"], ["yes", "no"])
        renamed = candidate(1, ["renamed", "second"], ["yes", "yes"])
        self.assertEqual(support_regressions(old, renamed), [])
        new = candidate(1, ["renamed", "second"], ["no", "yes"])
        new["regressions"] = support_regressions(old, new)
        self.assertEqual(new["regressions"][0]["lost_records"], {"B1": "unknown"})
        repaired = restore_exact_events(old, new, cards)
        self.assertEqual(repaired["report"]["counts"], {"support": 2, "conflict": 0, "unknown": 0})
        self.assertEqual(repaired["restored_events"], [rules[0]["event"]])
        new["policy"]["rules"][0]["event"] = {"tool": "pack", "item": "*"}
        self.assertIsNone(restore_exact_events(old, new, cards))

    def test_wildcard_binds_actual_button_and_preserves_action_identity(self):
        event = {"name": "click", "button": "*"}
        rule = {**pack_rule("toggle", 1), "event": event, "when": "button has glyph g1"}
        records = [{"record_id": str(i), "condition": {"glyphs": {"A": "g1", "H": "g1", "C": "g3"}},
                    "effect": reward(1), "source": {"case": "test", "event": {"name": name, "button": button}}}
                   for i, (name, button) in enumerate([("click","A"), ("click","H"), ("click","C"), ("read","H")])]
        class Judge:
            settings = SimpleNamespace(extraction_tokens=4096)

            def __init__(self, path):
                pass

            def generate(self, prompt, *args, **kwargs):
                data = json.loads(prompt[-1]["content"].rsplit("\n\n", 1)[1])
                glyph = data["condition"]["glyphs"][data["event"]["button"]]
                return SimpleNamespace(skill=lambda: json.dumps({"r1": answer("yes" if glyph == "g1" else "no")}))

        with tempfile.TemporaryDirectory() as tmp:
            report = verify("", {"rules": [rule]}, records, Judge, Path(tmp), "test", 1)
        self.assertEqual([r["verdict"] for r in report["records"]], ["support", "support", "unknown", "unknown"])
        self.assertEqual(report["records"][-1]["assessments"], [])

    def test_label_competition_precedes_comparison_with_recorded_feedback(self):
        feedback = lambda flag: {"correct": {"kind": "feedback", "value": flag}}
        cards = [{"bucket_id": label, "event": {"submitted": label}, "effect": feedback(True)}
                 for label in ("P0", "P1")]
        cards.append({"bucket_id": "rejected", "event": {"submitted": "P2"}, "effect": feedback(False)})
        rules = [{"id": label, "when": "condition", "event": {"submitted": "*"}, "result": {"choose": label},
                  "supporting_buckets": [label], "contrast_buckets": ["rejected"], "overrides": []}
                 for label in ("P0", "P1")]
        policy = validate_policy({"rules": rules, "unresolved": []}, cards)
        record = {"record_id": "test", "source": {"event": {"submitted": "P2"}}, "effect": feedback(False)}
        def judge():
            return assess_record(record, rules, {r["id"]: answer("yes") for r in rules}, override_closure(rules))
        self.assertEqual(judge()["verdict"], "conflict")
        rules[0]["overrides"] = ["P1"]
        self.assertEqual(judge()["prediction"], feedback(False))
        self.assertEqual(judge()["verdict"], "support")
        record["effect"] = feedback(True)
        self.assertEqual(judge()["verdict"], "conflict")
        rules[0]["contrast_buckets"] = []
        rules[0]["supporting_buckets"] = ["rejected"]
        with self.assertRaisesRegex(ValueError, "correct submissions"):
            validate_policy(policy, cards)

    def test_three_reflections_keep_best_round_and_do_not_leak_future(self):
        sources = [{
            "instance": "GB01", "case": "R01", "action_id": f"step/{n}",
            "condition": {"order": {"gift_wrap": True}, "marker": f"boundary-{n}"},
            "event": {"tool": "pack", "item": "x"}, "outcome": {"reward": 1},
            "missing_outcome_fields": [], "refs": {},
        } for n in (1, 2)]
        data = group(sources)
        rows = [{"bucket": b, "skill": "Both recorded pack actions earned reward 1.", "condition_ids": []}
                for b in build_tasks(data, "GB01")]
        calls = []

        class Model:
            settings = SimpleNamespace(context_window=32768, extraction_tokens=4096)

            def __init__(self, path):
                self.path = path

            def counter(self, prompt):
                return len(json.dumps(prompt)) // 4

            def generate(self, prompt, budget, metadata, **kwargs):
                payload = json.loads(prompt[1]["content"].rsplit("\n\n", 1)[1])
                calls.append(metadata)
                if metadata["phase"] == "verification":
                    self_outer.assertEqual(set(payload), {"condition", "event", "rules", "effect_formats"})
                    index = int(metadata["record_id"].rsplit("/", 1)[1]) - 1
                    self_outer.assertEqual(payload["condition"]["marker"], f"boundary-{index + 1}")
                    other = 2 if index == 0 else 1
                    self_outer.assertNotIn(f"boundary-{other}", json.dumps(payload))
                    round_id = int(payload["rules"]["r1"]["when"])
                    predicted = ((0, 0), (1, 0), (1, None), (0, 0))[round_id][index]
                    value = {"r1": {**answer("yes"), "prediction": None if predicted is None else reward(predicted)}}
                else:
                    if metadata["phase"] == "reflection":
                        self_outer.assertTrue(payload["failures"])
                        self_outer.assertEqual(len(payload["verification_by_event"]), 1)
                        self_outer.assertNotIn("stale item", payload["candidate"]["unresolved"])
                        self_outer.assertIn("assessments", payload["failures"][0])
                        self_outer.assertTrue(payload["trajectories"])
                    cards = payload["l1_cards"] if metadata["phase"] == "reflection" else payload["buckets"]
                    self_outer.assertEqual({c["bucket_id"]: c["skill"] for c in cards},
                                           {r["bucket"]["id"]: r["skill"] for r in rows})
                    rule = {**pack_rule("rule", 1), "when": str(metadata["round"]),
                            "result": {"derive": "Return the reward specified by the current boundary."},
                            "bucket_ids": [rows[0]["bucket"]["id"]]}
                    value = {"rules": [rule], "unresolved": ["stale item"]}
                return SimpleNamespace(skill=lambda: json.dumps(value))

        self_outer = self
        inputs = SimpleNamespace(pyramid_context="Public context",
                                 induction_messages=lambda *args: [{"content": "Original public trajectory."}])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            refine(inputs, "GB01", rows, data, path, Model, 2)
            selected = json.loads((path / "selection.json").read_bytes())
            self.assertEqual(selected["selected_round"], 2)
            published = (path / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("no definite prediction in 1", published)
            self.assertNotIn("stale item", published)
            self.assertNotIn("disagreed with the recorded effect", published)
            self.assertEqual(len(selected["candidates"]), 4)
            self.assertEqual(sum(c["phase"] == "reflection" for c in calls), 3)
            self.assertEqual(sum(c["phase"] == "verification" for c in calls), 8)
            call_count = len(calls)
            refine(inputs, "GB01", rows, data, path, Model, 2)
            self.assertEqual(len(calls), call_count)

    def test_all_matches_count_once_and_conflicting_results_require_priority(self):
        record = {"record_id": "R05/step/4", "effect": reward(0)}
        broad = pack_rule("broad", 0)
        narrow = pack_rule("narrow", 1)
        rules = [broad, narrow]
        checks = {r["id"]: answer("yes") for r in rules}

        def judge():
            return assess_record(record, rules, checks, override_closure(rules))

        self.assertEqual(judge()["reason"], "competing_predictions")
        self.assertEqual([a["result"] for a in judge()["assessments"]], ["support", "counterexample"])
        rules.reverse()
        self.assertEqual(judge()["verdict"], "conflict")
        narrow["overrides"] = ["broad"]
        self.assertEqual(judge()["reason"], "contradicted_by_record")
        narrow["result"] = {"fixed": reward(0)}
        self.assertEqual(judge()["verdict"], "support")
        narrow["overrides"] = []
        self.assertEqual(judge()["verdict"], "support")
        narrow["result"] = {"fixed": reward(1)}
        checks["narrow"] = answer("unknown")
        self.assertEqual(judge()["verdict"], "unknown")
        broad["overrides"] = ["narrow"]
        self.assertEqual(judge()["verdict"], "support")
        self.assertIn("Takes precedence over narrow", render({"rules": rules, "unresolved": []}))
        checks["broad"]["prediction"] = reward(1)
        with self.assertRaisesRegex(ValueError, "cannot supply"):
            judge()
        del checks["broad"]
        with self.assertRaisesRegex(ValueError, "every in-scope rule"):
            judge()
        with self.assertRaisesRegex(ValueError, "Duplicate response key"):
            json.loads('{"r1": {}, "r1": {}}', object_pairs_hook=unique_keys)

    def test_event_filter_and_replay_across_result_buckets(self):
        event = {"tool": "pack", "item": "x"}
        rules = [pack_rule("no-wrap", 0), pack_rule("wrapped", 1), pack_rule("other", 0, item="a")]
        rules[0]["when"] = "gift_wrap is false"
        records = [{"record_id": str(n), "bucket_id": f"B{n}", "source": {"event": event, "case": "R05"},
                    "condition": {"gift_wrap": flag}, "effect": reward(outcome)}
                   for n, (flag, outcome) in enumerate([(False, 0), (True, 1), (True, 0)])]
        records.append({**records[0], "record_id": "3", "source": {"case": "R05", "event": {"tool": "seal"}}})
        test = self

        class Judge:
            settings = SimpleNamespace(extraction_tokens=4096)

            def __init__(self, path):
                pass

            def generate(self, prompt, budget, metadata, **kwargs):
                payload = json.loads(prompt[1]["content"].rsplit("\n\n", 1)[1])
                test.assertEqual(payload["rules"], {"r1": {"when": "gift_wrap is false"},
                                                   "r2": {"when": "gift_wrap is true"}})
                test.assertNotIn("reward", json.dumps(payload))
                wrap = payload["condition"]["gift_wrap"]
                checks = {"r1": answer("no" if wrap else "yes"), "r2": answer("yes" if wrap else "no")}
                return SimpleNamespace(skill=lambda: json.dumps(checks))

        with tempfile.TemporaryDirectory() as directory:
            report = verify("Context", {"rules": rules}, records, Judge, Path(directory), "GB01", 2)
        self.assertEqual(report["counts"], {"support": 2, "conflict": 1, "unknown": 1})
        self.assertEqual(report["records"][2]["assessments"][1]["result"], "counterexample")
        self.assertEqual(report["records"][3]["assessments"], [])

    def test_rule_priorities_must_be_explicit_acyclic_and_scoped(self):
        rules = [pack_rule("top", 1, overrides=["mid"]), pack_rule("mid", 0, overrides=["low"]),
                 pack_rule("low", 0)]
        self.assertEqual(override_closure(rules)["top"], {"mid", "low"})
        rules[-1]["overrides"] = ["top"]
        with self.assertRaisesRegex(ValueError, "top -> mid -> low -> top"):
            override_closure(rules)
        rules[-1]["overrides"] = []
        rules[-1]["event"] = {"item": "a", "tool": "pack"}
        with self.assertRaisesRegex(ValueError, r'mid cannot override low .*compatible events: \["top"\]'):
            override_closure(rules)
        cards = [{"bucket_id": "B1", "event": rules[0]["event"], "effect": reward(0)}]
        with self.assertRaisesRegex(ValueError, "exact event"):
            validate_policy({"rules": [rules[-1]], "unresolved": []}, cards)

    def test_candidate_retry_explains_conflicting_citations_with_the_rejected_policy(self):
        card = {"bucket_id": "B1", "event": {"tool": "pack", "item": "x"}, "effect": reward(1)}
        good = {"rules": [pack_rule("pack", 1)], "unresolved": []}
        bad = {"rules": [{**good['rules'][0], "contrast_buckets": ["B1", "missing"]}], "unresolved": []}
        prompts = []

        class Author:
            settings = SimpleNamespace(extraction_tokens=2048, context_window=32768)

            def counter(self, messages):
                return len(messages[-1]['content'])

            def generate(self, messages, *args, **kwargs):
                prompts.append(messages[-1]['content'])
                return SimpleNamespace(skill=lambda: json.dumps(bad if len(prompts) == 1 else good))

        with tempfile.TemporaryDirectory() as folder:
            original = [{"role": "user", "content": "Training evidence."}]
            result = request(lambda _: Author(), Path(folder), original, scoped_policy_schema([card]),
                             lambda v: validate_policy(v, [card]), {"phase": "propose"}, candidate_cards=[card])
        self.assertEqual(result, good)
        self.assertEqual(prompts[0], original[0]['content'])
        self.assertIn('contrast_buckets cites unknown IDs ["missing"]', prompts[1])
        self.assertIn('both supporting_buckets and contrast_buckets cite ["B1"]', prompts[1])
        self.assertIn('Rule IDs in the rejected candidate: ["pack"]', prompts[1])
        self.assertIn('Bucket IDs in the supplied evidence: ["B1"]', prompts[1])
        self.assertEqual(json.loads(prompts[1].split('Rejected candidate (data):\n')[1]), bad)

    def test_prediction_format_does_not_reveal_values_or_change_count(self):
        a = {"colors": {"kind": "position_diff", "changes": []}}
        b = {"colors": {"kind": "position_diff",
                         "changes": [{"position_1based": 4, "from": "1", "to": "0"}]}}
        self.assertEqual(prediction_schema(a), prediction_schema(b))
        self.assertEqual(prediction_schema({"correct": {"kind": "feedback", "value": True}}),
                         prediction_schema({"correct": {"kind": "feedback", "value": False}}))


if __name__ == "__main__":
    unittest.main()
