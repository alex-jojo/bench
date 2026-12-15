"""Regression tests for EASE public replay, skill rendering and native entry points."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from evaluation.baseline_eval import case_skills
from evaluation.baseline_suites import Suite
from skill_experiments import bool_skills, family_skills
from algorithm.ease_observations import boolean_facts, public_case, selection_constraints
from algorithm.ease_replay import compare_drafts, extract, numbered_observations
from algorithm.ease_rules import predict, render, verify_rules
from skill_experiments.family_inputs import FamilyInputs
from skill_experiments.model import Generation, IncompleteSkill, Settings
from skill_experiments.pipeline_test_support import offline, response


def candidate(rules):
    return {"explanation": "Independently recorded rationale.", "rules": rules}


def constant(label):
    return {"ordered": [], "default": label}


def verdict(kind, ref):
    return {"verdict": kind, "evidence_id": ref, "reason": "Compared the observed result."}


class Model:
    settings = Settings()

    def __init__(self, respond):
        self.respond = respond
        self.phases = []

    def generate(self, messages, budget, metadata, **options):
        phase = metadata["phase"]
        self.phases.append(phase)
        result = self.respond(phase, json.loads(messages[-1]["content"]), options)
        return Generation({}, result if isinstance(result, str) else json.dumps(result), "", True, "stop")


class ReplayTest(unittest.TestCase):
    def test_mail_rule_is_independent_of_explanation_and_negative_is_only_an_exclusion(self):
        inputs = FamilyInputs("boolean", "MX01")
        row = inputs.histories[0]
        self.assertTrue(boolean_facts("MX", row)["e"])
        policy = {"ordered": [{"when": [{"e": True}], "label": "P0"}], "default": "P3"}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=[row]):
            model = Model(lambda *_: {"candidates": [{"explanation": "Use P3 for this executive.", "rules": policy}]})
            skill = extract(inputs, model, Path(tmp))
            frozen = json.loads((Path(tmp) / "FROZEN.json").read_bytes())
            self.assertEqual(model.phases, ["propose/H01"])
            self.assertEqual(frozen["verdicts"]["H01"]["prediction"], "P0")
            self.assertEqual(frozen["verdicts"]["H01"]["verdict"], "support")
            self.assertNotIn("Use P3 for this executive", skill)
            self.assertEqual(skill, render(policy, public_case(inputs, row)[0], row["initial_observation"]["options"], True))
            self.assertEqual(frozen["sha256"], hashlib.sha256(skill.encode()).hexdigest())
        failed = copy.deepcopy(row)
        failed["steps"][0]["observation"]["correct"] = False
        for label in ("P1", "P2", "P3"):
            self.assertEqual(verify_rules(constant(label), public_case(inputs, failed))["verdict"], "support")
        self.assertEqual(verify_rules(policy, public_case(inputs, failed))["verdict"], "contradict")
        self.assertEqual(verify_rules(constant(None), public_case(inputs, failed))["verdict"], "unknown")

    def test_alternatives_survive_until_later_evidence_and_unresolved_blocks_freezing(self):
        inputs = FamilyInputs("boolean", "MX01")
        rows = [copy.deepcopy(inputs.histories[0]) for _ in range(2)]
        rows[0]["steps"][0]["observation"]["correct"] = False
        rows[1]["id"] = "H02"
        rows[1]["initial_observation"]["email"]["id"] = "H02"
        rows[1]["steps"][0]["action"]["label"] = "P2"
        def propose(phase, request, options):
            return {"candidates": [candidate(constant("P1")), candidate(constant("P2"))] if phase == "propose/H01" else []}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            out = Path(tmp)
            model = Model(propose)
            extract(inputs, model, out)
            first = json.loads((out / "rounds/01.json").read_bytes())
            final = json.loads((out / "FROZEN.json").read_bytes())
            self.assertEqual(first["eligible"], ["H01-C1", "H01-C2"])
            self.assertEqual(final["chosen"], "H01-C2")
            self.assertEqual(list(final["compatible_candidates"]), ["H01-C2"])
            self.assertEqual(model.phases, ["propose/H01", "propose/H02"])
        rows[1]["steps"][0]["action"]["label"] = "P0"
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            out = Path(tmp)
            with self.assertRaises(IncompleteSkill):
                extract(inputs, Model(propose), out)
            self.assertTrue((out / "INCOMPLETE_SKILLS.json").is_file())
            self.assertFalse((out / "SKILL.md").exists())

    def test_rules_replay_real_gift_and_supplier_counterexamples(self):
        inputs = FamilyInputs("multi_select", "GB01")
        row = inputs.histories[0]
        policy = {"items": {"a": [{"first_order": True}], "b": [{}], "f": [{}]}, "unlisted": False}
        vote = verify_rules(policy, public_case(inputs, row))
        self.assertEqual(vote["verdict"], "contradict")
        self.assertIn("step/3", [c["source"] for c in vote["checks"] if c["consistent"] is False])
        partial = {"items": {"a": [{}]}, "unlisted": None}
        self.assertEqual(verify_rules(partial, public_case(inputs, row))["verdict"], "unknown")
        inputs = FamilyInputs("multi_select", "PR01")
        for idx, required in [(9, False), (11, True)]:
            facts, catalog, observations = public_case(inputs, inputs.histories[idx])
            labels = [c for c in observations if c.item == "C"]
            self.assertEqual([c.value for c in labels], [required])
            single = {"items": {"C": [{"settlement_channel": "direct"}]}, "unlisted": None}
            narrow = {"items": {"C": [{"settlement_channel": "direct", "settlement_region": "overseas"}]},
                      "unlisted": None}
            self.assertEqual(labels[0].check(predict(single, facts, catalog)), required)
            self.assertTrue(labels[0].check(predict(narrow, facts, catalog)))

    def test_bad_revision_fails_old_history_and_later_edit_repairs_the_draft(self):
        inputs = FamilyInputs("boolean", "MX01")
        rows = copy.deepcopy(inputs.histories)
        for i, row in enumerate(rows):
            executive = boolean_facts("MX", row)["e"]
            row["steps"][0] = {"action": {"label": "P0" if executive else "P1"}, "observation": {"correct": True}}
        split = next(i for i, row in enumerate(rows) if not boolean_facts("MX", row)["e"])
        self.assertLess(split + 1, len(rows))
        repaired = {"ordered": [{"when": [{"e": True}], "label": "P0"}], "default": "P1"}
        def propose(phase, req, options):
            if req["trajectory_id"] == rows[0]["id"]:
                return {"candidates": [candidate(constant("P0"))]}
            if req["trajectory_id"] == rows[split]["id"]:
                return {"candidates": [candidate(constant("P1"))]}
            if req["trajectory_id"] == rows[split + 1]["id"]:
                self.assertIn(rows[split]["id"], req["unresolved_history"])
                return {"candidates": [candidate(repaired)]}
            return {"candidates": []}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            out = Path(tmp)
            model = Model(propose)
            extract(inputs, model, out)
            rnd = json.loads((out / "rounds" / f"{split + 1:02}.json").read_bytes())
            checks = rnd["verdicts"][rows[split]["id"] + "-C1"]
            self.assertEqual(set(checks), {rows[0]["id"], rows[split]["id"]})
            self.assertEqual(checks[rows[split]["id"]]["verdict"], "support")
            self.assertEqual(checks[rows[0]["id"]]["verdict"], "contradict")
            self.assertIsNone(rnd["chosen"])
            receipt = json.loads((out / "FROZEN.json").read_bytes())
            self.assertEqual(len(receipt["verdicts"]), 20)
            self.assertEqual(sum(p.startswith("propose/") for p in model.phases), 20)
            self.assertEqual([p for p in model.phases if p.startswith("repair/")], ["repair/" + rows[split]["id"]])

    def test_last_round_repair_sees_the_failed_rule_without_an_incumbent(self):
        inputs = FamilyInputs("boolean", "MX01")
        row = inputs.histories[2]
        self.assertEqual(row["id"], "H03")
        def respond(phase, req, options):
            if phase == "propose/H03":
                return {"candidates": [candidate(constant("P3"))]}
            self.assertEqual(phase, "repair/H03")
            failure, = req["failure_feedback"]["examples"]
            self.assertEqual(failure["trajectory_id"], "H03")
            self.assertEqual(failure["candidate_id"], "H03-C1")
            check, = failure["failed_checks"]
            self.assertEqual((check["at"], check["predicted"], check["must_equal"]), ("step/1", "P3", "P0"))
            return {"candidates": [candidate(constant("P0"))]}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=[row]):
            extract(inputs, Model(respond), Path(tmp))
            receipt = json.loads((Path(tmp) / "FROZEN.json").read_bytes())
            self.assertEqual(receipt["chosen"], "H03-R1")

    def test_rejected_new_revision_is_explained_even_when_incumbent_passes(self):
        inputs = FamilyInputs("boolean", "MX01")
        rows = copy.deepcopy(inputs.histories[:3])
        for row in rows:
            row["steps"][0] = {"action": {"label": "P3"}, "observation": {"correct": False}}
        def respond(phase, req, options):
            if phase == "propose/H01":
                return {"candidates": [candidate(constant("P0"))]}
            if phase == "propose/H02":
                return {"candidates": [candidate(constant("P3"))]}
            self.assertEqual(phase, "propose/H03")
            failure, = req["failure_feedback"]["examples"]
            self.assertEqual(failure["failed_checks"][0]["must_differ_from"], "P3")
            self.assertNotIn("must_equal", failure["failed_checks"][0])
            return {"candidates": []}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            extract(inputs, Model(respond), Path(tmp))

    def test_gift_failure_feedback_survives_an_unsuccessful_repair(self):
        inputs = FamilyInputs("multi_select", "GB01")
        rows = inputs.histories[1:3]
        self.assertEqual(rows[0]["id"], "R02")
        wrong = {"items": {"c": [{}], "f": [{}]}, "unlisted": False}
        def respond(phase, req, options):
            if phase == "propose/R02":
                return {"candidates": [candidate(wrong)]}
            if phase in ("repair/R02", "propose/R03"):
                failure, = req["failure_feedback"]["examples"]
                self.assertEqual(failure["trajectory_id"], "R02")
                by_item = {c["item"]: c for c in failure["failed_checks"]}
                for item, step in (("b", "step/2"), ("a", "step/4")):
                    c = by_item[item]
                    self.assertEqual((c["at"], c["predicted"], c["must_equal"]), (step, False, True))
            return {"candidates": []}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            model = Model(respond)
            with self.assertRaises(IncompleteSkill):
                extract(inputs, model, Path(tmp))
            self.assertEqual(model.phases, ["propose/R02", "repair/R02", "propose/R03", "repair/R03"])
            terminal = json.loads((Path(tmp) / "INCOMPLETE_SKILLS.json").read_bytes())["failure_feedback"]
            self.assertEqual(terminal["status"], "no_candidate_passed")
            self.assertEqual(terminal["examples"][0]["candidate_id"], "R02-C1")

    def test_gift_tradeoff_supplies_both_real_orders_to_the_next_proposal(self):
        inputs = FamilyInputs("multi_select", "GB01")
        rows = inputs.histories[:3]

        def policy(condition):
            return {"items": {"a": condition, "b": condition, "c": [{"birthday": True}],
                              "f": [{"courier": True}]}, "unlisted": False}

        member, first_order, always = (policy([term]) for term in ({"member": True}, {"first_order": True}, {}))

        def respond(phase, request, options):
            if phase == "propose/R01":
                return {"candidates": [candidate(member)]}
            if phase == "propose/R02":
                return {"candidates": [candidate(first_order)]}
            if phase == "propose/R03":
                self.assertEqual(request["current_rules"], member)
                comparison = request["failure_feedback"]["draft_comparison"]
                self.assertEqual(comparison["working_draft"], "R01-C1")
                self.assertIn("first_order", comparison["alternative_skill_excerpt"])
                wins = {w["trajectory_id"]: w for w in comparison["witnesses"]}
                for case, winner, loser in (("R01", "R01-C1", "R02-C1"), ("R02", "R02-C1", "R01-C1")):
                    witness = wins[case]
                    self.assertEqual((witness["supported_by"], witness["other"], witness["verdict"]),
                                     (winner, loser, "contradict"))
                    self.assertEqual(witness["public_facts"]["member"], case == "R01")
                    self.assertTrue(witness["predictions"][winner]["a"])
                    self.assertFalse(witness["predictions"][loser]["a"])
                return {"candidates": [candidate(always)]}
            return {"candidates": []}

        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            out = Path(tmp)
            extract(inputs, Model(respond), out)
            second = json.loads((out / "rounds/02.json").read_bytes())
            self.assertIsNone(second["chosen"])
            frozen = json.loads((out / "FROZEN.json").read_bytes())
            self.assertEqual(frozen["chosen"], "R03-C1")
            self.assertEqual(list(frozen["verdicts"]), ["R01", "R02", "R03"])
            self.assertEqual(set(frozen["compatible_candidates"]), {"R03-C1"})

    def test_partial_repair_checks_the_old_draft_on_the_new_counterexample(self):
        inputs = FamilyInputs("dependency", "W01")
        rows = inputs.histories[:4]
        for old_status, expected in (("unknown", "revision"), ("support", "original")):
            with self.subTest(old_status=old_status), tempfile.TemporaryDirectory() as tmp:
                def respond(phase, req, options):
                    if phase in ("propose/R01", "repair/R03"):
                        skill = "original" if phase == "propose/R01" else "revision"
                        return {"candidates": [{"skill": skill, "explanation": "Fixture."}]}
                    if phase.startswith("verify"):
                        case = phase.split("/")[2]
                        status = {("original", "R02"): "contradict", ("original", "R03"): old_status,
                                  ("revision", "R03"): "contradict"}.get((req["skill"], case), "support")
                        return verdict(status, "step/1")
                    if phase == "propose/R04":
                        self.assertEqual(req["current_skill"], expected)
                        comparison = req["failure_feedback"]["draft_comparison"]
                        self.assertEqual(comparison["support_counts"]["R03-R1"], 2)
                        if expected == "revision":
                            self.assertEqual(comparison["support_counts"]["R01-C1"], 1)
                            self.assertIn("R03", req["unresolved_history"])
                        else:
                            self.assertEqual(comparison["alternative"], "R03-R1")
                            self.assertEqual([w["trajectory_id"] for w in comparison["witnesses"]], ["R02", "R03"])
                    return {"candidates": []}

                out = Path(tmp)
                with patch.object(inputs, "training", return_value=rows), self.assertRaises(IncompleteSkill):
                    extract(inputs, Model(respond), out)
                summary = json.loads((out / "INCOMPLETE_SKILLS.json").read_bytes())
                self.assertEqual(summary["working_skill"], expected)
                self.assertIn("R04", summary["incumbent_verdicts"])
                self.assertFalse((out / "SKILL.md").exists())
                self.assertFalse((out / "FROZEN.json").exists())

    def test_partial_draft_ties_and_invalid_only_verdicts(self):
        pool = {k: {"skill": k} for k in ("invalid", "first", "incumbent")}
        cases = {"one": None}
        checks = {k: {"one": verdict("unknown" if k != "invalid" else "invalid", "")} for k in pool}
        def choose(base):
            return compare_drafts(base, pool, checks, cases, lambda k, s: checks[k][s])["working_draft"]

        self.assertEqual(choose(None), "first")
        self.assertEqual(choose("incumbent"), "incumbent")
        for votes in checks.values():
            votes["one"] = verdict("invalid", "")
        self.assertIsNone(choose(None))

    def test_eight_supports_beat_seven_even_when_revision_loses_old_successes(self):
        inputs = FamilyInputs("dependency", "W01")
        rows = inputs.histories[:10]
        cases = [inputs.training_id(row) for row in rows]
        def respond(phase, request, options):
            if phase == f"propose/{cases[0]}" or phase == f"repair/{cases[-1]}":
                skill = "old" if phase.startswith("propose") else "new"
                return {"candidates": [{"skill": skill, "explanation": "Fixture."}]}
            if phase.startswith("verify/"):
                supported = cases[:7] if request["skill"] == "old" else cases[2:]
                return verdict("support" if phase.split("/")[2] in supported else "contradict", "step/1")
            return {"candidates": []}

        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            out = Path(tmp)
            model = Model(respond)
            with self.assertRaises(IncompleteSkill):
                extract(inputs, model, out)
            record = json.loads((out / "INCOMPLETE_SKILLS.json").read_bytes())
            comparison = record["failure_feedback"]["draft_comparison"]
            self.assertEqual(record["working_skill"], "new")
            self.assertEqual(comparison["support_counts"], {f"{cases[0]}-C1": 7, f"{cases[-1]}-R1": 8})
            self.assertEqual(comparison["trajectory_count"], 10)
            self.assertFalse((out / "FROZEN.json").exists())
            self.assertEqual(sum(p.startswith("verify/") for p in model.phases), 20)

    def test_natural_language_repair_receives_cited_unknown_and_invalid_response_separately(self):
        inputs = FamilyInputs("dependency", "W01")
        row = inputs.histories[0]
        def respond(phase, req, options):
            if phase == "propose/R01":
                return {"candidates": [{"skill": s, "explanation": s} for s in ("silent", "unreadable")]}
            if phase.startswith("verify/"):
                return verdict("unknown", "step/2" if req["skill"] == "silent" else "invented")
            unknown, invalid = req["failure_feedback"]["examples"]
            self.assertEqual((unknown["verdict"], unknown["evidence_id"]), ("unknown", "step/2"))
            self.assertIn("treat_core", unknown["evidence_excerpt"])
            self.assertEqual(invalid["verdict"], "invalid")
            self.assertNotIn("evidence_id", invalid)
            return {"candidates": []}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=[row]):
            with self.assertRaises(IncompleteSkill):
                extract(inputs, Model(respond), Path(tmp))

    def test_cached_counterexample_stops_only_its_candidate_and_repair_checks_full_history(self):
        inputs = FamilyInputs("dependency", "W01")
        rows = inputs.histories[:4]

        def respond(phase, req, options):
            if phase == "propose/R01":
                return {"candidates": [{"skill": "Original draft", "explanation": "First observation."}]}
            if phase == "propose/R04":
                return {"candidates": [{"skill": "Intermediate draft", "explanation": "New observation."}]}
            if phase == "repair/R04":
                example = next(e for e in req["failure_feedback"]["examples"] if e["candidate_id"] == "R04-C1")
                self.assertEqual((example["trajectory_id"], example["evidence_id"]), ("R03", "step/1"))
                self.assertEqual(example["unchecked_trajectories"], ["R04"])
                return {"candidates": [{"skill": "Repaired draft", "explanation": "Addresses the conflict."}]}
            if phase.startswith("verify/"):
                source = phase.split("/")[2]
                if req["skill"] == "Original draft" and source == "R02":
                    return verdict("contradict", "step/1")
                if req["skill"] == "Intermediate draft":
                    if source == "R01":
                        return verdict("unknown", "")
                    if source == "R02":
                        return verdict("support", "invented")
                    if source == "R03":
                        return verdict("contradict", "step/1")
                return verdict("support", "step/1")
            return {"candidates": []}

        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=rows):
            out = Path(tmp)
            model = Model(respond)
            self.assertEqual(extract(inputs, model, out), "Repaired draft")
            record = json.loads((out / "rounds/04.json").read_bytes())
            self.assertEqual(list(record["verdicts"]["R01-C1"]), ["R01", "R02", "R03"])
            self.assertEqual([v["verdict"] for v in record["verdicts"]["R04-C1"].values()],
                             ["unknown", "invalid", "contradict"])
            self.assertEqual([p for p in model.phases if p.endswith("/R01-C1")],
                             ["verify/R01/R01/R01-C1", "verify/R02/R02/R01-C1", "verify/R03/R03/R01-C1"])
            self.assertNotIn("verify/R04/R04/R04-C1", model.phases)
            receipt = json.loads((out / "FROZEN.json").read_bytes())
            self.assertEqual(receipt["chosen"], "R04-R1")
            self.assertEqual(list(receipt["verdicts"]), [r["id"] for r in rows])
            self.assertTrue(all(v["verdict"] == "support" for v in receipt["verdicts"].values()))

    def test_ambiguous_zero_and_failed_terminal(self):
        inputs = FamilyInputs("multi_select", "OL01")
        row = copy.deepcopy(inputs.histories[0])
        row["steps"] = row["steps"][:1]
        row["steps"][0]["observation"]["reward"] = 0
        row["steps"][0]["observation"]["ok"] = False
        row["steps"][0]["observation"]["draft"] = []
        row["outcome"]["task_success"] = False
        self.assertFalse(selection_constraints("OL", row))
        inputs = FamilyInputs("multi_select", "MR01")
        row = copy.deepcopy(inputs.histories[0])
        row["steps"] = row["steps"][:1]
        first = row["steps"][0]
        key = first["action"]["arguments"]["device"]
        first["observation"]["reward"] = 1
        row["steps"].append(copy.deepcopy(first))
        row["steps"][-1]["observation"]["reward"] = 0
        row["outcome"]["task_success"] = False
        constraint, = selection_constraints("MR", row)
        self.assertTrue(constraint.check({key: True}))
        self.assertFalse(constraint.check({key: False}))
        inputs = FamilyInputs("multi_select", "GB01")
        row = copy.deepcopy(inputs.histories[0])
        row["steps"] = row["steps"][-1:]
        row["outcome"]["task_success"] = False
        c, = selection_constraints("GB", row)
        self.assertFalse(c.equal)
        self.assertFalse(c.check({k: k in c.value for k in row["initial"]["shelf"]}))
        self.assertIsNone(c.check(dict.fromkeys(row["initial"]["shelf"])))
        self.assertTrue(c.check(dict.fromkeys(row["initial"]["shelf"], False)))

    def test_invalid_new_rule_does_not_drop_valid_sibling_or_weaken_history(self):
        inputs = FamilyInputs("boolean", "MX01")
        row = inputs.histories[0]
        invalid = {"ordered": [{"when":[{"id":"H01"}], "label":"P0"}], "default":"P3"}
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=[row]):
            out = Path(tmp)
            extract(inputs, Model(lambda *_: {"candidates":[candidate(invalid), candidate(constant("P0"))]}), out)
            round1 = json.loads((out / "rounds/01.json").read_bytes())
            self.assertEqual(round1["eligible"], ["H01-C2"])
            self.assertTrue(round1["proposal_errors"])

    def test_gift_batch_format_errors_do_not_become_replay_verdicts(self):
        inputs = FamilyInputs("multi_select", "GB01")
        row = inputs.histories[0]
        selected = row["steps"][-1]["observation"]["box"]
        correct = {"items": {key: [{}] for key in selected}, "unlisted": False}
        invalid = {"items": {"a": [{"gift_wrap": True, "member": True, "birthday": True}]}, "unlisted": False}

        def respond(phase, request, options):
            fmt = options["response_format"]
            self.assertTrue(fmt["json_schema"]["strict"])
            batch = fmt["json_schema"]["schema"]["properties"]["candidates"]
            self.assertEqual(batch["maxItems"], 3)
            rules = batch["items"]["properties"]["rules"]
            self.assertEqual(set(rules["required"]), {"items", "unlisted"})
            self.assertFalse(rules["additionalProperties"])
            if phase == "propose/R01":
                return '{"candidates":[]} ]'
            if phase == "propose/R01/retry1":
                self.assertIn("validation_feedback", request)
                return {"candidates": [{**candidate({"items": {}}), "unlisted": None},
                                       candidate(invalid), candidate({"items": {}, "unlisted": False})]}
            self.assertEqual(phase, "repair/R01")
            return {"candidates": [candidate(correct)]}

        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=[row]):
            folder = Path(tmp)
            extract(inputs, Model(respond), folder)
            record = json.loads((folder / "rounds/01.json").read_bytes())
            self.assertEqual([(i["phase"], i["kind"], i.get("candidate")) for i in record["proposal_issues"]], [
                ("propose/R01", "format_error", None), ("propose/R01/retry1", "format_error", 1),
                ("propose/R01/retry1", "invalid_rule", 2)])
            self.assertEqual(set(record["verdicts"]), {"R01-C3", "R01-R1"})
            self.assertEqual(record["verdicts"]["R01-C3"]["R01"]["verdict"], "contradict")
            self.assertEqual(record["chosen"], "R01-R1")

    def test_every_natural_vote_has_its_own_candidate_and_only_recorded_citations(self):
        inputs = FamilyInputs("dependency", "W01")
        row = inputs.histories[0]
        text = inputs.induction_messages(inputs.instance, row["id"])[-1]["content"]
        _, refs = numbered_observations(text)
        self.assertEqual(json.loads(refs["step/2"]), row["steps"][1])
        self.assertTrue(all(quote in text for quote in refs.values()))
        def respond(phase, payload, options):
            if phase.startswith("propose"):
                return {"candidates":[{"skill": s, "explanation": "NON_AUTHORITATIVE"} for s in ("first", "second")]}
            self.assertNotIn("NON_AUTHORITATIVE", json.dumps(payload))
            schema = options["response_format"]["json_schema"]["schema"]
            self.assertEqual(schema["properties"]["evidence_id"]["enum"], [*refs, ""])
            if payload["skill"] == "first":
                return verdict("support", "invented")
            return verdict("support", "step/2")
        with tempfile.TemporaryDirectory() as tmp, patch.object(inputs, "training", return_value=[row]):
            out = Path(tmp)
            model = Model(respond)
            self.assertEqual(extract(inputs, model, out), "second")
            r = json.loads((out / "rounds/01.json").read_bytes())
            self.assertEqual(r["verdicts"]["R01-C1"]["R01"]["verdict"], "invalid")
            self.assertEqual(r["verdicts"]["R01-C2"]["R01"]["quote"], refs["step/2"])
            self.assertEqual(len([s for s in model.phases if "R01-C1" in s]), 3)
            self.assertEqual(len([s for s in model.phases if "R01-C2" in s]), 1)

    def test_all_four_cli_entries_publish_skills_usable_by_the_solver(self):
        for family, iid in [("boolean", "MX01"), ("multi_select", "GB01"),
                            ("dependency", "W01"), ("state_prediction", "P01")]:
            with self.subTest(family=family), tempfile.TemporaryDirectory() as tmp, offline():
                inputs = FamilyInputs(family, iid)
                row = inputs.histories[0]
                def transport(request, metadata):
                    if metadata["phase"].startswith("propose"):
                        fmt = request["response_format"]
                        self.assertEqual(fmt["type"], "json_schema")
                        batch = fmt["json_schema"]["schema"]["properties"]["candidates"]
                        field = "rules" if family in ("boolean", "multi_select") else "skill"
                        self.assertEqual(set(batch["items"]["required"]), {"explanation", field})
                        if family == "boolean":
                            item = candidate(constant("P0"))
                        elif family == "multi_select":
                            selected = row["steps"][-1]["observation"]["box"]
                            item = candidate({"items":{key:[{}] for key in selected}, "unlisted":False})
                        else:
                            item = {"explanation":"Fixture.", "skill":"Fixture procedure."}
                        result = {"candidates":[item]}
                    else:
                        self.assertEqual(request["response_format"]["type"], "json_schema")
                        result = verdict("support", "step/1")
                    raw = response(json.dumps(result), request["max_tokens"])
                    raw["local_runtime"] = {"physical_gpu_index":0, "physical_gpu_uuid":"fixture",
                                            "enable_thinking":True, "effective_top_k":request["top_k"],
                                            "max_output_tokens":request["max_tokens"]}
                    return raw
                out = Path(tmp) / "skill"
                runtime = ({"endpoints":{"extraction":{"gpu_index":0, "gpu_uuid":"fixture"}}},
                           Settings(), lambda _:17, transport)
                args = ["family_skills", family, iid, "extract", "--method", "ease_replay",
                        "--config", "fixture", "--out", str(out)]
                with patch.object(sys, "argv", args), patch.object(FamilyInputs, "training", return_value=[row]), \
                     patch.object(bool_skills, "extraction_runtime", return_value=runtime):
                    family_skills.main()
                suite = Suite(family, iid)
                skills = case_skills("ease_replay", suite.questions, out / "SKILL.md")
                self.assertEqual(set(skills), set(suite.questions))
                qid = next(iter(skills))
                opening = suite.opening(qid, "ease_replay", skills[qid], suite.session(qid))[1]["content"]
                if family == "boolean":
                    self.assertEqual(skills[qid], json.loads(opening)["reference_context"]["content"])
                else:
                    self.assertIn(skills[qid], opening)
