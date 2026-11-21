"""Generate BR01_v4 with executable competing workflow paths."""
import argparse
import copy
import hashlib
import json
from pathlib import Path

from .build_fixture import save
from .core import Session, answer_fields, resolve, timestamp
from .scoring import WORKFLOW_SCHEME
from .serve import read


def execute_workflow(session, policy="shipment_duty", variant="plain"):
    """All IDs and answers come from the task or actual tool observations."""
    inputs = session.task["inputs"]

    def call(tool, **arguments):
        event = session.step(tool, arguments)
        assert event["observation"]["ok"], event
        return event["observation"]

    customer = call("search_customers", name=inputs["customer_name"], region=inputs["region"])["records"][0]
    if variant == "default_probe":
        call("get_warehouse", warehouse_id=customer["default_warehouse_id"])
    orders = call("list_orders", customer_id=customer["id"])["records"]
    key = "completed_at" if variant == "completion_time" else "placed_at"
    order = max((r for r in orders if r["status"] == "completed"), key=lambda r: timestamp(r[key]))
    if policy == "default_duty":
        warehouse = customer["default_warehouse_id"]
    else:
        shipment_args = {"order_id": order["id"], "purpose": "fulfilment", "valid_only": True}
        if variant != "skip_line":
            line = call("list_order_lines", order_id=order["id"], sku=inputs["sku"])["records"][0]
            shipment_args["order_line_id"] = line["id"]
        if variant == "skip_shipment":
            warehouse = customer["default_warehouse_id"]
        else:
            shipment = call("list_shipments", **shipment_args)["records"][0]
            warehouse = shipment["warehouse_id"]
        if variant == "budget_at_shipment":
            while not session.done:
                call("get_shipment", shipment_id=shipment["id"])
            return
    if policy == "shipment_manager" or variant == "manager_probe":
        record = call("get_warehouse", warehouse_id=warehouse)["record"]
        person = call("get_person", person_id=record["manager_person_id"])["record"]
    if policy != "shipment_manager":
        assignment_args = {"warehouse_id": warehouse, "role": "warehouse_outbound_duty"}
        if variant != "future_assignment":
            assignment_args["at"] = inputs["at"]
        assignment = call("list_assignments", **assignment_args)["records"][0]
        if variant == "budget_at_assignment":
            while not session.done:
                call("get_assignment", assignment_id=assignment["id"])
            return
        person = call("get_person", person_id=assignment["person_id"])["record"]
    call("submit_answer", answer={"order_id": order["id"], "warehouse_id": warehouse,
                                 "person_id": person["id"], "email": person["work_email"]})


def replay(world, task, actions, budget=32):
    session = Session(world, task, budget, training=True, progress_scheme=WORKFLOW_SCHEME)
    for action in actions:
        event = session.step(action["tool"], action["arguments"])
        assert event["observation"]["ok"], event
    return session


def workflow_matrix(worlds, tasks):
    matrix = {}
    for ident, task in tasks.items():
        matrix[ident] = {}
        for policy in ("default_duty", "shipment_duty", "shipment_manager"):
            session = Session(worlds[ident], task, 32, training=True, progress_scheme=WORKFLOW_SCHEME)
            execute_workflow(session, policy)
            matrix[ident][policy] = {"answer_correct": session.success, "points": len(session.scorer.reached),
                                    "calls": len(session.events),
                                    "tools": [e["action"]["tool"] for e in session.events]}
    assert [[r[p]["answer_correct"] for p in ("default_duty", "shipment_duty", "shipment_manager")]
            for r in matrix.values()] == [[True, True, True], [False, True, True], [True, True, False]]
    return {"matrix": matrix, "answer_compatible_per_task":
            {ident: [p for p, r in rows.items() if r["answer_correct"]] for ident, rows in matrix.items()},
            "answer_compatible_jointly": [p for p in matrix["T1"] if all(rows[p]["answer_correct"] for rows in matrix.values())],
            "scope": "three executable workflow policies, final-answer compatibility",
            "process_feedback_distinguishes_incomplete_paths_in_each_task": True, "model_calls": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="frozen BR01_v3")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError("use a fresh fixture directory")
    source, out = args.source, args.out
    config = read(source / "manifest.json")
    assert config["version"] == "BR01_v3"
    worlds = read(source / "private/worlds.json")
    tasks = read(source / "public/training/tasks.json")
    answers = read(source / "private/answers.json")
    for ident in ("T1", "T2"):
        gold = resolve(worlds[ident], tasks[ident])
        warehouse = next(r for r in worlds[ident]["tables"]["warehouses"] if r["id"] == gold["warehouse_id"])
        warehouse["manager_person_id"] = gold["person_id"]
        worlds[ident]["author_generation_flags"]["manager_person"] = False
    plans = {
        "T1": [("shipment_duty", "plain"), ("default_duty", "plain"), ("shipment_manager", "plain"),
               ("shipment_duty", "manager_probe")],
        "T2": [("shipment_duty", "plain"), ("default_duty", "plain"), ("shipment_manager", "plain"),
               ("shipment_duty", "default_probe"), ("shipment_duty", "manager_probe"),
               ("shipment_duty", "skip_line"), ("shipment_duty", "skip_shipment"),
               ("shipment_duty", "budget_at_shipment")],
        "T3": [("shipment_duty", "plain"), ("default_duty", "plain"), ("shipment_manager", "plain"),
               ("shipment_duty", "default_probe"), ("shipment_duty", "manager_probe"),
               ("shipment_duty", "completion_time"), ("shipment_duty", "future_assignment"),
               ("shipment_duty", "budget_at_assignment")],
    }
    traces, annotations = [], {}
    for ident, plans_for_task in plans.items():
        for number, (policy, variant) in enumerate(plans_for_task, 1):
            name = f"{ident}-R{number:02d}"
            session = Session(worlds[ident], tasks[ident], 32, training=True, progress_scheme=WORKFLOW_SCHEME)
            execute_workflow(session, policy, variant)
            assert session.done and all(e["reward"] in (0, 1) for e in session.events)
            points = len(session.scorer.reached)
            final = {"task_success": session.success, "workflow_success": session.success and points == 7,
                     "points": points, "progress": round(points / 7, 6),
                     "termination_reason": session.termination_reason}
            traces.append({"id": name, "task_id": ident, "task": tasks[ident], "synthetic": True,
                           "source_type": "researcher_specified_strategy_environment_replay", "model_calls": 0,
                           "contains_native_thinking": False, "steps": session.events, "final": final})
            annotations[name] = {"policy": policy, "variant": variant, "milestones_by_step": session.author_events,
                                 "branches": []}
            if variant in {"default_probe", "manager_probe"}:
                indices = (2,) if variant == "default_probe" else (5, 6)
                reduced = replay(worlds[ident], tasks[ident],
                                 [e["action"] for e in session.events if e["step"] not in indices])
                assert reduced.success and len(reduced.scorer.reached) == 7
                assert all(session.events[i - 1]["reward"] == 0 for i in indices)
                annotations[name]["branches"].append({"source_steps": indices, "new_points": 0,
                    "classification": "X_zero_reward_removable", "deletion_preserves_success": True})
    traces.sort(key=lambda r: r["id"])
    assert len(traces) == 20 and sum(t["final"]["task_success"] for t in traces) == 12
    assert sum(t["final"]["workflow_success"] for t in traces) == 8
    assert sum(t["final"]["termination_reason"] == "tool_call_budget_exhausted" for t in traces) == 2
    contrast = workflow_matrix(worlds, tasks)
    config.update(version="BR01_v4", progress_scheme=WORKFLOW_SCHEME)
    for name in ("public/tools.json", "public/test/questions.jsonl", "public/training/tasks.json", "private/seed.json"):
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((source / name).read_bytes())
    save(out, "manifest.json", config)
    save(out, "public/training/trajectories.jsonl", traces, jsonl=True)
    save(out, "private/worlds.json", worlds)
    save(out, "private/answers.json", answers)
    save(out, "private/annotations.json", annotations)
    save(out, "private/outcomes.json", [{"id": t["id"], "calls": len(t["steps"]), **t["final"]} for t in traces])
    save(out, "private/WORKFLOW_CONTRAST.json", contrast)
    save(out, "PROVENANCE.json", {"source_version": "BR01_v3", "model_calls": 0,
        "source_sha256": {name: hashlib.sha256((source / name).read_bytes()).hexdigest()
                          for name in ("manifest.json", "private/worlds.json", "public/training/trajectories.jsonl")}})
    preview = ["# BR01 v4 workflow conflicts", "", "Scripted environment replays with zero model calls.",
        "", "A–G earn one point each. Complete success requires all four answer fields and seven points. Answer success is also recorded separately.",
        "Process points identify missing milestones. Cross-task candidate compatibility uses final answers.",
        "", "| Trace | Policy | Steps | Correct answer | Complete workflow | Score |",
        "|---|---|---:|---|---|---:|"]
    for t in traces:
        f = t["final"]
        preview.append(f"| {t['id']} | {annotations[t['id']]['policy']} / {annotations[t['id']]['variant']} | "
                       f"{len(t['steps'])} | {f['task_success']} | {f['workflow_success']} | {f['points']}/7 |")
    (out / "PREVIEW.md").write_text("\n".join(preview) + "\n", encoding="utf-8")
    print(json.dumps({"built": str(out), "trajectories": len(traces), "answer_correct": 12,
                      "workflow_complete": 8, "wrong_answers": 6, "budget_failures": 2, "model_calls": 0}))


if __name__ == "__main__":
    main()
