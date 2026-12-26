"""Validate one rule-only skill review and its evidence links."""
import argparse
import json
from pathlib import Path

from .codeowners import validate_example, validate_routing_features

NAMES = ["Incomplete coverage", "Incorrect claim", "Overgeneralization", "Unresolved conflict"]
VERDICTS = {"Found", "Not found in this review", "Insufficient evidence", "Not applicable"}


def verify_quotes(evidence, sources):
    for item in evidence:
        source_id, quote = item["id"], item["quote"]
        if source_id not in sources:
            raise ValueError(f"Evidence ID {source_id!r} is invalid for this field. Allowed IDs: {', '.join(sources)}. "
                             "Cite an exact supporting excerpt from an allowed source, or reconsider the claim.")
        if not isinstance(quote, str) or not quote.strip() or quote not in sources[source_id]:
            raise ValueError(f"Excerpt does not occur verbatim in {source_id}: {quote!r}")


def validate_features(case, review, findings, examples, skills, references):
    rows = review["feature_checks"]
    assert isinstance(rows, list), "Provide a feature_checks array"
    for row in rows:
        status = row["status"]
        assert isinstance(row["feature"], str) and row["feature"].strip(), "Missing feature name"
        assert status in ("Not restated", "Matches", "Mismatch", "Unclear"), "Invalid feature status"
        if status == "Not restated":
            continue
        assert row["skill_evidence"] and (row["reference_evidence"] or status == "Unclear"), "Missing feature definition evidence"
        verify_quotes(row["skill_evidence"], skills)
        verify_quotes(row["reference_evidence"], references)
        if status == "Mismatch":
            assert row["finding_id"] in findings and findings[row["finding_id"]]["label"] == "Incorrect claim", "Link the false definition to an Incorrect claim finding"
    if "codeowners_domain" in case["requirements"]:
        validate_routing_features(case["final_skills"], rows, findings, examples)


def validate(case, review):
    if not __debug__:
        raise RuntimeError("Run the validator with Python assertions enabled")
    assert set(case) == {"case_id", "reference_rules", "requirements", "final_skills"}, "Unexpected reviewer input fields"
    assert case["requirements"]["review_protocol"] == "skill_fidelity_v3", "Incorrect protocol"
    assert case["requirements"].get("coverage_scope") in ("instance-wide", "task-specific"), "Specify the benchmark coverage scope"
    assert review["case_id"] == case["case_id"], "Wrong case ID"
    assert review["reviewed_skill_ids"] == [s["id"] for s in case["final_skills"]], "Wrong skill IDs"
    assert review["scope"] and review["checks"], "Missing scope or rule checks"
    dimensions = review["dimensions"]
    assert [d["name"] for d in dimensions] == NAMES, "Missing dimensions"
    skills = {s["id"]: s["text"] for s in case["final_skills"]}
    references = {s["id"]: s["text"] for s in case["reference_rules"] + case["requirements"]["executor_visible_task_conventions"]}
    checks, findings, examples = {}, {}, {}
    for check in review["checks"]:
        assert check["id"] and check["id"] not in checks, "Duplicate check ID"
        checks[check["id"]] = check
        assert check["comparison"] and check["checked_scope"], "Missing comparison"
        verify_quotes(check["reference_evidence"], references)
        verify_quotes(check["skill_evidence"], skills)
        local = {}
        for example in check["examples"]:
            eid = example["id"]
            assert eid and eid not in examples, "Duplicate example ID"
            examples[eid] = example
            local[eid] = example
            assert example.get("origin", "Constructed counterexample") == "Constructed counterexample" and "input_case_ids" not in example, "Use a rule-derived example"
            if "codeowners_domain" in case["requirements"]:
                validate_example(case, example)
            assert example.get("feasibility_evidence"), "Constructed scenario requires feasibility evidence"
            verify_quotes(example["feasibility_evidence"], references)
            for field in ("facts", "feasibility_basis", "scope_basis", "rule_application", "guidance_from_skill"):
                assert example[field], "Missing example field: " + field
            assert "expected_from_rule" in example
        for finding in check["findings"]:
            fid = finding["id"]
            assert fid and fid not in findings, "Duplicate finding ID"
            findings[fid] = finding
            assert finding["label"] in NAMES and finding["reason"], "Invalid finding"
            links = finding["example_ids"]
            assert len(links) == len(set(links)) and set(links) <= local.keys(), "Invalid finding-example link"
            assert {"impact_scope", "impact_reason", "affected_test_ids"}.isdisjoint(finding), "Omit downstream task impact fields"
            if finding["label"] in ("Overgeneralization", "Unresolved conflict"):
                assert links, "Finding requires a scenario"
            if finding["label"] == "Unresolved conflict":
                clauses = finding["conflict_clauses"]
                assert len(clauses) == 2, "A conflict requires exactly two delivered skill instructions"
                verify_quotes(clauses, skills)
                assert len({c["quote"].strip() for c in clauses}) == 2, "Quote two distinct skill instructions"
                assert all(isinstance(c["action"], str) for c in clauses), "Each conflict action must be text"
                actions = {c["action"].strip().casefold() for c in clauses}
                assert len(actions) == 2 and "" not in actions, "Specify the two incompatible actions"
    validate_features(case, review, findings, examples, skills, references)
    for dim in dimensions:
        assert dim["verdict"] in VERDICTS and dim["reason"], "Invalid verdict"
        assert dim["basis_ids"] and set(dim["basis_ids"]) <= checks.keys(), (
            f"{dim['name']} basis_ids must list one or more check IDs from {list(checks)}; received {dim['basis_ids']}")
        if dim["verdict"] == "Found":
            assert any(f["label"] == dim["name"] for cid in dim["basis_ids"] for f in checks[cid]["findings"]), "Found without a matching finding"
        else:
            assert not any(f["label"] == dim["name"] for c in checks.values() for f in c["findings"]), "Finding contradicts dimension verdict"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--lite", action="store_true", help="Expect findings-only output for the same v3 input")
    args = parser.parse_args()
    check = validate
    if args.lite:
        from .lite import validate_lite
        check = validate_lite
    check(json.loads(args.case.read_bytes()), json.loads(args.review.read_bytes()))
    print("Review validated.")
