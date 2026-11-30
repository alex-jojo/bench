"""Build and validate CU01S fixtures and model-free training replays."""
from io import BytesIO
import itertools
import json
import re
from pathlib import Path
from zipfile import ZipFile

from .core import (CALL_LIMIT, TRAINING_CALL_LIMIT, FEATURES, PUBLIC_RELEASES, REQUIRES, Episode, feasible_states,
                   messages, optimal, permitted, probe, public_interface, rank, rule_card)
from .fixtures import CASES, FEWEST, HIGHEST
from .trajectory_checks import export_behavior, release_planner


def patch(base, target):
    return {k: v for k, v in target.items() if v != base[k]}


def command(case, name, changes):
    return {"action": {"name": name, "arguments": {"work_order_id": case["work_order_id"], "changes": changes}}}


def installations():
    for vector in itertools.product(*PUBLIC_RELEASES.values()):
        yield dict(zip(PUBLIC_RELEASES, vector))


def probe_design():
    """Distinguish single compatibility-bit changes on the declared, fixed topology.

    A bit flip changes a feature's output iff it lies on its path and every
    other edge on that path currently accepts the installed release.
    """
    paths = {}
    for feature in FEATURES:
        chain = []
        parent = feature
        while REQUIRES[parent][min(REQUIRES[parent])]:
            child, = REQUIRES[parent][min(REQUIRES[parent])]
            assert all(set(req) == {child} for req in REQUIRES[parent].values())
            chain.append((parent, child))
            parent = child
        paths[feature] = chain
    universe = {(p, v, c, x) for p, versions in REQUIRES.items() for v, req in versions.items()
                for c in req for x in PUBLIC_RELEASES[c]}
    candidates = []
    for plan in installations():
        witnesses = set()
        for chain in paths.values():
            bits = [(p, plan[p], c, plan[c]) for p, c in chain]
            failed = [bit for bit in bits if bit[3] not in REQUIRES[bit[0]][bit[1]][bit[2]]]
            if len(failed) == 1:
                witnesses.add(failed[0])
            elif not failed:
                witnesses.update(bits)
        if witnesses:
            candidates.append((plan, witnesses))
    remaining = set.union(*(e for _, e in candidates))
    observable_count = len(remaining)
    chosen = []
    while remaining:
        plan, evidence = max(candidates, key=lambda item: len(remaining & item[1]))
        chosen.append(plan)
        remaining -= evidence
    return chosen, {"candidate_single_bit_flips": len(universe),
                    "observable_by_feature_checks": observable_count, "distinct_witness_probes": len(chosen),
                    "scope": "Single-bit mutation coverage on fixed CU01S edges. The public-receipt verifier separately "
                             "recovers the chain and complete compatibility table."}


def training():
    witnesses, certificate = probe_design()
    assert len(witnesses) <= 40
    valid = feasible_states()
    records = []
    for i in range(20):
        # Training work orders have distinct IDs and maintenance objectives. No
        # test question, test answer or test score is consulted during selection.
        starting = dict(witnesses[i % len(witnesses)])
        if i >= len(witnesses):
            starting["Runtime"] = 3 - starting["Runtime"]
        goal = valid[i % len(valid)]
        target = ("Runtime", "Text", "PDF", "Font", "Layout")[i % 5]
        case = {"work_order_id": f"CU01S-R{i+1:02}", "request": "Qualify the maintenance snapshot for the requested component release.",
                "installed": starting, "required": {target: goal[target]}, "pinned": [], "call_budget": TRAINING_CALL_LIMIT, "diagnose_failed_checks": True,
                "objective": FEWEST if i % 3 else HIGHEST}
        ep = Episode(case)
        steps = []
        def act(name, state):
            obj = command(case, name, patch(starting, state))
            steps.append({"action": obj["action"], "observation": ep.step(json.dumps(obj))})
        # Include every compatibility witness, then compare distinct installations.
        # The rotating working configurations cover every successful release combination.
        checks = witnesses[i::20]
        for state in [goal, *valid, *witnesses[i % len(witnesses):], *witnesses]:
            if len(checks) >= 3 + i % 5:
                break
            if state not in checks:
                checks.append(state)
        for state in checks:
            act("check_upgrade", state)
        good = optimal(case)[0]
        submission = dict(good)
        if i % 2:
            # Mutate one component of a proven working plan, with an observable failure.
            bad = [good | {k: v} for k, versions in PUBLIC_RELEASES.items() for v in versions
                   if v != good[k] and not all(probe(good | {k: v}).values())]
            submission = bad[(i // 2) % len(bad)]
        act("submit_upgrade", submission)
        assert ep.done and ep.grade["success"] == (i % 2 == 0)
        records.append({"id": case["work_order_id"], "source": "scripted_cpu_replay", "initial": case,
                        "steps": steps, "outcome": {"task_success": ep.grade["success"],
                                                  "feature_checks": ep.grade["feature_checks"]}})
    return records, certificate


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def verify():
    assert len(CASES) == len({c["work_order_id"] for c in CASES}) == 12
    from component_upgrade_env.core import REQUIRES as full_graph
    chain = ("Export", "PDF", "Layout", "Text", "Font", "Glyph", "Runtime")
    assert FEATURES == ("Export",) and tuple(REQUIRES) == chain
    assert REQUIRES == {name: full_graph[name] for name in chain}
    for src, dst in zip(chain, chain[1:]):
        assert all(set(children) == {dst} for children in REQUIRES[src].values())
    # Compare the executable export fixture with the declarative oracle on every installation.
    all_states = list(installations())
    working = [s for s in all_states if all(probe(s).values())]
    assert working == feasible_states()
    # Check the actor-facing compatibility table against the executable export test.
    rows = {}
    for line in rule_card().splitlines()[1:]:
        match = re.fullmatch(r"(\w+)=(\d+) (?:has no dependencies|requires (.+) only)\.", line)
        assert match, line
        component, release, choices = match.groups()
        key = f"{component} v{release}"
        assert key not in rows
        rows[key] = {}
        if choices:
            for choice in choices.split(" or "):
                dependency, version = choice.split("=")
                rows[key].setdefault(dependency, []).append(int(version))
        assert rows[key] == REQUIRES[component][int(release)]
    assert set(rows) == {f"{name} v{version}" for name, versions in PUBLIC_RELEASES.items() for version in versions}
    for state in all_states:
        compatible = all(
            state[dependency] in allowed
            for component, version in state.items()
            for dependency, allowed in rows[f"{component} v{version}"].items()
        )
        assert compatible == probe(state)["Export"]
    answers = {}
    for case in CASES:
        assert set(case["installed"]) == set(PUBLIC_RELEASES)
        for k,v in case["installed"].items():
            assert v in PUBLIC_RELEASES[k]
        solutions = optimal(case)
        accepted = [s for s in working if permitted(case,s) and rank(case,s) == rank(case,solutions[0])]
        assert accepted == solutions
        answers[case["work_order_id"]] = [patch(case["installed"], s) for s in solutions]
        for changes in answers[case["work_order_id"]]:
            ep = Episode(case)
            obs = ep.step(json.dumps(command(case, "check_upgrade", changes)))
            assert all(obs["feature_checks"].values()) and not ep.done
            ep.step(json.dumps(command(case, "submit_upgrade", changes)))
            assert ep.done and ep.grade["success"]
        direct, supplied = (messages(case, mode) for mode in ("direct","given_rules"))
        body = json.loads(supplied[1]["content"])
        assert body.pop("reference_context") == {"kind": "rules", "content": rule_card()}
        assert direct[0] == supplied[0] and body == json.loads(direct[1]["content"])
        assert body["target"] == case["request"] and body["remaining_calls"] == CALL_LIMIT
        assert body["submission_tool"] == "submit_upgrade"
        assert {tool["function"]["name"] for tool in body["tools"]} == {"check_upgrade", "submit_upgrade"}
    for left,right in zip(CASES[::2],CASES[1::2]):
        assert left["installed"] == right["installed"]
        assert sum(left[k] != right[k] for k in ("required","pinned","objective")) == 1
        assert not any(s in optimal(right) for s in optimal(left))
    records, certificate = training()
    for record in records:
        assert 4 <= len(record["steps"]) <= 8
        ep = Episode(record["initial"])
        for step in record["steps"]:
            assert ep.step(json.dumps({"action": step["action"]})) == step["observation"]
        assert ep.done and ep.grade["success"] == record["outcome"]["task_success"]
    probes = [(r["initial"]["installed"] | step["action"]["arguments"]["changes"], step["observation"]["feature_checks"])
              for r in records for step in r["steps"] if step["action"]["name"] == "check_upgrade"]
    public = [(json.loads(messages(r["initial"], "direct")[1]["content"]),
               [(step["action"], step["observation"]) for step in r["steps"]]) for r in records]
    certificate.update(export_behavior(public))
    plan = release_planner(public)
    for case in CASES:
        opening = json.loads(messages(case, "direct")[1]["content"])
        ep = Episode(case)
        for action in plan(opening):
            ep.step(json.dumps({"action": action}))
        assert ep.done and ep.grade["success"], case["work_order_id"]
    detected = 0
    for releases in REQUIRES.values():
        for contract in releases.values():
            for child, original in list(contract.items()):
                for v in PUBLIC_RELEASES[child]:
                    contract[child] = sorted(set(original) ^ {v})
                    try:
                        detected += any(probe(s) != expected for s,expected in probes)
                    finally:
                        contract[child] = original
    assert detected == certificate["candidate_single_bit_flips"]
    certificate["single_bit_mutants_detected_by_recorded_training_probes"] = detected
    ep = Episode(CASES[0])
    for _ in range(CALL_LIMIT):
        assert "invalid_action" in ep.step("[]")
    assert ep.done and not ep.grade["success"]
    return answers, records, dict(certificate, installation_count=len(all_states), working_installations=len(working),
                                  paired_tests=6, test_orders=12, training_replays=20, oracle_pass=12)


def build(out):
    out = Path(out)
    answers, records, certificate = verify()
    out.mkdir(parents=True, exist_ok=False)
    dump(out / "public/questions.json", CASES)
    dump(out / "public/interface.json", public_interface())
    path = out / "public/training.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    dump(out / "private/mechanism.json", REQUIRES)
    dump(out / "private/answer_key.json", answers)
    dump(out / "private/verification.json", certificate)
    (out / "private/given_rules.txt").write_text(rule_card()+"\n", encoding="utf-8")
    (out / "native_training.zip").write_bytes(native_training(records))
    return certificate



def native_training(records):
    from dependency_trajectories.native import emit_case, write

    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for record in records:
            case = record["initial"]
            actions = [step["action"] for step in record["steps"]]
            emit_case(archive, "export_only", "CU01S", record["id"], Episode(case),
                      messages(case, "direct"), actions)
        write(archive, "manifest.json", {"instances": ["CU01S"], "source": "scripted_cpu_replay",
              "model_calls": 0, "model_reasoning_present": False, "histories_per_instance": 20,
              "condition": "scripted_direct"})
    return buffer.getvalue()
