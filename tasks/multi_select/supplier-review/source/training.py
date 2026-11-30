"""Build one native, scored review for each of twenty distinct supplier profiles."""
from copy import deepcopy
from itertools import product
import json
from random import Random

from .catalog import CHECKS
from .core import PROFILE_FIELDS, inspect_material
from .review_prompts import historical_instructions
from .suite import PolicySession, required_checks


def training_event(event):
    # Keep only the retrospective unit reward alongside the ordinary tool receipt.
    return {k: v for k, v in event.items()
            if k not in ("max_points", "cumulative_reward", "progress", "task_success")}


def replay(case, policy, initial, inspect, reported, success, record_id, task_id):
    session = PolicySession(case, policy, budget=initial["tool_call_budget"], training=True)
    steps, entries = [], []

    def step(tool, **arguments):
        args = {"application_id": case["application"]["application_id"], **arguments}
        receipt = training_event(session.step(tool, args))
        steps.append({"action": {"tool": tool, "arguments": args}, "observation": receipt})
        return receipt["observation"]

    for check in inspect:
        receipt = step("inspect", check_id=check)
        if check in reported:
            entries.append({k: receipt[k] for k in ("check_id", "finding", "evidence_id")})
    decision = "approve" if all(e["finding"] == "consistent" for e in entries) else "request_changes"
    step("submit_report", report={"checks": entries, "decision": decision})
    grade = session.evaluation()
    assert grade["task_success"] == success and 4 <= len(steps) <= 8
    outcome = {k: grade[k] for k in ("task_success", "termination_reason")}
    return {"id": record_id, "task_id": task_id, "source": "synthetic_script_environment_replay",
            "initial": initial, "steps": steps, "outcome": outcome}


def build_training(root):
    rng = Random(19000 + int(root.name[2:]))
    policy = json.loads((root / "private/policy.json").read_bytes())
    directory = root / "private/training_cases"
    cases = [json.loads((directory / f"T{i:02d}.json").read_bytes()) for i in range(1, 11)]
    questions = list(map(json.loads, (root / "public/test/questions.jsonl").read_bytes().splitlines()))
    public_instructions = historical_instructions(questions)
    openings = [q["initial"]["application"] for q in questions] + [c["application"] for c in cases]
    used = {tuple(app["profile"][key] for key in PROFILE_FIELDS) for app in openings}
    available = [p for p in product(*PROFILE_FIELDS.values()) if p not in used]
    for i, profile in enumerate(rng.sample(available, 10)):
        case = deepcopy(cases[i])
        case["application"]["profile"] = dict(zip(PROFILE_FIELDS, profile))
        cases.append(case)

    # Keep five approvals and five correctly requested changes among the successes.
    by_defect = {False: [], True: []}
    targets = []
    for i, case in enumerate(cases):
        app = case["application"]
        target = required_checks(app["profile"], policy)
        targets.append(target)
        has_defect = any(inspect_material(k, case["materials"][app["material_handles"][k]]["facts"])
                         != "consistent" for k in target)
        by_defect[has_defect].append(i)
    successes = set(rng.sample(by_defect[False], 5) + rng.sample(by_defect[True], 5))
    omissions = set(rng.sample(sorted(set(range(20)) - successes), 6))
    order = list(range(20))
    rng.shuffle(order)
    records = []
    for number, i in enumerate(order, 1):
        case, target = cases[i], targets[i]
        app = case["application"]
        reported = target.copy()
        if i in omissions:
            reported.remove(rng.choice(sorted(target)))
        elif i not in successes:
            reported.add(rng.choice(sorted(CHECKS.keys() - target)))
        # The original ten profiles distinguish every check. On a failed report,
        # inspecting all six still supplies the complete first-inspection labels.
        inspect = list(CHECKS) if i < 10 and i not in successes else sorted(reported)
        if len(inspect) < 3:
            inspect.extend(rng.sample(sorted(CHECKS.keys() - set(inspect)), 3 - len(inspect)))
        rng.shuffle(inspect)
        initial = {**public_instructions, "application": app}
        records.append(replay(case, policy, initial, inspect, reported, i in successes,
                              f"R{number:02d}", f"T{i+1:02d}"))
    for i, case in enumerate(cases[10:], 11):
        (directory / f"T{i:02d}.json").write_bytes((json.dumps(case, indent=2) + "\n").encode())
    path = root / "public/training/trajectories.jsonl"
    path.write_bytes("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records).encode())


if __name__ == "__main__":
    from multi_select import DATA
    for i in range(1, 13):
        build_training(DATA["PR"] / f"PR{i:02d}")
