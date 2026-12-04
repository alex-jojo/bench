"""Offline regressions for the shared state updater and native extraction command."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from evaluation.baseline_suites import METHODS
from skill_experiments import bool_skills, family_skills
from skill_experiments.model import Generation, Settings
from .skill_state import CHECK, PROPOSE, SkillState, public_events


class Model:
    settings = Settings()

    def __init__(self, propose, judge):
        self.propose, self.judge = propose, judge
        self.histories = []
        self.checks = []
        self.proposal_systems = []
        self.replay_systems = []

    def counter(self, messages):
        return 100

    def generate(self, messages, budget, metadata, *, response_format):
        assert response_format["type"] == "json_schema"
        data = json.loads(messages[-1]["content"])
        if "history" in data:
            self.proposal_systems.append(messages[0]["content"])
            self.histories.append(data)
            rules = self.propose(data)
            other = next((r["instruction"] for r in rules[1:] if r["decision"] == rules[0]["decision"]),
                         "If the alternate condition holds, " + rules[0]["instruction"])
            reply = {"rules": rules, "alternative": other}
        else:
            self.replay_systems.append(messages[0]["content"])
            reply = {}
            for tag, check in data["checks"].items():
                self.checks.append(check)
                status, citation, *scope = self.judge(check, data["episodes"][check["case"]])
                reply[tag] = {"prediction": check["text"], "evidence": citation, "status": status,
                              "scope": scope[0] if scope else "concrete", "reason": "Observed in this record."}
        return Generation({}, json.dumps(reply), "", True, "stop")


def rule(text, decision="routing", order=1):
    return {"decision": decision, "instruction": text, "order": order}


def new_state(model):
    return SkillState(SimpleNamespace(pyramid_context="Public protocol.", instance="I01",
        induction_messages=lambda _, case=None: [
            {"role": "system", "content": f"Single {case}" if case else "Pooled"},
            {"role": "user", "content": "Full baseline training payload"}]), model)


class SharedStateTests(unittest.TestCase):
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
                    model = Model(lambda _: [rule("Inspect the observation.")], lambda *_: ("unknown", citation))
                    args = ["family_skills", family, instance, "extract", "--method", "skill_state",
                            "--config", "fixture.json", "--out", str(target)]
                    with (patch.object(sys, "argv", args), patch.object(bool_skills, "FamilyInputs", return_value=adapter),
                          patch.object(bool_skills, "extraction_runtime", return_value=({"endpoints": {}}, None, None, None)),
                          patch("skill_experiments.model.RecordedModel", return_value=model)):
                        family_skills.main()
                    evidence = json.loads((target / "evidence/H01.json").read_bytes())
                    self.assertEqual(evidence["original"], raw)
                    self.assertEqual(model.proposal_systems, [f"{instance} baseline"])
                    self.assertEqual(model.histories[0]["stage_instructions"], PROPOSE)
                    self.assertEqual(set(model.replay_systems), {"Public rules.\n\n" + CHECK})
                    self.assertIn(citation, evidence["events"])
                    self.assertEqual((target / "SKILL.md").read_bytes(), (target / "rounds/01/SKILL.md").read_bytes())
                    self.assertEqual(json.loads((target / "FROZEN.json").read_bytes())["model_judgments"]["unknown"], 1)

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
        model.counter = count
        state = new_state(model)
        state.episodes = {"H01": {"feedback": "yes"}, "H02": {"feedback": "no"}}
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
        state.episodes["H01"] = {"shared": "Public protocol.", "feedback": "incorrect"}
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

    def test_conflicting_history_still_exports_a_skill_with_the_counterexample(self):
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
            skill = extract(inputs, model, folder)
            self.assertEqual((folder / "rounds/02/SKILL.md").read_text(), skill)
            final = json.loads((folder / "FROZEN.json").read_bytes())
            self.assertEqual(final["model_judgments"], {"support": 1, "conflict": 1, "unknown": 0})
            state = json.loads((folder / "state.json").read_bytes())
            self.assertEqual(state["votes"][final["selected"]]["H02"]["evidence"], "feedback")
