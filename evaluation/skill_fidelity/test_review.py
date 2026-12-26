"""Regression checks for the rules-only review protocol."""
import json
import unittest

from .codeowners import validate_routing_features
from .prepare import HERE, build_input, digest, read_json
from .validate import NAMES, validate


class PublishedInputs(unittest.TestCase):
    def test_frozen_batch(self):
        manifest = read_json(HERE / "manifest.json")
        self.assertEqual(digest((HERE / manifest["prompt_source"]).read_bytes()), manifest["prompt_sha256"])
        self.assertEqual(len(manifest["jobs"]), 159)
        for job in manifest["jobs"]:
            with self.subTest(key=job["key"]):
                case = build_input(job, manifest["review_protocol"])
                raw = (json.dumps(case, ensure_ascii=False, indent=2) + "\n").encode()
                self.assertEqual(digest(raw), job["input_sha256"])
                self.assertEqual(set(case), {"case_id", "requirements", "reference_rules", "final_skills"})
                self.assertEqual(case["requirements"]["coverage_scope"], job["scope"])
                self.assertEqual("feature_check_instructions" in case["requirements"], job["instance"] == "CO01")

    def test_suffix_mismatch_needs_a_distinguishing_path(self):
        skills = [dict(id="S1",text="Map f = .py/.test.ts.")]
        rows = [dict(feature=k,status="Not restated") for k in "abcdef"]
        findings = {"F1":{"example_ids":["E1"]}}
        examples = {"E1":{"facts":"sdk/tests/payments/v1/custom/models/refund.test.ts"}}
        with self.assertRaises(ValueError):
            validate_routing_features(skills, rows, findings, examples)
        rows[-1].update(status="Mismatch", finding_id="F1", skill_evidence=[dict(id="S1",quote="f = .py/.test.ts")],
                        witness=dict(example_id="E1",reference_value=False,skill_value=True))
        validate_routing_features(skills, rows, findings, examples)
        examples["E1"]["facts"] = "sdk/src/payments/v1/custom/models/refund.py"
        with self.assertRaises(ValueError):
            validate_routing_features(skills, rows, findings, examples)


class RulesOnlyReviewRegressions(unittest.TestCase):
    def setUp(self):
        self.case = {
            "case_id": "sample", "final_skills": [{"id": "S1", "text": "When A holds, choose Y."}],
            "reference_rules": [{"id": "R1", "text": "A can hold. When A holds, choose only X."}],
            "requirements": {"coverage_scope": "task-specific", "review_protocol": "skill_fidelity_v3",
                             "executor_visible_task_conventions": []},
        }
        example = dict(id="E1", facts="A holds.", feasibility_basis="A can hold.",
                       feasibility_evidence=[dict(id="R1", quote="A can hold.")],
                       scope_basis="The skill covers A.", rule_application="Apply R1.",
                       expected_from_rule="X", guidance_from_skill="Y")
        check = dict(id="C1", checked_scope="A holds", comparison="Y contradicts R1.",
                     reference_evidence=[dict(id="R1", quote="choose only X")],
                     skill_evidence=[dict(id="S1", quote="choose Y")],
                     findings=[dict(id="F1", label="Incorrect claim", reason="Y contradicts R1.", example_ids=["E1"])],
                     examples=[example])
        unresolved = dict(id="C2", checked_scope="Other branches", comparison="Their applicability requires missing task facts.",
                          reference_evidence=[], skill_evidence=[], findings=[], examples=[])
        self.review = dict(case_id="sample", reviewed_skill_ids=["S1"], scope="task-specific", checks=[check, unresolved],
                           feature_checks=[], dimensions=[
                               dict(name=n, verdict="Found" if n == "Incorrect claim" else "Insufficient evidence",
                                    reason="See cited checks.", basis_ids=["C1", "C2"]) for n in NAMES])

    def test_supported_finding_takes_precedence_over_uncertainty(self):
        validate(self.case, self.review)
        self.review["dimensions"][1]["verdict"] = "Insufficient evidence"
        with self.assertRaisesRegex(AssertionError, "Finding contradicts"):
            validate(self.case, self.review)

    def test_reject_legacy_dimension_and_label(self):
        self.review["dimensions"].insert(3, dict(name="Unclear wording", verdict="Not applicable"))
        with self.assertRaisesRegex(AssertionError, "Missing dimensions"):
            validate(self.case, self.review)
        self.review["dimensions"].pop(3)
        self.review["checks"][0]["findings"][0]["label"] = "Unclear wording"
        with self.assertRaisesRegex(AssertionError, "Invalid finding"):
            validate(self.case, self.review)

    def test_rule_derived_example_needs_no_origin_and_needs_rule_evidence(self):
        validate(self.case, self.review)
        self.review["checks"][0]["examples"][0]["feasibility_evidence"] = []
        with self.assertRaisesRegex(AssertionError, "feasibility evidence"):
            validate(self.case, self.review)

    def test_benchmark_must_supply_scope(self):
        self.case["requirements"].pop("coverage_scope")
        with self.assertRaisesRegex(AssertionError, "coverage scope"):
            validate(self.case, self.review)


if __name__ == "__main__":
    unittest.main()
