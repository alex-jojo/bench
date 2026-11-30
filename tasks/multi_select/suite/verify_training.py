"""Verify the shipped interactive training histories and identify each catalog rule on CPU."""
from itertools import combinations, product
import json

from gift_box_env.verify import verify as verify_gift
from meeting_room_env.history import verify_history
from onboarding_letter_env.verify import verify as verify_letter
from parallel_review_env.core import PROFILE_FIELDS
from parallel_review_env.suite import PolicySession, required_checks
from parallel_review_env.training import training_event

from . import DATA, INSTANCES, histories, profile_for_record
from .training_design import record_label


def supplier_rules(instance, rows):
    domains = PROFILE_FIELDS
    profiles = list(product(*domains.values()))
    candidates = set()
    for i, j in combinations(range(len(domains)), 2):
        pairs = sorted({(p[i], p[j]) for p in profiles})
        for mask in range(1 << len(pairs)):
            candidates.add(tuple(bool(mask & (1 << pairs.index((p[i], p[j])))) for p in profiles))
    evidence = {check: {} for check in "ABCDEF"}
    for row in rows:
        opening = row["initial"]["application"]["profile"]
        index = profiles.index(tuple(opening[k] for k in domains))
        seen = set()
        for step in row["steps"]:
            act, receipt = step["action"], step["observation"]
            if act["tool"] == "inspect" and receipt["observation"]["ok"]:
                check = act["arguments"]["check_id"]
                if check not in seen:
                    value = bool(receipt["reward"])
                    record_label(evidence[check], index, value)
                seen.add(check)
        if row["outcome"]["task_success"]:
            reported = {r["check_id"] for r in row["steps"][-1]["action"]["arguments"]["report"]["checks"]}
            for check in evidence:
                record_label(evidence[check], index, check in reported)

    recovered = {}
    for check, labels in evidence.items():
        fits = [rule for rule in candidates if all(rule[n] == value for n, value in labels.items())]
        if len(fits) != 1:
            raise ValueError(f"{instance}/{check} has {len(fits)} compatible applicability rules")
        recovered[check] = fits[0]
    private = DATA["PR"] / instance / "private"
    policy = json.loads((private / "policy.json").read_bytes())
    for i, profile in enumerate(profiles):
        assert {k for k, rule in recovered.items() if rule[i]} == set(required_checks(dict(zip(domains, profile)), policy))
    assert {row["task_id"] for row in rows} == {f"T{i:02}" for i in range(1, 21)}
    for row in rows:
        case = json.loads((private / "training_cases" / (row["task_id"] + ".json")).read_bytes())
        assert row["initial"]["application"] == case["application"]
        session = PolicySession(case, policy, training=True, budget=row["initial"]["tool_call_budget"])
        for step in row["steps"]:
            event = session.step(**step["action"])
            assert event["observation"]["ok"] and training_event(event) == step["observation"]
        grade = session.evaluation()
        assert row["outcome"] == {"task_success": grade["task_success"], "termination_reason": "submitted"}
        assert grade["termination_reason"] == "submitted"


def verify():
    report = {}
    for instance in INSTANCES:
        rows = histories(instance)
        family = instance[:2]
        profiles = {frozenset(profile_for_record(family, row).items()) for row in rows}
        tests = (DATA[family] / instance / "public/test/questions.jsonl").read_bytes().splitlines()
        held_out = {frozenset(profile_for_record(family, json.loads(line)).items()) for line in tests}
        if len(profiles) != 20 or profiles & held_out:
            raise ValueError(f"{instance} must have twenty distinct training profiles disjoint from the test set")
        lengths = [len(row["steps"]) for row in rows]
        successes = sum(row.get("outcome", row)["task_success"] for row in rows)
        if len(set(r["id"] for r in rows)) != 20 or successes != 10 or not 4 <= min(lengths) <= max(lengths) <= 8:
            raise ValueError(f"Invalid training set for {instance}")
        if family == "GB":
            verify_gift(DATA[family] / instance)
        elif family == "MR":
            verify_history(instance)
        elif family == "OL":
            verify_letter(instance)
        else:
            supplier_rules(instance, rows)
        report[instance] = {"distinct_training_questions": len(profiles),
                            "success": successes, "failure": len(rows) - successes,
                            "minimum_steps": min(lengths), "maximum_steps": max(lengths)}
    return report


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
