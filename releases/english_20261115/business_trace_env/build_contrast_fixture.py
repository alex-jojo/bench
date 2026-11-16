"""Build BR01_v3 by varying where two competing rules disagree in training."""
import argparse
import copy
import hashlib
import json
import re
from datetime import datetime, timedelta
from itertools import combinations, product
from pathlib import Path

from .build_fixture import goal_only, replay, save
from .core import Session, answer_fields, resolve, timestamp
from .scoring import ProgressScorer
from .serve import read


def training_instance(base, task, ident, customer_name, sku, days, *, order_conflict, warehouse_conflict):
    world = copy.deepcopy(base)
    gold = resolve(world, task)
    tables = world["tables"]
    customer = next(row for row in tables["customers"] if row["id"] == gold["customer_id"])
    older = next(row for row in tables["orders"] if row["customer_id"] == customer["id"]
                 and row["status"] == "completed" and row["id"] != gold["order_id"])
    if not order_conflict:
        delta = timedelta(days=9)
        older["completed_at"] = (timestamp(older["completed_at"]) - delta).isoformat()
        for shipment in tables["shipments"]:
            if shipment["order_id"] == older["id"]:
                shipment["delivered_at"] = (timestamp(shipment["delivered_at"]) - delta).isoformat()
                assert timestamp(shipment["dispatched_at"]) < timestamp(shipment["delivered_at"])
    if not warehouse_conflict:
        customer["default_warehouse_id"] = gold["warehouse_id"]
        # Keep warehouse source equivalent even when the alternate order is selected.
        for shipment in tables["shipments"]:
            if shipment["order_id"] == older["id"]:
                shipment["warehouse_id"] = gold["warehouse_id"]
    world["author_generation_flags"].update(completion_sort=order_conflict, default_warehouse=warehouse_conflict)
    values = {task["inputs"]["customer_name"]: customer_name, task["inputs"]["sku"]: sku}
    for row in [world, *(row for rows in tables.values() for row in rows)]:
        key = row["id"]
        values[key] = key.split("_")[0] + "_" + hashlib.sha256(f"BR01_v3:{ident}:{key}".encode()).hexdigest()[:10]
        if "work_email" in row:
            mail = hashlib.sha256(f"BR01_v3:{ident}:{row['work_email']}".encode()).hexdigest()[:12]
            values[row["work_email"]] = f"contact.{mail}@example.com"

    def migrate(value):
        if isinstance(value, dict):
            return {values.get(k, k): migrate(v) for k, v in value.items()}
        if isinstance(value, list):
            return [migrate(v) for v in value]
        if isinstance(value, str):
            if re.match(r"^\d{4}-\d\d-\d\dT", value):
                return (datetime.fromisoformat(value) + timedelta(days=days)).isoformat()
            return values.get(value, value)
        return value

    return migrate(world), goal_only({**task, "inputs": migrate(task["inputs"])})


def execute_plan(session, variant="plain", *, order_key="placed_at", warehouse_source="shipment"):
    """Execute author-selected decisions using observed records and ordinary tools."""
    i = session.task["inputs"]

    def call(tool, **arguments):
        event = session.step(tool, arguments)
        result = event["observation"]
        assert result["ok"], event
        return result

    customer = call("search_customers", name=i["customer_name"], region=i["region"])["records"][0]
    if variant == "default_check":
        call("get_warehouse", warehouse_id=customer["default_warehouse_id"])
    order_args = {"customer_id": customer["id"]}
    if variant == "order_check":
        order_args["descending"] = False
    orders = call("list_orders", **order_args)["records"]
    eligible = orders if variant == "pending" else [r for r in orders if r["status"] == "completed"]
    order = max(eligible, key=lambda row: timestamp(row[order_key]))
    if variant == "order_check":
        other = next(row for row in eligible if row["id"] != order["id"])
        call("get_order", order_id=other["id"])
    line = call("list_order_lines", order_id=order["id"], sku=i["sku"])["records"][0]
    shipment_args = {"order_id": order["id"], "purpose": "fulfilment", "valid_only": True}
    if variant != "first_parcel":
        shipment_args["order_line_id"] = line["id"]
    shipment = call("list_shipments", **shipment_args)["records"][0]
    warehouse = customer["default_warehouse_id"] if warehouse_source == "default" else shipment["warehouse_id"]
    if variant == "manager_check":
        record = call("get_warehouse", warehouse_id=warehouse)["record"]
        call("get_person", person_id=record["manager_person_id"])
    if variant == "budget_at_warehouse":
        while not session.done:
            call("get_shipment", shipment_id=shipment["id"])
        return None
    assignment_args = {"warehouse_id": warehouse, "role": "warehouse_outbound_duty", "at": i["at"]}
    if variant == "wrong_role":
        del assignment_args["role"]
    if variant == "future_shift":
        del assignment_args["at"]
    assignment = call("list_assignments", **assignment_args)["records"][0]
    if variant == "budget_at_assignment":
        while not session.done:
            call("get_assignment", assignment_id=assignment["id"])
        return None
    person = call("get_person", person_id=assignment["person_id"])["record"]
    chain = {"customer_id": customer["id"], "order_id": order["id"], "line_id": line["id"],
             "shipment_id": shipment["id"], "warehouse_id": warehouse, "assignment_id": assignment["id"],
             "person_id": person["id"], "email": person["work_email"]}
    call("submit_answer", answer=answer_fields(chain))
    return chain


def feedback_matches(events, candidate):
    scorer = ProgressScorer(candidate)
    for event in events:
        action = event["action"]
        success = None
        if action["tool"] == "submit_answer":
            success = action["arguments"]["answer"] == answer_fields(candidate)
            if success != event["task_success"]:
                return False
        predicted = scorer.observe(action["tool"], action["arguments"], event["observation"], success)
        if predicted["reward"] != event["reward"]:
            return False
    return True


def contrast_audit(instances, traces):
    candidates = list(product(("placed_at", "completed_at"), ("shipment", "default")))
    compatible = {}
    for ident, (world, task) in instances.items():
        visible = [trace for trace in traces if trace["task_id"] == ident]
        compatible[ident] = []
        for key, source in candidates:
            candidate = execute_plan(Session(world, task, 32, training=True), order_key=key, warehouse_source=source)
            if all(feedback_matches(trace["steps"], candidate) for trace in visible):
                compatible[ident].append((key, source))
    assert compatible == {
        "T1": candidates,
        "T2": [("placed_at", "shipment"), ("completed_at", "shipment")],
        "T3": [("placed_at", "shipment"), ("placed_at", "default")],
    }
    assert set.intersection(*(set(c) for c in compatible.values())) == {("placed_at", "shipment")}
    assert all(len(c) > 1 for c in compatible.values())
    for ident, failed_variant, equal_prefix in (("T2", "default_route", 4), ("T3", "completion_time", 2)):
        matching = [trace for trace in traces if trace["task_id"] == ident]
        good = next(t for t in matching if t["id"] == f"{ident}-R01")
        bad = next(t for t in matching if t["id"] == f"{ident}-R05")
        assert good["steps"][:equal_prefix] == bad["steps"][:equal_prefix], failed_variant
        assert good["final"]["task_success"] and not bad["final"]["task_success"]
        assert len(good["steps"]) == len(bad["steps"]) == 7
    return {"candidate_axes": {"order_time": ["placed_at", "completed_at"], "warehouse_source": ["shipment", "default"]},
            "compatible_per_task": compatible, "compatible_jointly": [("placed_at", "shipment")],
            "verified_against": "all visible step rewards and submission outcomes in each task",
            "matched_positive_negative_pairs": ["T2-R01/T2-R05", "T3-R01/T3-R05"], "model_calls": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="frozen BR01_v2 data")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    source, out = args.source.resolve(), args.out.resolve()
    if out.exists():
        raise FileExistsError(out)
    config = read(source / "manifest.json")
    assert config["version"] == "BR01_v2"
    worlds = read(source / "private/worlds.json")
    answers = read(source / "private/answers.json")
    base, base_task = worlds.pop("training"), read(source / "public/training/task.json")
    answers.pop("training")
    instances = {
        "T1": training_instance(base, base_task, "T1", "Songling Manufacturing", "TM-21", 30, order_conflict=False, warehouse_conflict=False),
        "T2": training_instance(base, base_task, "T2", "Chengchuan Instruments", "TM-22", 37, order_conflict=False, warehouse_conflict=True),
        "T3": training_instance(base, base_task, "T3", "Qingheng Equipment", "TM-23", 44, order_conflict=True, warehouse_conflict=False),
    }
    variants = ["plain", "default_check", "manager_check", "order_check"]
    by_task = {
        "T1": variants,
        "T2": variants + ["default_route", "first_parcel", "wrong_role", "budget_at_warehouse"],
        "T3": variants + ["completion_time", "pending", "future_shift", "budget_at_assignment"],
    }
    traces, annotations = [], {}
    budget = config["training_budget"]
    optional_steps = {"default_check": (2,), "manager_check": (5, 6), "order_check": (3,)}
    for ident, (world, task) in instances.items():
        worlds[ident], answers[ident] = world, resolve(world, task)
        for index, variant in enumerate(by_task[ident], 1):
            sid = f"{ident}-R{index:02d}"
            session = Session(world, task, budget, training=True)
            execute_plan(session, variant, order_key="completed_at" if variant == "completion_time" else "placed_at",
                         warehouse_source="default" if variant == "default_route" else "shipment")
            assert session.done and session.success == (index <= 4), sid
            assert session.termination_reason == ("tool_call_budget_exhausted" if variant.startswith("budget_") else "submitted"), sid
            points = len(session.scorer.reached)
            traces.append({"id": sid, "task_id": ident, "task": task, "synthetic": True, "model_calls": 0,
                           "source_type": "researcher_specified_strategy_environment_replay", "contains_native_thinking": False,
                           "steps": session.events, "final": {"task_success": session.success, "points": points,
                           "progress": round(points / 11, 6), "termination_reason": session.termination_reason}})
            branches = []
            if variant in optional_steps:
                indices = optional_steps[variant]
                reduced = replay(world, task, [e["action"] for e in session.events if e["step"] not in indices], budget)
                assert reduced.success and len(reduced.scorer.reached) == 11
                assert all(session.events[index - 1]["reward"] == 0 for index in indices)
                branches.append({"source_steps": indices, "classification": "X_zero_reward_removable",
                                 "new_points": 0, "deletion_preserves_success": True})
            annotations[sid] = {"variant": variant, "milestones_by_step": session.author_events, "branches": branches}
    all_ids = {ident: {row["id"] for records in w["tables"].values() for row in records}
               for ident, w in worlds.items()}
    assert all(all_ids[a].isdisjoint(all_ids[b]) for a, b in combinations(all_ids, 2))
    contrast = contrast_audit(instances, traces)
    # Round-robin the three groups so the public corpus does not group by failure outcome.
    traces.sort(key=lambda trace: (trace["id"].split("-")[1], trace["task_id"]))
    config.update(version="BR01_v3", training_worlds=len(instances), training_trajectories=len(traces))
    for name in ("public/tools.json", "public/test/questions.jsonl", "private/seed.json"):
        dest = out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((source / name).read_bytes())
    save(out, "manifest.json", config)
    save(out, "public/training/tasks.json", {ident: t for ident, (_, t) in instances.items()})
    save(out, "public/training/trajectories.jsonl", traces, jsonl=True)
    save(out, "private/worlds.json", worlds)
    save(out, "private/answers.json", answers)
    save(out, "private/annotations.json", annotations)
    save(out, "private/outcomes.json", [{"id": t["id"], "task_id": t["task_id"], "calls": len(t["steps"]), **t["final"]} for t in traces])
    save(out, "private/CONTRAST_AUDIT.json", contrast)
    save(out, "PROVENANCE.json", {"source": "BR01_v2", "source_manifest_sha256": hashlib.sha256((source/"manifest.json").read_bytes()).hexdigest(),
                                 "source_worlds_sha256": hashlib.sha256((source/"private/worlds.json").read_bytes()).hexdigest(), "model_calls": 0})
    print(json.dumps({"built": str(out), "trajectories": len(traces), **contrast}, ensure_ascii=False))


if __name__ == "__main__":
    main()
