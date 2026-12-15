"""Offline Boolean Predict Cross and first-proposal tests on public histories."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from jsonschema import Draft7Validator

from ..python_replay import l2_refinement as baseline
from ..python_replay import prepare_suite
from ..python_replay.bucket_skills import build_tasks
from ..python_replay.python_triples import catalog
from . import boolean_policy, l1_cross, l1_prediction, l2_refinement, prepare_event_suite, selection_policy
from . import synthesize_event_l2 as cli, synthesize_skills
from .test_replay import Model


def proposal(labels, bucket_id, conditions=("a AND b", "c OR d", "e AND f", "default")):
    branches = [dict(when=when, effect=label, supporting_buckets=[bucket_id])
                for when, label in zip(conditions, labels, strict=True)]
    return dict(rules=[dict(id="R1", event={"submitted": "*"}, branches=branches)], unresolved=[])


class BooleanCross(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        instances = [entry for entry in catalog() if entry[0] == "boolean"]
        prepare_suite.prepare(cls.root / "inputs", instances=instances)
        plans = prepare_event_suite.build_plan(cls.root, "predict_cross", boolean_no_replay=True,
                                              only_family="boolean")
        cls.jobs = {job["instance"]: job for job in plans}

    def test_complete_boolean_plan(self):
        from skill_experiments.family_inputs import FamilyInputs

        self.assertEqual(set(self.jobs), {f"{p}{i:02d}" for p in ("MX", "OD", "CO", "HT") for i in range(1, 13)})
        for iid, job in self.jobs.items():
            self.assertEqual((job["records"], job["training_cases"], job["groups"]), (20, 20, 1))
            self.assertEqual((job["protocol"], job["heldout_cases"]), ("classification", 12))
            self.assertTrue(job["no_replay"])
            self.assertFalse(job["reuse_l1"])
            self.assertEqual(job["algorithm"], selection_policy.BOOLEAN_VERSION)
            check = job["l1_verification"]
            self.assertEqual((check["algorithm"], check["prediction_target"]), (l1_cross.VERSION, "correct"))
            # Each record is predicted once and reviewed by every other card.
            steps = [row["steps"][0] for row in FamilyInputs("boolean", iid).histories]
            counts = Counter((s["action"]["label"], s["observation"]["correct"]) for s in steps)
            self.assertEqual(job["cards"], len(counts), iid)
            self.assertEqual(check["cross_members"], len(steps) * (len(counts) - 1), iid)

    def test_payments_rule_is_rewritten_after_two_confirmed_core_examples(self):
        from skill_experiments.family_inputs import FamilyInputs

        tasks = build_tasks(cli.read(self.root / self.jobs["CO01"]["buckets"]), "CO01")
        card = next(t for t in tasks if t["id"] == "CO01-006")
        others = l1_cross.siblings(tasks, family="boolean")[card["id"]]
        original = "If condition a is true, then the team is @example/payments."
        revised = "If a and b are true, then the team is @example/payments."

        def reply(data, meta):
            if meta["phase"] == "l1_predict_rewrite":
                self.assertEqual([(r["submitted"], r["correct"]) for r in data["cross_feedback"]],
                                 [("@example/core", True)] * 2)
                return {"skill": revised}
            path = data["input"]["path"]
            applies = path.startswith(("sdk/src/payments/", "sdk/tests/payments/"))
            if data["skill"] == revised:
                applies = applies and path.startswith("sdk/tests/")
            if meta["phase"] == "l1_predict":
                return {"prediction": True if applies else None}
            self.assertEqual(data["skill_label"], "@example/payments")
            conflict = applies and (data["submitted"] == data["skill_label"]) != data["correct"]
            return dict(verdict="counterexample" if conflict else "no_counterexample",
                        claim=data["skill"], reason="Checked the module and test directory.")

        report = l1_prediction.predict_card(
            FamilyInputs("boolean", "CO01").pyramid_context, "CO01", card, original,
            self.root / "payments", lambda _: Model(reply), 1, l1_prediction.profile("boolean", "CO01"),
            siblings=others)
        self.assertEqual((report["members"], report["cross_members"]), (2, 18))
        first = report["rounds"][0]
        self.assertFalse(first["passed"])
        self.assertEqual({key for key, r in first["cross_reviews"].items() if r["verdict"] == "counterexample"},
                         {"H02/submitted", "H15/submitted"})
        self.assertEqual((report["selected_round"], report["passed"]), (1, True))

    def test_writer_and_frozen_reference(self):
        for iid in ("MX01", "OD01", "CO01", "HT02"):
            with self.subTest(instance=iid):
                self.run_writer(iid)

    def run_writer(self, iid):
        from evaluation.baseline_suites import Suite
        from skill_experiments.family_inputs import FamilyInputs

        job = self.jobs[iid]
        inputs = FamilyInputs("boolean", iid)
        labels = inputs.histories[0]["initial_observation"]["options"]
        feedback = {r["id"] + "/submitted": (r["steps"][0]["action"]["label"],
                                             r["steps"][0]["observation"]["correct"])
                    for r in inputs.histories}
        if iid == "HT02":
            self.assertEqual(len({label for label, _ in feedback.values()}), 3)
        counts = Counter()
        drafts = {}
        prompts = []

        class Capture(Model):
            def generate(self, prompt, budget, metadata, **kwargs):
                prompts.append(prompt)
                return super().generate(prompt, budget, metadata, **kwargs)

        def reply(data, meta):
            phase = meta["phase"]
            counts[phase] += 1
            bid = meta.get("bucket")
            if phase == "bucket_skill":
                self.assertEqual(set(data), {"submitted", "correct", "inputs"})
                drafts[bid] = data
                return {"skill": "Initial hypothesis."}
            if phase in ("l1_predict", "l1_cross_review"):
                label, correct = feedback[meta["record_id"]]
                self.assertEqual(data["submitted"], label)
                target = drafts[bid]["submitted"]
                if phase == "l1_predict":
                    self.assertEqual(set(data), {"skill", "input", "submitted"})
                    self.assertEqual(target, label)
                    self.assertIs(drafts[bid]["correct"], correct)
                    return {"prediction": correct}
                self.assertEqual(set(data), {"skill", "skill_label", "input", "submitted", "correct"})
                self.assertEqual(data["skill_label"], target)
                self.assertIs(data["correct"], correct)
                self.assertNotEqual((label, correct), (target, drafts[bid]["correct"]))
                # Only a confirmed different label triggers the scripted rewrite.
                conflict = not meta["round"] and correct and label != target
                verdict = "counterexample" if conflict else "no_counterexample"
                return dict(verdict=verdict, claim="Candidate condition.", reason="Checked a and b.")
            if phase == "l1_predict_rewrite":
                self.assertEqual(len(data["in_bucket"]), len(drafts[bid]["inputs"]))
                for item in data["in_bucket"]:
                    self.assertIs(item["expected"], drafts[bid]["correct"])
                target = drafts[bid]["submitted"]
                self.assertCountEqual([(item["submitted"], item["correct"]) for item in data["cross_feedback"]],
                                      [(label, ok) for label, ok in feedback.values() if ok and label != target])
                return {"skill": "Revised hypothesis."}
            self.assertEqual((phase, meta["round"]), ("propose", 0))
            self.assertEqual(data["allowed_labels"], labels)
            self.assertEqual(sum(len(b["inputs"]) for b in data["buckets"]), 20)
            for bucket in data["buckets"]:
                self.assertEqual(bucket["skill"], "Revised hypothesis.")
                self.assertEqual(bucket["inputs"], drafts[bucket["bucket_id"]]["inputs"])
            return proposal(labels, data["buckets"][0]["bucket_id"])

        out = self.root / iid
        argv = ["writer", iid, "--family", "boolean", "--l1-check", "predict_cross", "--no-replay",
                "--buckets", str(self.root / job["buckets"]), "--output", str(out),
                "--gpu", "0", "--port", "19210", "--workers", "1"]
        with patch.object(synthesize_skills, "model_factory", return_value=lambda _: Capture(reply)), \
                patch("sys.argv", argv):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        self.assertTrue(prompts[-1][-1]["content"].startswith(l2_refinement.CHECK_L1 + "\n\n"))
        for prompt in prompts:
            self.assertTrue(prompt[0]["content"].startswith(inputs.pyramid_context))
            self.assertNotRegex(prompt[-1]["content"], r"reward|operation_status|thread_id|level_delta|H[01]\d")
        self.assertEqual(counts, dict(bucket_skill=job["cards"], l1_predict=40,
                                      l1_cross_review=2 * job["l1_verification"]["cross_members"],
                                      l1_predict_rewrite=job["cards"], propose=1))
        folder = out / "L2/boolean" / iid
        skill = prepare_event_suite.validate_library(folder, job).decode()
        receipt = cli.read(folder / "manifest.json")["l1_verification"]
        self.assertEqual(receipt["passed"], job["cards"])
        self.assertEqual(receipt["without_cross_evidence"], [])
        for bid, draft in drafts.items():
            report = cli.read(out / "L1-verified/boolean" / iid / bid / "report.json")
            self.assertCountEqual(report["sibling_buckets"], set(drafts) - {bid})
            own = {key for key, pair in feedback.items() if pair == (draft["submitted"], draft["correct"])}
            for result in report["rounds"]:
                self.assertEqual(set(result["predictions"]), own)
                self.assertEqual(set(result["cross_reviews"]), set(feedback) - own)
                for key, review in result["cross_reviews"].items():
                    self.assertEqual((review["submitted"], review["correct"]), feedback[key])
        self.assertEqual(skill, (folder / "SKILL.md").read_bytes().decode())
        self.assertIn("4. default -> " + labels[-1], skill)
        self.assertFalse(list(folder.rglob("verification.json")))
        self.assertFalse(list(folder.rglob("round-1")))
        suite = Suite("boolean", iid)
        case = next(iter(suite.questions))
        messages = suite.opening(case, "skill_state", skill, suite.session(case))
        self.assertEqual(json.loads(messages[-1]["content"])["reference_context"], dict(kind="skill", content=skill))

    def test_co01_retry_uses_constrained_slots_and_keeps_evidence(self):
        from skill_experiments.family_inputs import FamilyInputs

        inputs = FamilyInputs("boolean", "CO01")
        data = cli.read(self.root / self.jobs["CO01"]["buckets"])
        rows = [dict(bucket=b, skill="Hypothesis.") for b in build_tasks(data, "CO01")]
        cards, evidence, records = baseline.prepare(rows, data, "CO01")
        labels = inputs.training("CO01")[0]["initial_observation"]["options"]
        draft = proposal(labels, "CO01-006", ("a", "b", "c OR d OR e", "default"))
        draft["unresolved"] = ["Check overlap."]
        for branch, card in zip(draft["rules"][0]["branches"], cards):
            branch["supporting_buckets"] = [card["bucket_id"]]
        expected = deepcopy(draft)
        expected["rules"][0]["branches"][0]["when"] = "a AND f"
        requests = []

        class Writer(Model):
            def generate(self, prompt, budget, metadata, *, response_format):
                response = super().generate(prompt, budget, metadata)
                schema = response_format["json_schema"]["schema"]
                Draft7Validator(schema).validate(json.loads(response.skill()))
                requests.append((prompt, schema))
                return response

        def reply(payload, meta):
            self.assertEqual((meta["phase"], meta["round"]), ("propose", 0))
            self.assertEqual(sum(len(b["inputs"]) for b in payload["buckets"]), 20)
            if not requests:
                return draft
            self.assertIn("Missing facts include f", payload["validation_error"])
            self.assertIn("X AND (Y OR Z)", payload["validation_error"])
            self.assertEqual(payload["rejected_candidate"], draft)
            return dict(layout="1 AND 2 | 3 | 4 OR 5 OR 6", fact_order="afbcde")

        folder = self.root / "co-repair"

        def run(callback):
            return l2_refinement.refine_group(
                inputs, "CO01", cards, evidence, records, data["schema"], folder, lambda _: Writer(callback),
                1, 0, family="submitted:*", proposal_only=True)

        self.assertEqual(run(reply)["policy"], expected)
        self.assertEqual(len(requests), 2)
        self.assertIn("Allowed CO condition templates", requests[0][0][-1]["content"])
        self.assertEqual(requests[1][1]["required"], ["layout", "fact_order"])
        self.assertEqual(cli.read(folder / "round-0/candidate.json"), expected)
        self.assertIn("1. a AND f -> ", (folder / "SKILL.md").read_text(encoding="utf-8"))
        self.assertEqual(run(self.fail)["policy"], expected)
        self.assertFalse((folder / "round-1").exists())


class BooleanPolicyTests(unittest.TestCase):
    labels = ["A", "B", "C", "D"]
    cards = [{"bucket_id": "B1"}]

    def test_equivalent_grouping_normalizes_without_mutating_raw_candidate(self):
        for prefix, raw, expected in [
            ("MX", ["(a OR b)", "(c OR d)", "(e OR f)"], ["a OR b", "c OR d", "e OR f"]),
            ("MX", [" ( a AND b OR c ) ", "((d))", "e AND f"], ["(a AND b) OR c", "d", "e AND f"]),
            ("CO", ["((a) AND ((b OR c)))", "d OR e", "f"], ["a AND (b OR c)", "d OR e", "f"]),
            ("HT", ["a OR ( b AND c )", "(d OR e)", "f"], ["a OR (b AND c)", "d OR e", "f"]),
            ("OD", ["(a OR b) OR c", "d", "e\tAND   f"], ["a OR b OR c", "d", "e AND f"]),
        ]:
            with self.subTest(prefix=prefix, raw=raw):
                schema, validate = boolean_policy.proposal(prefix, self.cards, self.labels)
                original = proposal(self.labels, "B1", [*raw, " DEFAULT "])
                snapshot = deepcopy(original)
                result = validate(original)
                self.assertEqual(original, snapshot)
                self.assertEqual(result, proposal(self.labels, "B1", [*expected, "default"]))
                self.assertEqual(validate(result), result)
                Draft7Validator(schema).validate(result)

    def test_normalization_never_drops_unsupported_syntax(self):
        for prefix, condition in [("CO", "(a AND b) OR c"), ("OD", "a AND (b OR c)"),
                                  ("MX", "a AND (b OR c)"), ("HT", "(a OR b) AND c"),
                                  ("MX", "(a OR b OR c"), ("CO", "a OR b OR c)"),
                                  ("OD", "a OR () b OR c"), ("HT", "NOT a AND b AND c"),
                                  ("OD", "a OR b OR c OR d"), ("MX", "a OR b OR c H01")]:
            with self.subTest(prefix=prefix, condition=condition), self.assertRaises(ValueError):
                _, validate = boolean_policy.proposal(prefix, self.cards, self.labels)
                validate(proposal(self.labels, "B1", [condition, "d", "e OR f", "default"]))

    def test_all_problems_reported_together_and_only_valid_repairs_allowed(self):
        bad = ["b AND f", "(d is false AND e is false) OR (f AND d is false)", "a AND f", "otherwise"]
        draft = proposal(["A", "B", "A", "D"], "B1", bad)
        _, validate = boolean_policy.proposal("HT", self.cards, self.labels)
        with self.assertRaises(baseline.RuleFieldError) as caught:
            validate(draft)
        for detail in ("Branch 2", "negation", "Branch 4", "Missing facts include c",
                       "Repeated facts include d, f", "Missing ['C']", "repeated ['A']", "X OR (Y AND Z)"):
            self.assertIn(detail, str(caught.exception))
        _, wire, assemble = boolean_policy.repair("Public", "HT", dict(allowed_labels=self.labels),
                                                  draft, caught.exception)
        valid = dict(layout="1 AND 2 | 3 OR (4 AND 5) | 6", fact_order="bfdeca", label_order=self.labels)
        for invalid in [dict(fact_order="bfdefa"), dict(layout="1 | 2 | 3 OR 4 OR 5 OR 6"),
                        dict(label_order=["A"] * 4), dict(unresolved=[])]:
            self.assertFalse(Draft7Validator(wire).is_valid(dict(valid, **invalid)))
        Draft7Validator(wire).validate(valid)
        self.assertEqual(validate(assemble(valid)), proposal(self.labels, "B1", [
            "b AND f", "d OR (e AND c)", "a", "default"]))
        draft["rules"][0]["branches"][0]["supporting_buckets"] = ["unknown"]
        with self.assertRaises(ValueError) as caught:
            validate(draft)
        self.assertIn("unknown", str(caught.exception))
        self.assertIn("Repeated facts", str(caught.exception))
        self.assertNotIsInstance(caught.exception, baseline.RuleFieldError)

    def test_decoder_choices_and_repair_layouts_follow_each_public_grammar(self):
        for prefix in ("MX", "CO", "HT", "OD"):
            schema, validate = boolean_policy.proposal(prefix, self.cards, self.labels)
            branches = schema["properties"]["rules"]["items"]["properties"]["branches"]
            choices = branches["items"]["properties"]["when"]["enum"]
            self.assertIn("default", choices)
            self.assertNotIn("a AND a", choices)
            self.assertNotIn("NOT a", choices)
            self.assertEqual("(a AND b) OR c" in choices, prefix == "MX")
            self.assertEqual("a AND (b OR c)" in choices, prefix in ("CO", "HT"))
            self.assertEqual("a OR (b AND c)" in choices, prefix in ("CO", "HT"))
            for text in choices:
                if text != "default":
                    self.assertEqual(boolean_policy.normalize(f" (( {text} )) ", prefix), text)
            for layout in boolean_policy.layouts(prefix):
                terms = layout.translate(str.maketrans("123456", "fdecab")).split(" | ")
                policy = proposal(self.labels, "B1", [*terms, "default"])
                self.assertEqual(validate(policy), policy)

    def test_label_retry_locks_conditions_and_exhaustion_never_saves_a_candidate(self):
        schema, validate = boolean_policy.proposal("MX", self.cards, self.labels)
        draft = proposal(["A", "B", "A", "D"], "B1")
        evidence = dict(allowed_labels=self.labels)

        def repair(policy, error):
            prompt, wire, assemble = boolean_policy.repair("Public", "MX", evidence, policy, error)
            self.assertEqual(wire["required"], ["label_order"])
            self.assertEqual(len(wire["properties"]["label_order"]["enum"]), 24)
            self.assertEqual(validate(assemble(dict(label_order=self.labels))), proposal(self.labels, "B1"))
            return prompt, wire, assemble

        def invalid_reply(payload, meta):
            if "rejected_candidate" in payload:
                return dict(label_order=self.labels, fact_order="abcdef")
            return draft

        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with self.assertRaises(baseline.InvalidCandidate):
                baseline.request(lambda _: Model(invalid_reply), folder, baseline.messages("Public", "Propose", evidence),
                                 schema, validate, {"phase": "propose"}, candidate_cards=self.cards,
                                 field_repair=repair)
            self.assertEqual(len(list(folder.glob("attempt-*/error.json"))), 3)
            self.assertFalse((folder / "result.json").exists())

    def test_public_grammar_and_distinct_winners(self):
        labels = ["A", "B", "C", "D"]
        for prefix, mixed in [("MX", "(a AND b) OR c"), ("CO", "a OR (b AND c)"), ("HT", "a AND (b OR c)")]:
            _, validate = boolean_policy.proposal(prefix, [{"bucket_id": "B1"}], labels)
            value = proposal(labels, "B1", [mixed, "d OR e", "f", "default"])
            self.assertEqual(validate(value), value)
            _, checkout = boolean_policy.proposal("OD", [{"bucket_id": "B1"}], labels)
            with self.assertRaises(ValueError):
                checkout(value)
        for invalid in [proposal(["A", "B", "A", "D"], "B1"), proposal(labels, "unknown"),
                        proposal(labels, "B1", ["H01", "b AND c", "d OR e OR f", "default"]),
                        proposal(labels, "B1", ["a", "a AND c", "d OR e OR f", "default"]),
                        proposal(labels, "B1", ["default", "a OR b", "c AND d", "e OR f"])]:
            with self.assertRaises(ValueError):
                validate(invalid)
