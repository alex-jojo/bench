"""Offline regressions for provenance, event boundaries, and the triples CLI."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from skill_experiments import bool_skills, family_skills
from skill_experiments.model import Generation, Settings
from .skill_state_triples import (
    evidence_catalog, index_schema, resolve_index, selection_schema, visible_records,
    expand_condition, expand_outcome, extract, pointer_value, review_sources, schema,
    sources, state_evidence, timeline, validate, validate_index,
)


def action_row(action_id, state=None):
    return {"action_id": action_id, "state_before": state or []}


def selected(path="", quote=None):
    return {"path": path, "quote": quote}


class TripleTests(unittest.TestCase):
    def test_action_rows_expand_without_losing_or_leaking_information(self):
        opening = {"colors": "111100001", "remaining_clicks": 5, "terminal": False,
                   "goal_colors": "101010011", "items": [], "count": 0, "note": None}
        events = {
            "initial_observation": opening,
            "instructions": "Deliver one unit. Audit score is private.",
            "step/1": {"action": {"name": "probe"}, "before": {"colors": "111100001"},
                       "observation": {"reading": 7, "reward": 0}},
            "step/2": {"action": {"name": "adjust", "amount": 2}, "observation": {"reading": 9}},
            "end_action": {"name": "check"}, "terminal_reward": 0,
        }
        trace = timeline(events)
        self.assertEqual(trace, timeline(events, instance="never-seen"))
        index = validate_index({
            "visibility": [
                {"source": "instructions", "visible_parts": [selected("", "Deliver one unit.")]},
                {"source": "step/1#observation", "visible_parts": [selected("/reading")]},
                {"source": "step/2#observation", "visible_parts": [selected()]},
            ],
            "text_facts": [{"source": "instructions", "path": "", "quote": "Deliver one unit."}],
        }, sources(trace), review_sources(trace))
        visible = state_evidence(trace, index)
        reading = next(k for k, v in visible.items() if v["source"] == "step/1#observation")
        probe = action_row("step/1")
        adjust = action_row("step/2",
                            [{"text": "The last reading was 7.", "status": "last_known", "refs": [reading]}])
        end = action_row("end_action")
        probe["state_before"] = [{"text": "Goal colors are 101010011.", "status": "current", "refs": ["initial_observation"]}]
        end["state_before"] = [{"text": "The agent adjusted the amount by 2.", "status": "last_known", "refs": ["step/2"]}]
        first, second, last = validate({"triples": [probe, adjust, end]}, trace, visible)
        self.assertEqual(first["condition"]["state_before"], probe["state_before"])
        self.assertEqual(second["condition"]["state_before"], adjust["state_before"])
        self.assertEqual(second["condition"]["available_history"], {"before": "step/2"})
        with self.assertRaisesRegex(ValueError, "may cite only"):
            validate({"triples": [{**probe, "state_before": adjust["state_before"]}, adjust, end]}, trace, visible)
        start = expand_condition(trace, index, first["condition"])
        self.assertEqual(start["episode_context"]["opening_records"]["initial_observation"], opening)
        self.assertEqual(start["pre_action_observation"], {"step/1#before": {"colors": "111100001"}})
        self.assertEqual(start["available_history"], [])
        self.assertNotIn("Audit", json.dumps(start))
        self.assertNotIn("reading", json.dumps(start))
        receipts = expand_outcome(trace, first)
        self.assertEqual([s["id"] for s in receipts["steps"]], ["step/1"])
        self.assertEqual(receipts["steps"][0]["after"]["step/1#observation"]["reward"], 0)
        self.assertNotIn("terminal_result", receipts)
        final = expand_condition(trace, index, last["condition"])
        self.assertEqual(final["pre_action_observation"], {})
        self.assertEqual([s["id"] for s in final["available_history"]], ["step/1", "step/2"])
        self.assertNotIn("reward", json.dumps(final))
        self.assertEqual(expand_outcome(trace, last)["terminal_result"], 0)
        for invalid in ([probe, end], [probe, adjust, end, end], [probe, probe, end], [adjust, probe, end],
                        [{**probe, "action_id": ["step/1", "step/2"]}, adjust, end],
                        [{**probe, "event": {"refs": ["step/1", "step/2"]}}, adjust, end],
                        [probe, {**adjust, "outcome": {"refs": ["terminal_result"]}}, end]):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                validate({"triples": invalid}, trace, visible)

        # Archived group boundaries are still resolvable from their original timeline.
        legacy = {"event": {"refs": ["step/1", "step/2"]}, "outcome": {"refs": list(index["visibility"])[1:]}}
        self.assertEqual([s["id"] for s in expand_outcome(trace, legacy)["steps"]], ["step/1", "step/2"])

    def test_empty_or_instance_grounded_state(self):
        trace = timeline({"input": {"note": "A workaround is available."}, "submitted": "P0"},
                         public_rules="c means no workaround is available.")
        visible = {"visible/1": {"source": "@public_task_rules", "value": trace["context"]["@public_task_rules"]}}
        row = action_row("submitted")
        triple, = validate({"triples": [row]}, trace, visible)
        self.assertEqual(triple["condition"]["state_before"], [])
        fact = {"text": "A workaround is available.", "status": "current", "refs": ["visible/1"]}
        row["state_before"] = [fact]
        with self.assertRaisesRegex(ValueError, "instance or episode evidence"):
            validate({"triples": [row]}, trace, visible)
        fact["refs"] = ["input"]
        triple, = validate({"triples": [row]}, trace, visible)
        self.assertEqual(triple["condition"]["state_before"], [fact])

    def test_text_grounding_visibility_and_pointer_escaping(self):
        values = {"input": {"a/b": [{"x~y": "No workaround is available."}]}, "receipt": {"x": 0}}
        fact = {"source": "input", "path": "/a~1b/0/x~0y", "quote": "No workaround is available."}
        visibility = [{"source": "receipt", "visible_parts": []}]
        checked = validate_index({"visibility": visibility, "text_facts": [fact]}, values, ["receipt"])
        self.assertEqual(checked["text_facts"], [fact])
        for bad in ({"path": "/a~1b/-1"}, {"path": "/a~2b"}, {"quote": "A workaround is available."}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                validate_index({"visibility": visibility, "text_facts": [{**fact, **bad}]}, values, ["receipt"])
        with self.assertRaises(ValueError):
            validate_index({"visibility": [], "text_facts": []}, values, ["receipt"])
        self.assertEqual(pointer_value({"": False}, "/"), False)

    def test_repeated_actions_and_terminal_checks(self):
        events = {
            "step/1": {"action": {"tool": "pack", "arguments": {"item": "b"}}, "feedback": "packed"},
            "step/2": {"action": {"tool": "pack", "arguments": {"item": "b"}}, "feedback": "already packed"},
            "step/3": {"action": {"tool": "seal", "arguments": {}}, "feedback": "sealed"},
            "terminal_reward": 1,
        }
        for name, action_count in [("automatic_goal_check", 3), ("submit", 4)]:
            with self.subTest(name=name):
                trace = timeline({**events, "end_action": {"name": name}})
                steps = trace["steps"]
                self.assertEqual(len(steps), action_count)
                rows = []
                for i, step in enumerate(steps):
                    prior = [{"text": "A pack action ran.", "status": "last_known", "refs": ["step/1"]}] if i else []
                    rows.append(action_row(step["id"], prior))
                triples = validate({"triples": rows}, trace)
                self.assertEqual([t["event"]["refs"] for t in triples], [[s["id"]] for s in steps])
                self.assertEqual([json.loads(t["event"]["text"]) for t in triples], [s["action"] for s in steps])
                self.assertEqual([t["outcome"]["facts"][0]["value"] for t in triples[:2]], ["packed", "already packed"])
                self.assertEqual(triples[-1]["outcome"]["facts"][-1]["value"],
                                 {"terminal_reward": 1, "end_action": {"name": name}} if action_count == 3 else 1)
                row_schema = schema(trace)["properties"]["triples"]
                self.assertEqual((row_schema["minItems"], row_schema["maxItems"]), (action_count, action_count))

    def test_catalog_selections_resolve_exact_source_paths_and_text(self):
        values = {"rules": "Task Definition\r\nKeep this. Audit only.",
                  "receipt": {"a/b": [{"x~y": False}], "items": [], "score": 0}, "answer": None}
        reviewed = ["rules", "receipt"]
        catalog, parts = evidence_catalog(values, reviewed)
        by_value = {row[2]: row[0] for row in catalog["rules"]}
        public = by_value["Keep this."]
        flag = next(key for key, part in parts.items() if part["path"] == "/a~1b/0/x~0y")
        selection = {"visible_by_source": {"rules": [public], "receipt": [flag]}, "fact_ids": [public]}
        index = resolve_index(selection, values, reviewed, parts)
        self.assertEqual(index["visibility"]["rules"], [selected("", "Keep this.")])
        self.assertEqual(index["text_facts"], [{"source": "rules", "path": "", "quote": "Keep this."}])
        visible = visible_records(values, index)
        self.assertEqual(visible["receipt"], [{"path": "/a~1b/0/x~0y", "value": False}])
        self.assertNotIn("Audit only", json.dumps(visible))
        self.assertEqual(index_schema(values, reviewed), selection_schema(catalog, parts, reviewed))
        for bad in ({"visible_by_source": {"rules": [flag], "receipt": []}},
                    {"fact_ids": [flag]}, {"fact_ids": ["/Task Definition"]}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                resolve_index({**selection, **bad}, values, reviewed, parts)

    def test_unknown_action_shape_and_empty_observations(self):
        trace = timeline({"step/1": {"pulse": 2, "before": {}, "after": None}})
        step, = trace["steps"]
        self.assertEqual(step, {"id": "step/1", "action": {"pulse": 2}, "before": {"step/1#before": {}},
                                "after": {"step/1#after": None}})
        self.assertNotIn("terminal_result", trace)

    def test_outcome_fields_are_bound_to_their_own_action(self):
        trace = timeline({
            "step/1": {"action": "start"},
            "step/2": {"action": "treat_core", "observation": {"work_units": 23}, "reward": 0},
            "step/3": {"action": "inspect", "observation": {"episode_completed_operations": ["treat_core"]}},
        })
        state = [{"text": "The start action ran.", "refs": ["step/1"], "status": "last_known"}]
        rows = [action_row("step/1"), action_row("step/2", state), action_row("step/3", state)]
        outcomes = [triple["outcome"] for triple in validate({"triples": rows}, trace)]
        self.assertEqual(outcomes[0], {"text": "Unknown", "facts": [], "refs": []})
        self.assertEqual(outcomes[1]["refs"], ["step/2#observation", "step/2#reward"])
        self.assertEqual(outcomes[1]["facts"], [
            {"step": "step/2", "source": "step/2#observation", "path": "", "value": {"work_units": 23}},
            {"step": "step/2", "source": "step/2#reward", "path": "", "value": 0},
        ])
        self.assertNotIn("episode_completed_operations", outcomes[1]["text"])
        self.assertIn("episode_completed_operations", outcomes[2]["text"])

    def test_negative_feedback_cannot_acquire_an_answer_or_a_rule_explanation(self):
        trace = timeline({"submitted": "P2", "outcome": {"correct": False}})
        row = action_row("submitted")
        triple, = validate({"triples": [row]}, trace)
        self.assertEqual(triple["outcome"]["text"], 'submitted: terminal_result = {"correct":false}')
        with self.assertRaises(ValueError):
            validate({"triples": [{**row, "outcome": {"text": "Correct label is P0."}}]}, trace)

    def test_missing_results_and_nested_literal_values(self):
        row = action_row("submitted")
        triple, = validate({"triples": [row]}, timeline({"submitted": "go"}))
        self.assertEqual(triple["outcome"], {"text": "Unknown", "refs": [], "facts": []})
        trace = timeline({"submitted": "go", "outcome": {"a/b": [{"~": [False, None, 0, {}, []]}]}})
        triple, = validate({"triples": [row]}, trace)
        self.assertEqual(triple["outcome"]["facts"], [
            {"step": "submitted", "source": "terminal_result", "path": "",
             "value": {"a/b": [{"~": [False, None, 0, {}, []]}]}},
        ])

    def test_terminal_values_and_first_step_without_before(self):
        for terminal in [False, None, {}, 0]:
            trace = timeline({"input": {"x": False}, "submitted": "x", "outcome": terminal})
            self.assertEqual(trace["terminal_result"], terminal)
            triple, = validate({"triples": [action_row("submitted", state=[{"text":"x is false.", "refs":["input"], "status":"current"}])]}, trace)
            self.assertEqual(triple["condition"]["pre_action_observation"], ["input"])
        values = {"terminal_reward": 0, "end_reason": "budget"}
        trace = timeline({"submitted": "x", **values})
        self.assertEqual(trace["terminal_result"], values)
        fields = schema(trace)["properties"]["triples"]["items"]["properties"]
        self.assertEqual(set(fields), {"action_id", "state_before"})

    def model(self, log, invalid_case=None, invalid_phase="extract_triples"):
        model = Mock(settings=Settings(), counter=lambda _: 100)

        def generate(messages, budget, metadata, **kwargs):
            data = json.loads(messages[-1]["content"])
            case = data["case"]
            phase = metadata["phase"].split("/")[0]
            log.append((case, phase))
            if phase == "index_evidence":
                rows = {ref: [] for ref in data["review_sources"]}
                if case == invalid_case and invalid_phase == phase:
                    rows = {}
                reply = {"visible_by_source": rows, "fact_ids": []}
            else:
                trace = data["timeline"]
                rows = []
                for i, step in enumerate(trace["steps"]):
                    state = [{"text": "An initial record is available.", "status": "current", "refs": [ref]}
                             for ref in trace["initial"]]
                    if i and not state:
                        state = [{"text": "The previous action ran.", "status": "last_known",
                                  "refs": [trace["steps"][i - 1]["id"]]}]
                    rows.append(action_row(step["id"], state))
                if case == invalid_case and invalid_phase == phase:
                    rows.pop()
                reply = {"triples": rows}
            return Generation({}, json.dumps(reply), "", True, "stop")
        model.generate.side_effect = generate
        return model

    def test_failed_trajectory_does_not_block_later_cases(self):
        ids = [f"R{n:02d}" for n in range(1, 21)]
        inputs = Mock(instance="GB01", family="multi_select", protocol="interactive", pyramid_context="Seal the box.")
        inputs.training.return_value = ids
        inputs.training_id.side_effect = lambda row: row
        raw = {"steps": [{"action": "seal", "observation": {"reward": 0}}], "outcome": {"task_success": True}}
        inputs.induction_messages.return_value = [{"content": json.dumps(raw)}]
        for phase in ("index_evidence", "extract_triples"):
            with self.subTest(phase=phase), TemporaryDirectory() as tmp:
                log = []
                model = self.model(log, "R02", phase)
                folder = Path(tmp)
                self.assertEqual(extract(inputs, model, folder), {k: 1 for k in ids if k != "R02"})
                self.assertEqual(log.count(("R02", phase)), 3)
                self.assertEqual(log[-1], ("R20", "extract_triples"))
                summary = json.loads((folder / "summary.json").read_bytes())
                self.assertEqual((summary["status"], summary["total_triples"]), ("partial", 19))
                failed = json.loads((folder / "evidence/R02.json").read_bytes())
                self.assertEqual(summary["failures"], {"R02": failed["error"]})
                self.assertNotIn("triples", failed)
                self.assertEqual("evidence_index" in failed, phase == "extract_triples")

    def test_cli_writes_one_triple_per_action_in_a_single_public_trajectory(self):
        log = []
        model = self.model(log)
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "result"
            argv = ["family_skills", "dependency", "W01", "extract", "--method", "skill_state_triples",
                    "--case", "R01", "--out", str(out), "--config", "fixture.json"]
            with (patch.object(sys, "argv", argv),
                  patch.object(bool_skills, "extraction_runtime", return_value=({"endpoints": {}}, None, None, None)),
                  patch("skill_experiments.model.RecordedModel", return_value=model)):
                family_skills.main()
            evidence, = (out / "evidence").iterdir()
            self.assertEqual(log, [("R01", "index_evidence"), ("R01", "extract_triples")])
            record = json.loads(evidence.read_bytes())
            self.assertIn("@public_task_rules", record["timeline"]["context"])
            self.assertTrue(record["terminal_result"]["task_success"])
            trace = record["timeline"]
            triples = record["triples"]
            self.assertEqual(len(triples), 4)
            for step, triple in zip(trace["steps"], triples):
                self.assertEqual(triple["event"]["refs"], [step["id"]])
                self.assertEqual(json.loads(triple["event"]["text"]), step["action"])
                self.assertEqual([s["id"] for s in expand_outcome(trace, triple)["steps"]], [step["id"]])
            condition = expand_condition(trace, record["evidence_index"], triples[0]["condition"])
            self.assertEqual(condition["available_history"], [])
            self.assertEqual(json.loads((out / "method.json").read_bytes())["schema"], "cited_triples_v8")
