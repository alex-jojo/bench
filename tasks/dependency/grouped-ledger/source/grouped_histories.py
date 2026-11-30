"""Build and replay the workshop-format public training histories for grouped ledger v10."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from .core import command
from .grouped import GroupedOrder, GroupedSuite, public_order
from .grouped_ledger import DATA
from .verify_grouped_orders import physical_plans, require
from .verify_grouped_histories import PublicLedger, inventory


RELEASE = DATA.parent / "grouped_training_v10"
SOURCE = "actual_configurable_CPU_backend_reference_execution"


def training_batch(suite, number):
    """Use a separate practice quarter and account catalog for this batch."""
    batch = f"practice-{number:02}"
    catalog = [(f"Q{number:02}{i}", f"8{number:02}{i}", line)
               for i, line in enumerate(("Returns", "Revenue", "Revenue"), 1)]
    roster = {token: code for token, code, _ in catalog}
    lines = {code: line for _, code, line in catalog}
    returns, sales, service = roster.values()
    rows = [["2026-03", "Harbor", returns, -number], ["2026-03", "Harbor", sales, 53],
            ["2026-03", "Harbor", service, 53], ["2026-04", "Ridge", sales, 17 + number]]
    suite.exports[batch] = {"postings": rows,
                            "code_keyed": {"roster": roster, "lines_by_code": lines},
                            "token_keyed": {"roster": list(roster),
                                            "records_by_token": {t: [c, l] for t, c, l in catalog}}}
    suite.key[batch] = {"raw_postings": rows, "account_dictionary": lines, "source_codes_by_token": roster}


def scenarios(suite, world):
    config = suite.configs[world]
    outer, middle, inner = ("expand_" + dim for dim, in config["layers"])
    first, second = "index_accounts", "load_dictionary"
    if config["dictionary"] == "token_keyed":
        first, second = second, first
    mapping, totals, publish = "map_lines", "aggregate", "publish"
    expanded = (outer, middle, inner)
    catalog = (first, second)
    # Each tuple specifies the supplier handoff, requested output and attempted actions.
    return [
        ((), outer, [outer, publish]),
        ((first,), middle, [outer, middle, publish]),
        ((), inner, [*expanded, publish]),
        ((first,), second, [second, publish]),
        ((outer, middle, first), mapping, [second, inner, mapping, publish]),
        (expanded, mapping, [first, second, mapping, publish]),
        ((*expanded, first), totals, [second, mapping, totals, publish]),
        (catalog, "source_rows", [*expanded, publish]),
        ((outer, middle), first, [inner, first, publish]),
        ((outer, first), mapping, [middle, second, inner, mapping, publish]),
        ((), middle, [*catalog, middle]),
        ((outer,), second, [middle, inner, second]),
        ((first,), inner, [outer, inner]),
        ((first,), "source_rows", [outer, first]),
        ((outer, middle, first), totals, [second, mapping]),
        ((outer, middle), totals, [inner, first, mapping]),
        ((*expanded, first), mapping, [second, totals]),
        (catalog, inner, [outer, middle, publish]),
        ((outer, middle), second, [inner, publish]),
        ((outer, first), "source_rows", [second, middle, inner, mapping, totals, publish]),
    ]


def case_from_initial(initial, number):
    stock = inventory(initial)
    batch_number = (number - 1) % 10 + 1
    return {"id": f"H{number:02}", "supplied": sorted(stock - {"source_rows", "base_worksheet"}),
            "required_output": initial["required_output"], "batch": f"practice-{batch_number:02}",
            "work_units": initial["resources"]["work_units"]}


def execute(suite, world, initial, number, names):
    ep = GroupedOrder(suite, world, initial, case_from_initial(initial, number))
    require(set(ep._available_outputs()) == inventory(initial), "Unreplayable training receipt")
    steps = []
    for turn, name in enumerate(names, 1):
        event = ep.step(json.dumps(command(name, initial["work_order_id"])))
        steps.append({"step": turn, "action": event["call"], "observation": event["observation"],
                      "reward": event["backend_transition_author_only"]["reward"]})
    grade = ep.grade()
    # Workshop's public terminal schema omits the simulator's private failure diagnosis.
    terminal = {k: v for k, v in grade.items() if k not in (
        "terminal_cause", "work_units_spent", "initial_spent_operations", "episode_completed_operations")}
    return {"id": f"R{number:02}", "synthetic": True, "source": SOURCE, "model_calls": 0,
            "contains_model_reasoning": False, "initial": initial, "steps": steps, "terminal": terminal}


def build(suite, world):
    tools = suite.public["tools"]
    records = []
    cases = scenarios(suite, world)
    for i, (supplied, goal, actions) in enumerate(cases):
        target = tools[goal]["produces"] if goal in tools else goal
        case = {"id": f"H{i+1:02}", "required_output": target, "work_units": 7,
                "supplied": [tools[k]["produces"] for k in supplied]}
        initial = public_order(case)["initial"]
        initial["work_order_id"] = f"ledger-{world.lower()}-training-{i+1:02}"
        initial["listed_tool_order"] = list(tools)
        names = list(actions)
        if len(names) <= 3:
            names.insert(0, "inspect")
        if len(names) == 3:
            names.insert(2, "inspect")
        require(4 <= len(names) <= 8, f"Invalid training length for {world}/{i+1}")
        records.append(execute(suite, world, initial, i+1, names))
    return records


def competing_instance_witness(suite, other, records):
    """Use only blank-stock probes, so the same starting material is possible in all instances."""
    for number, record in enumerate(records, 1):
        initial = record["initial"]
        if inventory(initial) != {"base_worksheet"}:
            continue
        ep = GroupedOrder(suite, other, initial, case_from_initial(initial, number))
        for step in record["steps"]:
            actual = ep.step(json.dumps({"action": step["action"]}))["observation"]
            expected = step["observation"]
            if actual != expected:
                return {"history": record["id"], "step": step["step"], "action": step["action"]["name"],
                        "observed_status": expected["operation"]["status"],
                        "alternative_status": actual["operation"]["status"]}
    raise ValueError(f"Blank-stock evidence does not rule out {other}")


def audit_world(suite, world, records, held_out, tools):
    ids = [f"R{i:02}" for i in range(1, 21)]
    require([r["id"] for r in records] == ids, f"Unexpected training IDs in {world}")
    successes = sum(r["terminal"]["task_success"] for r in records)
    require(successes == 10, f"Unbalanced outcomes in {world}")
    seen = set()
    for n, record in enumerate(records, 1):
        initial = record["initial"]
        signature = (frozenset(inventory(initial)), initial["required_output"])
        require(signature not in seen, f"Repeated training stock and goal in {world}")
        seen.add(signature)
        require(signature not in held_out, f"Reused held-out inventory and goal in {world}")
        require(initial["listed_tool_order"] == list(suite.public["tools"]), "Tool list differs from test")
        require(initial["work_order_id"] == f"ledger-{world.lower()}-training-{n:02}", "Invalid training order ID")
        require(set(initial) == set(suite.questions(world)[0]["initial"]) | {"listed_tool_order"},
                "Unexpected field in public training order")
        case = case_from_initial(initial, n)
        expected = public_order(case)["initial"]
        require(all(initial[k] == v for k, v in expected.items() if k != "work_order_id"),
                "Invalid public training order")
        names = [step["action"]["name"] for step in record["steps"]]
        require(execute(suite, world, initial, n, names) == record, f"Training replay mismatch: {world} R{n:02}")
        require(4 <= len(names) <= 8, f"Invalid length in {world}/{record['id']}")

    learner = PublicLedger(records, tools)
    states = learner.reachable()
    comparisons = {}
    for q in suite.questions(world):
        initial = q["initial"]
        plans = learner.shortest_plans(initial, states)
        reference = physical_plans(suite.session(world, q))
        require(plans == reference, f"Inferred and physical answer sets differ: {world} {q['id']}")
        comparisons[q["id"]] = {"minimum_calls": min(map(len, plans)), "shortest_plans": len(plans),
                                "plans_sha256": sha256(json.dumps(sorted(plans)).encode()).hexdigest()}
    alternatives = {other: competing_instance_witness(suite, other, records)
                    for other in suite.instances() if other != world}
    return {"histories": 20, "success": 10, "failure": 10, "replayed_steps": sum(len(r["steps"]) for r in records),
            "reachable_processing_states": len(states), "compatible_prerequisite_masks": learner.masks_by_tool(),
            "ruled_out_instances": alternatives, "held_out_answers": comparisons}


def as_json(value):
    return (json.dumps(value, indent=2) + "\n").encode()


def release(mode, dest):
    suite = GroupedSuite()
    for number in range(1, 11):
        training_batch(suite, number)
    worlds = suite.instances()
    held_out = {(frozenset(inventory(q["initial"])), q["initial"]["required_output"])
                for world in worlds for q in suite.questions(world)}
    tools = {k: v["produces"] for k, v in suite.public["tools"].items() if "produces" in v}
    files, evidence, histories = {}, {}, {}
    for world in worlds:
        directory = dest / "public" / "instances" / world
        path = directory / "TRAINING20.jsonl"
        if mode == "build":
            records = build(suite, world)
            raw = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records).encode()
        else:
            raw = path.read_bytes()
            records = [json.loads(line) for line in raw.splitlines()]
        histories[world] = records
        proof = audit_world(suite, world, records, held_out, tools)
        evidence[world] = proof
        contract = {"schema": "grouped_ledger_cpu_trajectory_v1", "instance": world, "count": 20,
                    "success": 10, "failure": 10, "calls": proof["replayed_steps"],
                    "trajectory_sha256": sha256(raw).hexdigest(), "global_completion_table_visible": False,
                    "model_reasoning_present": False, "source": SOURCE}
        files[path] = raw
        files[directory / "TRAINING_CONTRACT.json"] = as_json(contract)

    calls = sum(w["replayed_steps"] for w in evidence.values())
    answers = [a for world in evidence.values() for a in world["held_out_answers"].values()]
    summary = {"instances": len(worlds), "training_histories": len(worlds) * 20, "successes": len(worlds) * 10,
               "failures": len(worlds) * 10, "backend_steps": calls, "held_out_answer_sets_verified": len(answers),
               "held_out_orders_with_multiple_optima": sum(a["shortest_plans"] > 1 for a in answers),
               "alternative_instances_ruled_out": sum(len(w["ruled_out_instances"]) for w in evidence.values())}
    files[dest / "author" / "VERIFICATION.json"] = as_json({"summary": summary, "instances": evidence})
    native = dest / "native_training.zip"
    if mode == "build" or native.exists():
        from dependency_trajectories.release import generate
        files[native] = generate("ledger", worlds, histories)
    # Finish all replay and identifiability checks before writing a release.
    for path, content in files.items():
        if mode == "build":
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(content)
        else:
            require(path.read_bytes() == content, f"Released file differs from its audit: {path}")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("build", "verify"))
    parser.add_argument("--out", type=Path, default=RELEASE)
    args = parser.parse_args()
    print(json.dumps(release(args.mode, args.out), indent=2))
