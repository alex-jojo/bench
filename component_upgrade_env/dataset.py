"""Build and validate CU01 fixtures and model-free training replays."""
import itertools
import json
from pathlib import Path

from skill_experiments.induction_prompts import induction_system

from .core import (CALL_LIMIT, COMMON_INSTRUCTIONS, FEATURES, PUBLIC_RELEASES, REQUIRES,
                   SYSTEM, TOOLS, Episode, feasible_states, messages, optimal, permitted,
                   probe, public_order, rank, rule_card)
from .fixtures import CASES, FEWEST, HIGHEST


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
                    "scope": "One allowed-release membership flip on fixed CU01 edges and available releases. "
                             "Inference of an arbitrary topology or multi-edge changes is outside this check."}


def training():
    witnesses, certificate = probe_design()
    assert len(witnesses) <= 40
    valid = feasible_states()
    failed = [state for state in witnesses if not all(probe(state).values())]
    extra = [state for state in witnesses if state not in failed[:20]]
    records = []
    for i in range(20):
        # Training work orders have distinct IDs and maintenance objectives. No
        # test question, test answer or test score is consulted during selection.
        starting = dict(witnesses[i % len(witnesses)])
        if i >= len(witnesses):
            starting["Screen"] = 3 - starting["Screen"]
        goal = valid[i % len(valid)]
        target = ("Runtime", "Text", "Screen", "Font", "Layout")[i % 5]
        case = {"work_order_id": f"CU01-R{i+1:02}", "request": "Qualify the maintenance snapshot for the requested component release.",
                "installed": starting, "required": {target: goal[target]}, "pinned": [],
                "objective": FEWEST if i % 3 else HIGHEST}
        ep = Episode(case)
        steps = []
        def act(name, state):
            obj = command(case, name, patch(starting, state))
            steps.append({"action": obj["action"], "observation": ep.step(json.dumps(obj))})
        # Cover the witness probes while demonstrating both possible check outcomes.
        act("check_upgrade", failed[i % len(failed)])
        solutions = optimal(case)
        proposal = solutions[0]
        if i % 2:
            proposal = next((p for p in extra if p not in solutions), failed[(i+1) % len(failed)])
        if proposal in extra:
            extra.remove(proposal)
        act("check_upgrade", proposal)
        checks = steps[-1]["observation"]["feature_checks"]
        if all(checks.values()):
            act("submit_upgrade", proposal)
        assert ep.done and ep.grade["success"] == (i % 2 == 0)
        records.append({"id": case["work_order_id"], "source": "scripted_cpu_replay", "initial": case,
                        "steps": steps, "outcome": {"task_success": ep.grade["success"],
                                                  "feature_checks": checks}})
    assert not extra
    return records, certificate


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def public_trajectory(record):
    return {
        "id": record["id"],
        "source": record["source"],
        "initial": public_order(record["initial"]),
        "steps": [{"step": i, "action": step["action"], "observation": step["observation"]}
                  for i, step in enumerate(record["steps"], 1)],
        "outcome": record["outcome"],
    }


def induction_messages(trajectories):
    public = ("Infer release compatibility and installation acceptance conditions. Preserve release alternatives, "
              "shared dependencies and the scope of each objective.")
    body = {"shared": {"tools": TOOLS, "common_instructions": COMMON_INSTRUCTIONS},
            "trajectories": trajectories}
    system = induction_system(public, single=len(trajectories) == 1,
                              citation="Cite observed steps without copying work-order IDs.")
    return [{"role": "system", "content": system},
            {"role": "user", "content": json.dumps(body, separators=(",", ":"))}]


def verify():
    assert len(CASES) == len({c["work_order_id"] for c in CASES}) == 12
    # Independent feature execution must agree with declarative edge checking on
    # every installation, including plans that only break the shared print path.
    all_states = list(installations())
    working = [s for s in all_states if all(probe(s).values())]
    assert working == feasible_states()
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
        assert list(body) == ["work_order_id", "title", "target", "required_output", "starting_stock",
                              "resources", "remaining_calls", "submission_tool", "tools"]
        goal = body["required_output"]
        assert goal["required_releases"] == case["required"] and goal["objective"] == case["objective"]
        assert goal["pinned_releases"] == {k: case["installed"][k] for k in case["pinned"]}
        assert body["starting_stock"] == case["installed"] and set(goal["working_features"]) == set(FEATURES)
        skill_body = json.loads(messages(case, "skill", "Example skill")[1]["content"])
        assert skill_body.pop("reference_context") == {"kind": "skill", "content": "Example skill"}
        assert skill_body == body
    assert json.loads(rule_card())["compatibility"] == json.loads(json.dumps(REQUIRES))
    for left,right in zip(CASES[::2],CASES[1::2]):
        assert left["installed"] == right["installed"]
        assert sum(left[k] != right[k] for k in ("required","pinned","objective")) == 1
        assert not any(s in optimal(right) for s in optimal(left))
    records, certificate = training()
    trajectories = [public_trajectory(r) for r in records]
    induction = json.loads(induction_messages(trajectories)[1]["content"])
    assert induction == {"shared": {"tools": TOOLS, "common_instructions": COMMON_INSTRUCTIONS},
                         "trajectories": trajectories}
    assert len(trajectories) == 20 and sum(r["outcome"]["task_success"] for r in trajectories) == 10
    assert {r["id"] for r in trajectories}.isdisjoint(answers)
    for record in records:
        ep = Episode(record["initial"])
        for step in record["steps"]:
            assert ep.step(json.dumps({"action": step["action"]})) == step["observation"]
        assert ep.done and ep.grade["success"] == record["outcome"]["task_success"]
    probes = [(r["initial"]["installed"] | step["action"]["arguments"]["changes"], step["observation"]["feature_checks"])
              for r in records for step in r["steps"] if step["action"]["name"] == "check_upgrade"]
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
    for _ in range(CALL_LIMIT - 1):
        assert "invalid_action" in ep.step("[]")
    assert ep.done and ep.remaining == 1 and ep.grade["reason"] == "no_passing_check"
    case = CASES[0]
    changes = answers[case["work_order_id"]][0]
    submit = json.dumps(command(case, "submit_upgrade", changes))
    check = json.dumps(command(case, "check_upgrade", changes))
    ep = Episode(case)
    assert "invalid_action" in ep.step(submit)
    assert all(ep.step(check)["feature_checks"].values())
    assert ep.step(submit)["submission_received"] and ep.grade["success"]
    ep = Episode(case)
    ep.step(check)
    assert "invalid_action" in ep.step(json.dumps(command(case, "submit_upgrade", {})))
    assert "invalid_action" in ep.step(check) and ep.done and not ep.grade["submitted"]
    for invalid in (json.dumps({"thought": "", **json.loads(check)}), "```json\n" + check + "\n```"):
        assert "invalid_action" in Episode(case).step(invalid)
    return answers, records, dict(certificate, installation_count=len(all_states), working_installations=len(working),
                                  paired_tests=6, test_orders=12, training_replays=20, oracle_pass=12)


def build(out):
    out = Path(out)
    answers, records, certificate = verify()
    out.mkdir(parents=True, exist_ok=False)
    dump(out / "public/questions.json", [public_order(case) for case in CASES])
    dump(out / "public/interface.json", {"system": SYSTEM, "tools": TOOLS,
                                         "available_releases": PUBLIC_RELEASES, "call_budget": CALL_LIMIT})
    path = out / "public/training.jsonl"
    path.write_text("".join(json.dumps(public_trajectory(r)) + "\n" for r in records), encoding="utf-8")
    dump(out / "private/mechanism.json", REQUIRES)
    dump(out / "private/answer_key.json", answers)
    dump(out / "private/verification.json", certificate)
    (out / "private/given_rules.txt").write_text(rule_card()+"\n", encoding="utf-8")
    return certificate
