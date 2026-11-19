"""Build the approved PR01 test12. No learning trajectories or model calls."""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from pr01_xy_english.runtime.parallel_review_env.catalog import CHECKS, FAILURE_CODES, tool_schema
from .core import Session, required_checks
from .fixtures import make_case

# Fixed before inference. Each set appears once; six applicable-material faults.
SPECS = [
    ("Q01", "domestic", "direct", "none", False, "standard", "AB", "A", (), "Qinghe Digital Equipment"),
    ("Q02", "domestic", "direct", "anonymous", True, "premium", "ABF", None, ("E", "X"), "Chengchuan Facilities Services"),
    ("Q03", "domestic", "platform", "personal", False, "premium", "ABE", None, ("D",), "Qiyun Data Technologies"),
    ("Q04", "domestic", "platform", "personal", True, "standard", "ABEF", "E", (), "Yuancen Operations Services"),
    ("Q05", "overseas", "direct", "none", False, "standard", "ABC", None, ("D", "Y"), "Jihai Equipment Supply"),
    ("Q06", "overseas", "direct", "anonymous", True, "premium", "ABCF", "F", (), "Xingyuan Onsite Support"),
    ("Q07", "overseas", "direct", "personal", False, "premium", "ABCE", "C", (), "Qingyu Software Services"),
    ("Q08", "overseas", "direct", "personal", True, "standard", "ABCEF", None, ("D", "X"), "Bochuan Systems Integration"),
    ("Q09", "overseas", "platform", "none", False, "standard", "ABD", "D", (), "Songting Equipment Supply"),
    ("Q10", "overseas", "platform", "anonymous", True, "premium", "ABDF", None, ("C", "E"), "Wanglan Engineering Services"),
    ("Q11", "overseas", "platform", "personal", False, "premium", "ABDE", None, ("F", "Y"), "Yingchuan Information Technology"),
    ("Q12", "overseas", "platform", "personal", True, "standard", "ABDEF", "B", (), "Hexu Technical Support"),
]


def dump(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def file_hashes(root):
    root = Path(root)
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file() and p.name != "FILE_HASHES.json"}


def case_from_spec(spec):
    ident, region, channel, data, onsite, tier, required, fault, extras, name = spec
    profile = {"settlement_region": region, "settlement_channel": channel, "data_access": data,
               "onsite_service": onsite, "supplier_tier": tier}
    faults = ([fault] if fault else []) + list(extras)
    case = make_case(profile=profile, faults=faults, key="PR01-test12-v1-20261105/" + ident)
    supplier = name + " Ltd. (synthetic)"
    case["application"]["supplier_name"] = supplier
    subject = case["materials"][case["application"]["material_handles"]["A"]]["facts"]
    subject["applicant_name"] = supplier
    subject["credential_name"] = "Another entity (synthetic)" if fault == "A" else supplier
    if required_checks(profile) != set(required) or any(c in required for c in extras):
        raise ValueError("fixed design and backend disagree")
    return case


def reference_answer(case, required):
    """Author-only executable answer check; no history is saved."""
    s = Session(case)
    app = case["application"]["application_id"]
    entries = []
    for c in required:
        obs = s.step("inspect", {"application_id": app, "check_id": c})["observation"]
        entries.append({k: obs[k] for k in ("check_id", "finding", "evidence_id")})
    report = {"checks": entries, "decision": "approve" if all(x["finding"] == "consistent" for x in entries) else "request_changes"}
    s.step("submit_report", {"application_id": app, "report": report})
    if not s.evaluation()["task_success"]:
        raise ValueError("author reference does not solve this case")
    return report


def build(out):
    out = Path(out)
    if out.exists():
        raise FileExistsError("fresh dataset directory required")
    out.mkdir(parents=True)
    questions, answers, annotations = [], {}, {}
    design = ["# PR01 held-out test design", "", "The twelve synthetic cases cover each applicability set once. Six require approval and six require changes under the fixed policy and call budget.", "",
              "These are test fixtures. Model outputs are recorded separately from case selection.", "",
              "| ID | Settlement | Data | Onsite | Tier | Applicable checks | Applicable faults | Inapplicable faults |", "|---|---|---|---|---|---|---|---|"]
    for spec in SPECS:
        ident, region, channel, data, onsite, tier, required, fault, extras, _ = spec
        case = case_from_spec(spec)
        initial = Session(case).initial()
        initial.pop("tools")
        questions.append({"id": ident, "initial": initial})
        dump(out / "private/cases" / (ident + ".json"), case)
        answers[ident] = reference_answer(case, required)
        annotations[ident] = {"required_checks": list(required), "applicable_material_fault": fault,
                              "irrelevant_material_faults": list(extras), "max_points": len(required),
                              "expected_decision": "request_changes" if fault else "approve"}
        design.append(f"| {ident} | {region}/{channel} | {data} | {onsite} | {tier} | {required} | {fault or 'None'} | {','.join(extras) or 'None'} |")
    (out / "public/test").mkdir(parents=True)
    (out / "public/test/questions.jsonl").write_bytes("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions).encode("utf-8"))
    dump(out / "public/tools.json", tool_schema())
    dump(out / "private/answers.json", answers)
    dump(out / "private/annotations.json", annotations)
    dump(out / "private/fixed_specs.json", SPECS)
    (out / "DESIGN.md").write_bytes(("\n".join(design) + "\n").encode("utf-8"))
    dump(out / "manifest.json", {"environment": "PR01_v1", "dataset": "PR01_test12_v1", "cases": 12,
                                  "tool_call_budget": 6, "reward_scheme": "first_applicable_check_one_point_v1",
                                  "unique_required_sets": 12, "approve_cases": 6, "request_changes_cases": 6,
                                  "learning_trajectories": 0, "source": "deterministic_author_construction",
                                  "test_feedback_to_model": False, "selected_using_model_scores": False,
                                  "generalization_claim": "new applications and materials; condition combinations may overlap future learning cases"})
    dump(out / "FILE_HASHES.json", file_hashes(out))
    return out


def audit_dataset(data):
    data = Path(data)
    if file_hashes(data) != json.loads((data / "FILE_HASHES.json").read_bytes()):
        raise ValueError("dataset bytes changed")
    rows = [json.loads(x) for x in (data / "public/test/questions.jsonl").read_bytes().splitlines()]
    answers = json.loads((data / "private/answers.json").read_bytes())
    notes = json.loads((data / "private/annotations.json").read_bytes())
    assert len(rows) == 12 and len({q["id"] for q in rows}) == 12
    identifiers, materials, sets, faults = set(), set(), set(), []
    for row, spec in zip(rows, SPECS):
        ident = row["id"]
        assert ident == spec[0]
        case = json.loads((data / "private/cases" / (ident + ".json")).read_bytes())
        assert case == case_from_spec(spec)
        public = Session(case).initial()
        public.pop("tools")
        assert public == row["initial"] and "feedback_contract" not in public
        profile = case["application"]["profile"]
        # Independent membership definition; does not use required_checks().
        mask = {"A": True, "B": True, "C": (profile["settlement_region"], profile["settlement_channel"]) == ("overseas", "direct"),
                "D": (profile["settlement_region"], profile["settlement_channel"]) == ("overseas", "platform"),
                "E": profile["data_access"] == "personal", "F": profile["onsite_service"] is True}
        required = {c for c, flag in mask.items() if flag}
        assert required == set(notes[ident]["required_checks"])
        assert reference_answer(case, sorted(required)) == answers[ident]
        assert set(case["application"]["material_handles"]) == set(CHECKS)
        app = case["application"]["application_id"]
        assert app not in identifiers
        identifiers.add(app)
        handles = set(case["application"]["material_handles"].values())
        assert materials.isdisjoint(handles)
        materials.update(handles)
        sets.add(tuple(sorted(required)))
        fault = notes[ident]["applicable_material_fault"]
        if fault:
            faults.append(fault)
            assert fault in required
        for c in CHECKS:
            s = Session(case, training=True)
            event = s.step("inspect", {"application_id": app, "check_id": c})
            assert event["reward"] == int(c in required)
            expected_finding = FAILURE_CODES[c] if c == fault or c in notes[ident]["irrelevant_material_faults"] else "consistent"
            assert event["observation"]["finding"] == expected_finding
    assert len(sets) == 12 and sorted(faults) == list("ABCDEF")
    assert sum(a["decision"] == "approve" for a in answers.values()) == 6
    return {"passed": True, "cases": 12, "unique_required_sets": 12, "approve_cases": 6,
            "request_changes_cases": 6, "individual_reward_checks": 96, "independent_applicability_check": True,
            "hashes_verified": len(file_hashes(data)), "model_calls": 0, "learning_trajectories": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--audit", type=Path)
    args = parser.parse_args()
    if bool(args.out) == bool(args.audit):
        parser.error("specify exactly one of --out / --audit")
    path = build(args.out) if args.out else args.audit
    print(json.dumps(audit_dataset(path)))


if __name__ == "__main__":
    main()
