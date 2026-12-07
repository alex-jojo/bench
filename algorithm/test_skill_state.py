"""Offline regressions for the shared state updater and native extraction command."""
import json
from copy import deepcopy
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from evaluation.baseline_suites import METHODS
from skill_experiments import bool_skills, family_skills
from skill_experiments.family_inputs import FamilyInputs
from skill_experiments.model import Generation, IncompleteSkill, Settings
from .skill_state import (CHECK, P01_BOARD_CHECK, PROPOSE, RECONSTRUCT, SkillState, annotation_ids, p01_board_changes, public_events, trajectory_actions,
                          trajectory_schema, validate_trajectory, validate_verdict, verification_issues)


def unknown_state(data):
    steps = {event: {"post_observation": {"scope": "unspecified", "coverage": "unknown", "facts": [],
                                          "source_observation_ids": [event]}, "state_changes": None}
             for event in data["action_ids"]}
    return {"initial_state": [], "steps": steps}


class Model:
    settings = Settings()

    def __init__(self, propose, judge):
        self.propose, self.judge = propose, judge
        self.histories = []
        self.checks = []
        self.proposal_systems = []
        self.replay_systems = []
        self.reconstructions = []
        self.reconstruct = unknown_state
        self.replayed_episodes = []

    def counter(self, messages):
        return 100

    def generate(self, messages, budget, metadata, *, response_format):
        assert response_format["type"] == "json_schema"
        data = json.loads(messages[-1]["content"])
        if "action_ids" in data:
            assert messages[0]["content"] == RECONSTRUCT
            self.reconstructions.append(data)
            reply = self.reconstruct(data)
        elif "history" in data:
            self.proposal_systems.append(messages[0]["content"])
            self.histories.append(data)
            rules = self.propose(data)
            other = next((r["instruction"] for r in rules[1:] if r["decision"] == rules[0]["decision"]),
                         "If the alternate condition holds, " + rules[0]["instruction"])
            reply = {"rules": rules, "alternative": other}
        else:
            self.replay_systems.append(messages[0]["content"])
            assert len(data["episodes"]) == 1
            reply = {}
            for tag, check in data["checks"].items():
                if check["kind"] == "whole draft":
                    check["text"] = "\n".join(check["draft_lines"].values())
                self.checks.append(check)
                self.replayed_episodes.append(data["trajectory_state"])
                status, citation, *scope = self.judge(check, data["episodes"][check["case"]])
                comparison = {"support": "match", "conflict": "contradiction", "unknown": "untested"}[status]
                vote = {"trigger_condition": "Always", "expected_behavior": check["text"],
                        "observed_facts": "The decision was reached.", "trigger_match": "yes",
                        "scope": scope[0] if scope else "concrete", "prediction": check["text"],
                        "observed_outcome": "Recorded feedback.", "evidence": citation,
                        "reason": "Observed in this record.", "status": status}
                if check["kind"] == "whole draft":
                    coverage = {event: {"observed_outcome": "Input", "line_id": "none",
                                        "trigger_match": "uncertain", "prediction": "No separate prediction", "comparison": "context"}
                                for event in check["observation_ids"]}
                    coverage[citation] = {"observed_outcome": "Observed feedback.", "line_id": "L1",
                                          "trigger_match": "yes", "prediction": check["text"],
                                          "comparison": "unexplained" if comparison == "untested" else comparison}
                    schema = response_format["json_schema"]["schema"]["properties"][tag]
                    assert set(schema["required"]) == {"coverage", "line_checks"}
                    vote = {"coverage": coverage, "line_checks": dict.fromkeys(check["draft_lines"], "actionable")}
                else:
                    vote["comparison"] = comparison
                reply[tag] = vote
        return Generation({}, json.dumps(reply), "", True, "stop")


def rule(text, decision="routing", order=1):
    return {"decision": decision, "instruction": text, "order": order}


def new_state(model):
    return SkillState(SimpleNamespace(pyramid_context="Public protocol.", instance="I01",
        induction_messages=lambda _, case=None: [
            {"role": "system", "content": f"Single {case}" if case else "Pooled"},
            {"role": "user", "content": "Full baseline training payload"}]), model)


class SharedStateTests(unittest.TestCase):
    def test_native_actions_and_receipts_are_filled_from_source(self):
        for family, iid in [("boolean", "MX01"), ("state_prediction", "P01"),
                            ("multi_select", "GB01"), ("dependency", "W01")]:
            with self.subTest(instance=iid):
                inputs = FamilyInputs(family, iid)
                case = inputs.training_id(inputs.training(iid)[0])
                events = public_events(inputs.induction_messages(iid, case)[-1]["content"])
                actions = trajectory_actions(events)
                slots = annotation_ids(events, actions)
                schema = trajectory_schema(list(events), slots)["properties"]["steps"]
                self.assertEqual(set(schema["required"]), set(slots))
                for properties in schema["properties"].values():
                    self.assertEqual(set(properties["required"]), {"post_observation", "state_changes"})
                reply = unknown_state({"action_ids": reversed(slots)})
                steps = validate_trajectory(reply, events, actions)["steps"]
                self.assertEqual([s["step_id"] for s in steps], list(actions))
                if iid == "MX01":
                    step, = steps
                    self.assertEqual(slots, [])
                    self.assertIsNone(step["state_changes"])
                    self.assertEqual(step["post_observation"]["coverage"], "unknown")
                    self.assertEqual(step["action"], {"value": events["submitted"], "source_observation_ids": ["submitted"]})
                    self.assertEqual(step["observed_feedback"], [{"field": "feedback", "value": events["feedback"],
                                                                 "source_observation_ids": ["feedback"]}])
                else:
                    step = steps[0]
                    self.assertEqual(step["action"]["value"], events["step/1"]["action"])
                    field = "after" if iid == "P01" else "observation"
                    self.assertIn({"field": field, "value": events["step/1"][field],
                                   "source_observation_ids": ["step/1"]}, step["observed_feedback"])
                    terminal = {"GB01": "outcome", "W01": "terminal", "P01": "terminal_reward"}[iid]
                    self.assertIn({"field": terminal, "value": events[terminal], "source_observation_ids": [terminal]},
                                  steps[-1]["observed_feedback"])
                    if iid == "P01":
                        self.assertEqual(steps[-1]["step_id"], "end_action")

    def test_public_r12_keeps_pre_seal_box_and_separate_outcome(self):
        adapter = FamilyInputs("multi_select", "GB01")
        events = public_events(adapter.induction_messages("GB01", "R12")[-1]["content"])
        def reconstruct(data):
            state = unknown_state(data)
            for ident, step in state["steps"].items():
                box = data["events"][ident]["observation"]["box"]
                step["post_observation"] = {"scope": "box", "coverage": "complete",
                    "facts": [{"entity": "box", "attribute": "contents", "item": None, "value": box,
                               "source_observation_ids": [ident]}], "source_observation_ids": [ident]}
            return state

        model = Model(None, None)
        model.reconstruct = reconstruct
        trajectory = new_state(model).record_episode("R12", events)
        before, seal = trajectory["steps"][-2:]
        self.assertEqual(before["post_observation"]["facts"][0]["value"], ["c", "d", "e", "a", "b"])
        self.assertEqual(seal["action"]["value"]["tool"], "seal")
        self.assertIn({"field": "outcome", "value": {"task_success": True},
                       "source_observation_ids": ["outcome"]}, seal["observed_feedback"])

    def test_observation_gaps_and_change_evidence(self):
        events = {"initial": {"color": 0}, "step/1": {"action": "press", "reward": 1},
                  "step/2": {"action": "inspect", "observation": {"color": 1}},
                  "step/3": {"action": "toggle", "observation": {"color": 0}}}
        actions = trajectory_actions(events)
        reply = unknown_state({"events": events, "action_ids": list(actions)})
        key = {"entity": "H", "attribute": "color", "item": None}
        def fact(value, ident):
            return {**key, "value": value, "source_observation_ids": [ident]}

        reply["initial_state"] = [fact(0, "initial")]
        reply["steps"]["step/2"]["post_observation"].update(scope="H.color", coverage="complete", facts=[fact(1, "step/2")])
        change = {**key, "basis": "comparison", "previous_known": True, "previous_value": 1, "new_value": 0,
                  "source_observation_ids": ["step/2", "step/3"]}
        reply["steps"]["step/3"]["state_changes"] = [change]
        self.assertIsNone(validate_trajectory(deepcopy(reply), events, actions)["steps"][1]["state_changes"])
        for patch_at, replacement in (
            (("steps", "step/2", "post_observation", "facts"), [fact(0, "initial")]),
            (("steps", "step/2", "post_observation", "facts"), [fact(0, "step/3")]),
            (("steps", "step/3", "state_changes"), [dict(change, source_observation_ids=["invented"])]),
            (("steps", "step/1", "action"), {"value": "inspect"}),
            (("steps", "step/1", "observed_feedback"), []),
            (("steps", "outcome"), {}),
        ):
            with self.subTest(path=patch_at, replacement=replacement), self.assertRaises(ValueError):
                invalid = deepcopy(reply)
                target = invalid
                for part in patch_at[:-1]:
                    target = target[part]
                target[patch_at[-1]] = replacement
                validate_trajectory(invalid, events, actions)
        reply["steps"]["step/1"]["state_changes"] = []
        reply["steps"]["step/3"]["state_changes"] = [
            change, dict(change, entity="J", previous_value=0),
            dict(change, entity="K", source_observation_ids=["step/3"])]
        steps = validate_trajectory(reply, events, actions)["steps"]
        self.assertIsNone(steps[0]["state_changes"])
        self.assertEqual(steps[2]["state_changes"], [change])
        self.assertEqual(steps[2]["excluded_changes"], [{"index": 1, "reason": "equal_values"},
                                                       {"index": 2, "reason": "missing_before_evidence"}])
        reply["steps"]["step/3"]["state_changes"].pop(0)
        self.assertIsNone(validate_trajectory(reply, events, actions)["steps"][2]["state_changes"])

    def test_no_change_requires_complete_public_state_and_keeps_receipt(self):
        events = {"step/1": {"before": {"stock": []}, "action": "check", "after": {"stock": []}}}
        model = Model(None, None)
        def reconstruct(data):
            reply = unknown_state(data)
            step, = reply["steps"].values()
            step["state_changes"] = []
            step["post_observation"].update(scope="tracked_state", coverage="complete", facts=[
                {"entity": "inventory", "attribute": "stock", "item": None, "value": [],
                 "source_observation_ids": ["step/1"]}])
            return reply
        model.reconstruct = reconstruct
        step, = new_state(model).record_episode("R", events)["steps"]
        self.assertEqual(step["state_changes"], [])
        self.assertEqual(step["observed_feedback"][0]["value"], {"stock": []})

    def test_failed_reconstruction_never_enters_learning_history(self):
        model = Model(None, None)
        state = new_state(model)
        model.reconstruct = lambda _: {"initial_state": [], "steps": {}}
        with self.assertRaisesRegex(IncompleteSkill, "trajectory_state"):
            state.update("H01", {"submitted": "A", "feedback": False})
        self.assertEqual(len(model.reconstructions), 3)
        self.assertFalse(state.episodes or state.votes or model.histories or model.replayed_episodes)
        model.reconstruct = unknown_state
        state.record_episode("H01", {"submitted": "A", "feedback": False})
        self.assertIn("H01", state.episodes)

    def test_replay_keeps_similarly_numbered_steps_in_separate_episodes(self):
        state = new_state(Model(None, lambda check, events: (events["step/1"], "step/1")))
        state.record_episode("R05", {"step/1": "support"})
        state.record_episode("R06", {"step/1": "conflict"})
        state.replay({"draft": {"kind": "whole draft", "text": "Pack the predicted items."}})
        self.assertEqual([v["status"] for v in state.votes["draft"].values()], ["support", "conflict"])
        self.assertEqual(len(state.model.replay_systems), 2)

    def test_trigger_and_observation_are_independent(self):
        state = new_state(Model(None, lambda *_: ("support", "initial")))
        state.record_episode("R01", {"initial": {"birthday": False}})
        state.replay({"c": {"kind": "rule", "text": "Pack c on birthdays."}})
        original = state.votes["c"]["R01"]
        for trigger, comparison, scope in [("no", "match", "not exercised"), ("uncertain", "match", "underspecified"),
                                           ("yes", "untested", "concrete")]:
            with self.subTest(trigger=trigger, comparison=comparison):
                vote = dict(original, trigger_match=trigger, comparison=comparison)
                validate_verdict(vote, {"kind": "rule", "text": "Pack c on birthdays."}, ["initial"])
                self.assertEqual(vote["status"], "unknown")
                self.assertEqual(vote["scope"], scope)

    def test_positive_step_cannot_hide_an_unexplained_reward(self):
        state = new_state(Model(None, lambda *_: ("support", "step/1")))
        state.record_episode("R12", {"step/1": "pack c: reward 1", "step/2": "pack d: reward 1"})
        subject = {"kind": "whole draft", "text": "Pack c on birthdays."}
        state.replay({"draft": subject})
        subject = {"kind": "whole draft", "draft_lines": {"L1": subject["text"]}}
        vote = state.votes["draft"]["R12"]
        vote["coverage"]["step/2"]["comparison"] = "unexplained"
        validate_verdict(vote, subject, ["step/1", "step/2"])
        self.assertEqual(vote["status"], "unknown")
        vote["coverage"]["step/2"].update(comparison="match", trigger_match="yes", line_id="none")
        vote["status"] = "support"
        validate_verdict(vote, subject, ["step/1", "step/2"])
        self.assertEqual(vote["coverage"]["step/2"]["comparison"], "unexplained")
        self.assertEqual(vote["status"], "unknown")
        vote["coverage"]["step/1"]["comparison"] = "contradiction"
        vote["status"] = "conflict"
        validate_verdict(vote, subject, ["step/1", "step/2"])
        self.assertEqual(vote["status"], "conflict")
        vote["coverage"]["step/1"]["line_id"] = "L99"
        with self.assertRaisesRegex(ValueError, "supplied draft line"):
            validate_verdict(vote, subject, ["step/1", "step/2"])
        del vote["coverage"]["step/2"]
        with self.assertRaisesRegex(ValueError, "every observation"):
            validate_verdict(vote, subject, ["step/1", "step/2"])

    def test_draft_status_is_computed_from_validated_coverage(self):
        subject = {"kind": "whole draft", "draft_lines": {"L1": "If urgent, choose P2."}}
        observations = ["input", "submitted", "feedback"]
        def row(comparison, trigger, observed):
            return {"observed_outcome": observed, "line_id": "L1", "trigger_match": trigger,
                    "prediction": "P2", "comparison": comparison}

        # H03: the legacy verifier saw the refutation but voted unknown.
        original = {"input": row("contradiction", "yes", "P0"),
                    "submitted": row("unexplained", "no", "P0"),
                    "feedback": row("contradiction", "yes", "P0 confirmed correct")}
        line_checks = {"L1": "actionable"}
        vote = {"coverage": deepcopy(original), "line_checks": line_checks, "status": "unknown", "scope": "underspecified", "evidence": "input"}
        validate_verdict(vote, subject, observations)
        self.assertEqual((vote["status"], vote["scope"], vote["evidence"]), ("conflict", "concrete", "feedback"))
        self.assertIn("P0 confirmed correct", vote["reason"])

        original["input"]["trigger_match"] = "no"
        vote = {"coverage": deepcopy(original), "line_checks": line_checks}
        validate_verdict(vote, subject, observations)
        self.assertEqual(vote["status"], "conflict")
        original["feedback"]["trigger_match"] = "no"
        with self.assertRaisesRegex(ValueError, "input, feedback"):
            validate_verdict({"coverage": original}, subject, observations)

        context = dict(row("context", "uncertain", "Metadata"), line_id="none", prediction="No separate prediction")
        coverage = {e: context.copy() for e in observations}
        coverage["feedback"] = row("match", "yes", "P2 confirmed correct")
        for comparison, verdict, evidence in [("match", "support", "feedback"),
                                              ("unexplained", "unknown", "feedback"),
                                              ("context", "unknown", "feedback")]:
            with self.subTest(comparison=comparison):
                coverage["feedback"]["comparison"] = comparison
                if comparison == "context":
                    coverage["feedback"] = context.copy()
                vote = {"coverage": deepcopy(coverage), "line_checks": line_checks}
                validate_verdict(vote, subject, observations)
                self.assertEqual((vote["status"], vote["evidence"]), (verdict, evidence))

        for placeholder in ("unknown", "No separate prediction"):
            coverage["feedback"] = dict(row("match", "yes", "P0 confirmed"), prediction=placeholder)
            vote = {"coverage": deepcopy(coverage), "line_checks": line_checks}
            validate_verdict(vote, subject, observations)
            self.assertEqual(vote["status"], "unknown")
        coverage["input"]["line_id"] = "L1"
        coverage["feedback"] = row("match", "yes", "P2 confirmed")
        vote = {"coverage": coverage, "line_checks": line_checks}
        validate_verdict(vote, subject, observations)
        self.assertEqual(vote["status"], "unknown")
        self.assertEqual(vote["coverage"]["input"]["comparison"], "unexplained")

    def test_p01_replay_carries_complete_differences_and_skips_partial_boards(self):
        inputs = FamilyInputs("state_prediction", "P01")
        events = public_events(inputs.induction_messages("P01", "H04")[-1]["content"])
        model = Model(None, lambda *_: ("unknown", "step/1"))
        state = SkillState(inputs, model)
        state.record_episode("H04", events)
        with patch.object(model, "generate", wraps=model.generate) as generate:
            state.replay({"draft": {"kind": "whole draft", "text": "Only the clicked cell toggles."}})
        payload = json.loads(generate.call_args.args[0][1]["content"])
        self.assertEqual(payload["board_color_changes"]["step/1"],
                         [{"cell": "G", "before": "1", "after": "0"}, {"cell": "H", "before": "0", "after": "1"}])
        complete = {"colors": "000001100"}
        partial = {"step/1": {"before": complete, "after": complete},
                   "step/2": {"before": complete, "after": {"colors": "000"}},
                   "step/3": {"before": complete}}
        self.assertEqual(p01_board_changes(partial), {"step/1": []})

    def test_native_entry_point_all_four_formats(self):
        row = {"id": "H01", "steps": [{"action": "select", "reward": 1}], "outcome": {"ok": True}}
        inputs = [
            ("boolean", "MX01", json.dumps({"id": "H01", "input": "message", "submitted": "P0",
                                             "feedback": {"correct": False}}), "feedback"),
            ("multi_select", "GB01", "Public rewards.\n<recorded_experience>" + json.dumps(row)
             + "</recorded_experience>", "step/1"),
            ("dependency", "W01", json.dumps({"shared": {"tools": []}, "trajectories": [row]}), "outcome"),
            ("state_prediction", "P01", json.dumps({"trajectories": [{"id": "H01", "steps": [
                {"before": "0", "button": "a", "after": "1"}]}]}), "step/1"),
        ]
        self.assertIn("skill_state", METHODS)
        with TemporaryDirectory() as tmp:
            for family, instance, raw, citation in inputs:
                with self.subTest(instance=instance):
                    target = Path(tmp) / instance
                    adapter = SimpleNamespace(family=family, instance=instance, pyramid_context="Public rules.",
                        training=lambda _: [row], training_id=lambda r: r["id"],
                        induction_messages=lambda *args: [{"role": "system", "content": f"{instance} baseline"},
                                                          {"role": "user", "content": raw}])
                    model = Model(lambda _: [rule("Inspect the observation.")], lambda *_: ("support", citation))
                    args = ["family_skills", family, instance, "extract", "--method", "skill_state",
                            "--config", "fixture.json", "--out", str(target)]
                    with (patch.object(sys, "argv", args), patch.object(bool_skills, "FamilyInputs", return_value=adapter),
                          patch.object(bool_skills, "extraction_runtime", return_value=({"endpoints": {}}, None, None, None)),
                          patch("skill_experiments.model.RecordedModel", return_value=model)):
                        family_skills.main()
                    evidence = json.loads((target / "evidence/H01.json").read_bytes())
                    self.assertEqual(evidence["original"], raw)
                    self.assertEqual(len(model.reconstructions), 1)
                    self.assertEqual(set(model.reconstructions[0]), {"case", "events", "action_ids"})
                    self.assertEqual(model.histories[0]["trajectory_states"]["H01"], evidence["trajectory_state"])
                    self.assertTrue(all(s == evidence["trajectory_state"] for s in model.replayed_episodes))
                    self.assertEqual([s["step_id"] for s in evidence["trajectory_state"]["steps"]],
                                     ["submitted"] if family == "boolean" else ["step/1"])
                    self.assertEqual(model.proposal_systems, [f"{instance} baseline"])
                    self.assertEqual(model.histories[0]["stage_instructions"], PROPOSE)
                    expected_replay = "Public rules.\n\n" + CHECK
                    if instance == "P01":
                        expected_replay += "\n\n" + P01_BOARD_CHECK
                    self.assertEqual(set(model.replay_systems), {expected_replay})
                    self.assertIn(citation, evidence["events"])
                    self.assertEqual((target / "SKILL.md").read_bytes(), (target / "rounds/01/SKILL.md").read_bytes())
                    final = json.loads((target / "FROZEN.json").read_bytes())
                    self.assertEqual(final["model_judgments"], {"support": 1, "conflict": 0, "unknown": 0})
                    self.assertEqual(final["selected"], json.loads((target / "state.json").read_bytes())["verified"])

    def test_new_evidence_eliminates_alternative_even_when_selected_draft_passes(self):
        def judge(check, _):
            wrong = check["case"] == "H02" and "membership" in check["text"]
            return ("conflict" if wrong else "support"), "step/1"

        model = Model(lambda _: [rule("Pack tea."), rule("Check membership before packing tea.")], judge)
        state = new_state(model)
        state.update("H01", {"step/1": "member, packed tea, reward one"})
        self.assertEqual(len(state.rules), 2)
        first = state.current
        report = state.update("H02", {"step/1": "nonmember, packed tea, reward one"})
        self.assertEqual(state.current, first)
        self.assertFalse(report["requested_new_explanations"])
        other = next(k for k, r in state.rules.items() if "membership" in r["instruction"])
        self.assertEqual(state.votes[other]["H02"]["status"], "conflict")
        self.assertEqual(len(model.histories), 1)
        first_rule = [c for c in model.checks if c["case"] == "H01" and c["kind"] == "rule"]
        self.assertEqual(len(first_rule), 2)

    def test_counterexample_can_replace_every_old_decision_and_replay_the_history(self):
        def propose(data):
            if len(data["history"]) == 1:
                return [rule("Use sender alone.", "sender")]
            return [rule("Check the signed emergency flag.", "flag")]

        def judge(check, _):
            wrong = check["case"] == "H02" and "sender" in check["text"]
            return ("conflict" if wrong else "support"), "feedback"

        model = Model(propose, judge)
        state = new_state(model)
        state.update("H01", {"feedback": "accepted"})
        state.update("H02", {"feedback": "rejected"})
        repair = model.histories[-1]
        self.assertEqual(model.proposal_systems, ["Single H01", "Pooled"])
        self.assertNotIn("Full baseline training payload", json.dumps(repair))
        self.assertEqual(set(repair["history"]), {"H01", "H02"})
        self.assertEqual(repair["draft_feedback"]["H01"]["status"], "support")
        self.assertEqual(repair["rule_feedback"][0]["verdict"]["evidence"], "feedback")
        current = state.drafts[state.current]
        self.assertEqual(current["skill"], "1. Check the signed emergency flag.")
        self.assertEqual(set(state.votes[state.current]), {"H01", "H02"})
        self.assertEqual(set(state.votes[current["rules"][0]]), {"H01", "H02"})

    def test_single_case_shards_use_each_trajectorys_native_system(self):
        model = Model(lambda _: [rule("Choose A.")], None)
        def count(messages):
            cases = json.loads(messages[1]["content"])["history"]
            return model.settings.context_window if len(cases) > 1 else 100
        state = new_state(model)
        state.record_episode("H01", {"feedback": "yes"})
        state.record_episode("H02", {"feedback": "no"})
        model.counter = count
        state.proposals("H02", list(state.episodes), "Earlier skill")
        self.assertEqual(model.proposal_systems, ["Single H01", "Single H02"])
        self.assertEqual([list(p["history"]) for p in model.histories], [["H01"], ["H02"]])

    def test_whole_draft_precedence_can_override_per_rule_votes(self):
        def propose(_):
            return [rule("Classify ordinary messages.", "default", 1),
                    rule("Escalate flagged mail.", "exception", 2),
                    rule("First escalate flagged mail.", "exception", 0)]

        def judge(check, _):
            wrong = check["kind"] == "whole draft" and not check["text"].startswith("1. First escalate")
            return ("conflict" if wrong else "support"), "feedback"

        state = new_state(Model(propose, judge))
        state.update("H01", {"feedback": "accepted"})
        self.assertTrue(state.drafts[state.current]["skill"].startswith("1. First escalate"))
        self.assertTrue(all(state.votes[k]["H01"]["status"] == "support" for k in state.rules))

    def test_replay_failure_is_retryable_and_never_counts_as_a_counterexample(self):
        model = Model(None, lambda *_: ("conflict", "shared"))
        state = new_state(model)
        state.record_episode("H01", {"shared": "Public protocol.", "feedback": "incorrect"})
        subject = {"a": {"kind": "rule", "text": "Use A."}}
        state.replay(subject)
        self.assertNotIn("a", state.votes)
        self.assertEqual(state.errors[0]["case"], "H01")
        model.judge = lambda *_: ("support", "feedback", "underspecified")
        state.replay(subject)
        self.assertEqual(state.votes["a"]["H01"]["status"], "unknown")

    def test_rejection_preserves_only_the_observed_feedback(self):
        raw = '{"submitted":"P0","feedback":{"correct":false},"input":{"role":"manager"}}'
        self.assertEqual(public_events(raw), json.loads(raw))

    def test_aliases_for_a_single_output_always_compete_as_complete_policies(self):
        for family, instance, aliases, slot in [
            ("boolean", "MX01", ("priority_from_executive_sender", "priority_from_service_failure"), "assign_priority"),
            ("state_prediction", "P01", ("toggle_cell", "no_neighbor_effect"), "predict_click_effect"),
        ]:
            with self.subTest(instance=instance):
                policies = [rule("Use the first policy.", aliases[0]), rule("Use the second policy.", aliases[1])]
                model = Model(lambda _: policies, lambda *_: ("unknown", "step/1"))
                state = SkillState(FamilyInputs(family, instance), model)
                state.update("H01", {"step/1": "input"})
                self.assertEqual(model.histories[0]["decisions"], [slot])
                self.assertEqual({r["decision"] for r in state.rules.values()}, {slot})
                self.assertEqual({tuple(d["rules"]) for d in state.drafts.values()}, {(k,) for k in state.rules})
                self.assertIsNone(state.verified)
                self.assertEqual(state.verification[state.current]["unknown"], ["H01"])

    def test_line_checks_and_matches_gate_publication_independently_of_support_count(self):
        draft = {"skill": "1. If flagged, inspect.\n2. Otherwise submit.", "rules": ["a", "b"]}
        vote = {"status": "support", "line_checks": {"L1": "actionable", "L2": "actionable"},
                "coverage": {"feedback": {"comparison": "match", "line_id": "L1"}}}
        cases = ["H01", "H02"]
        issues = verification_issues(draft, {"H01": vote}, cases)
        self.assertEqual(issues, {"unchecked": ["H02"], "unexercised_lines": ["L2"]})
        second = deepcopy(vote)
        second["coverage"]["feedback"]["line_id"] = "L2"
        votes = {"H01": vote, "H02": second}
        self.assertEqual(verification_issues(draft, votes, cases), {})
        for issue in ("incompatible", "self_refuting", "unverified_advice"):
            second["line_checks"]["L1"] = issue
            self.assertEqual(verification_issues(draft, votes, cases), {"line_findings": {"L1": {"H02": issue}}})
        del second["line_checks"]["L1"]
        self.assertEqual(verification_issues(draft, votes, cases)["line_findings"], {"L1": {"H02": "unchecked"}})

    def test_verified_alternative_wins_over_ranked_disclaimer(self):
        actionable = "If the workpiece is untested, inspect its current state before choosing a processing operation."
        for first in ("Toggle it. However, this contradicts observed steps.", "Do A then B, but this sequence is untested."):
            with self.subTest(first=first):
                model = Model(lambda _: [rule(first), rule(actionable)], lambda *_: ("support", "feedback"))
                state = new_state(model)
                state.update("H01", {"feedback": "observed"})
                self.assertEqual(state.drafts[state.ranked_candidate]["skill"], "1. " + first)
                self.assertEqual(state.verification[state.ranked_candidate]["explicit_disclaimers"], ["L1"])
                self.assertEqual(state.current, state.verified)
                self.assertEqual(state.drafts[state.verified]["skill"], "1. " + actionable)

    def test_later_counterexample_revokes_publication_and_preserves_candidate(self):
        from .skill_state import extract
        records = {i: json.dumps({"id": i, "input": "same observation", "submitted": "A",
                                  "feedback": {"correct": i == "H01"}}) for i in ("H01", "H02")}
        inputs = SimpleNamespace(family="example", instance="I01", pyramid_context="Public protocol.",
            training=lambda _: list(records), training_id=lambda i: i,
            induction_messages=lambda _, i=None: [{"role": "system", "content": "Public induction instructions."},
                {"role": "user", "content": records[i] if i else json.dumps(records)}])
        model = Model(lambda _: [rule("Choose A.")],
                      lambda check, _: ("support" if check["case"] == "H01" else "conflict", "feedback"))
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with self.assertRaisesRegex(IncompleteSkill, "No draft passed training replay"):
                extract(inputs, model, folder)
            self.assertTrue((folder / "rounds/01/SKILL.md").is_file())
            for name in ("rounds/02/SKILL.md", "SKILL.md", "FROZEN.json"):
                self.assertFalse((folder / name).exists(), name)
            state = json.loads((folder / "state.json").read_bytes())
            self.assertIsNone(state["verified"])
            candidate = state["ranked_candidate"]
            self.assertEqual(state["votes"][candidate]["H02"]["evidence"], "feedback")
            self.assertEqual(state["verification"][candidate]["conflict"], ["H02"])
            self.assertEqual((folder / "CANDIDATE.md").read_text(), state["drafts"][candidate]["skill"])
            self.assertEqual((folder / "rounds/02/CANDIDATE.md").read_text(), (folder / "CANDIDATE.md").read_text())
