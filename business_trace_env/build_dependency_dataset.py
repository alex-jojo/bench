"""Build approved train20/test12 from actual deterministic tool executions."""
import argparse
import copy
import hashlib
import json
from datetime import datetime, timedelta
from pathlib import Path

from .build_fixture import save
from .catalog import DEPENDENCY_CONTRACT, catalog_for, tool_schema
from .core import Session, answer_fields, public_event, resolve
from .scoring import DEPENDENCY_SCHEME

VERSION = "BR01_v5_dependency_train20_test12"
COMMON_RULES = (
    "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. "
    "The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. "
    "The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\n"
    "Initial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. "
    "Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. "
    "Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\n"
    "Process feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. "
    "Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. "
    "Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
)


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def make_world(key, warehouse_differs, manager_differs, day):
    def ident(prefix, role):
        return prefix + "_" + digest(VERSION + ":" + key + ":" + role)[:12]
    base = datetime(2026, 12, 1, 9, tzinfo=datetime.fromisoformat("2026-01-01T00:00:00+08:00").tzinfo) + timedelta(days=day)
    def at(offset):
        return (base + timedelta(days=offset)).isoformat()
    tables = {k: [] for k in ("customers", "orders", "order_lines", "shipments", "warehouses", "assignments", "people")}
    person_index = {}
    def person(role):
        pid = ident("P", role)
        if pid not in person_index:
            person_index[pid] = {"id": pid, "name": "Person-" + digest(key + role)[:5],
                                 "work_email": "contact." + digest(key + role + ":mail")[:16] + "@example.com"}
            tables["people"].append(person_index[pid])
        return pid
    wh_roles = ["actual", "other_sku", "remedy", "inactive", "old_order", "pending_order"]
    if warehouse_differs:
        wh_roles.append("default")
    wh_ids = {}
    for role in wh_roles:
        wid = ident("WH", role)
        wh_ids[role] = wid
        duty = person(role + ":duty")
        manager = person(role + ":manager") if role == "actual" and manager_differs else duty
        tables["warehouses"].append({"id": wid, "name": "Warehouse-" + digest(key + role)[:5], "manager_person_id": manager})
        # Future and wrong-role arrangements deliberately precede current duty.
        tables["assignments"] += [
            {"id": ident("ASG", role + ":future"), "warehouse_id": wid, "role": "warehouse_outbound_duty", "person_id": person(role + ":future"), "valid_from": at(12), "valid_to": None},
            {"id": ident("ASG", role + ":returns"), "warehouse_id": wid, "role": "warehouse_returns_receiving", "person_id": person(role + ":returns"), "valid_from": at(-2), "valid_to": None},
            {"id": ident("ASG", role + ":current"), "warehouse_id": wid, "role": "warehouse_outbound_duty", "person_id": duty, "valid_from": at(-4), "valid_to": None},
            {"id": ident("ASG", role + ":ended"), "warehouse_id": wid, "role": "warehouse_outbound_duty", "person_id": person(role + ":ended"), "valid_from": at(-25), "valid_to": at(-4)}]
    wh_ids["default"] = wh_ids.get("default", wh_ids["actual"])
    cid = ident("C", "customer")
    cname, sku = "Company-" + digest(key + ":customer")[:6], "TM-" + digest(key + ":sku")[:5].upper()
    other_sku = "CP-" + digest(key + ":other_sku")[:5].upper()
    tables["customers"].append({"id": cid, "name": cname, "region": "East China", "default_warehouse_id": wh_ids["default"]})
    for role, placed, finished, status in [("target", -8, -5, "completed"), ("old", -12, -3, "completed"), ("pending", -1, None, "processing")]:
        oid = ident("O", role)
        tables["orders"].append({"id": oid, "customer_id": cid, "status": status, "placed_at": at(placed), "completed_at": at(finished) if finished is not None else None})
        tables["order_lines"].append({"id": ident("L", role), "order_id": oid, "sku": sku, "quantity": 2})
    tables["order_lines"].insert(0, {"id": ident("L", "other"), "order_id": ident("O", "target"), "sku": other_sku, "quantity": 1})
    for role, order, line, wh, purpose, status in [
        ("other", "target", "other", "other_sku", "fulfilment", "delivered"),
        ("remedy", "target", "target", "remedy", "remedy", "delivered"),
        ("inactive", "target", "target", "inactive", "fulfilment", "superseded"),
        ("target", "target", "target", "actual", "fulfilment", "delivered"),
        ("old", "old", "old", "old_order", "fulfilment", "delivered"),
        ("pending", "pending", "pending", "pending_order", "fulfilment", "dispatched")]:
        tables["shipments"].append({"id": ident("S", role), "order_id": ident("O", order),
            "order_line_ids": [ident("L", line)], "warehouse_id": wh_ids[wh], "purpose": purpose, "status": status,
            "dispatched_at": at(-7), "delivered_at": at(-5) if status == "delivered" else None})
    world = {"id": ident("WORLD", "root"), "tables": tables}
    inputs = {"customer_name": cname, "region": "East China", "sku": sku, "at": at(0)}
    task = {"kind": "full", "inputs": inputs,
        "request": f"Using the public business rules, find the actual shipping warehouse for SKU {sku} for customer {cname} in East China, and the email of the person on outbound duty at that warehouse at {at(0)}. Submit order_id, warehouse_id, person_id and email.",
        "public_context": COMMON_RULES}
    return world, task


def new_session(world, task, training=False):
    return Session(world, task, 32 if training else 14, training=training,
                   progress_scheme=DEPENDENCY_SCHEME, tool_contract=DEPENDENCY_CONTRACT)


def execute_training(s, tokens):
    """All parameters are chosen from inputs or actual earlier observations."""
    i, state = s.task["inputs"], {}
    def call(tool, **args):
        event = s.step(tool, args)
        if not event["observation"].get("ok"):
            raise AssertionError(event)
        return event["observation"]
    for token in tokens:
        if token.startswith("L_E*"):
            for _ in range(int(token.split("*")[1])):
                call("get_assignment", assignment_id=state["assignment"]["id"])
        elif token in ("D?", "F?"):
            e = s.step("list_line_shipments" if token == "D?" else "get_person", {})
            assert not e["observation"]["ok"] and "missing arguments" in e["observation"]["error"]
        elif token == "A":
            state["customer"] = call("search_customers", name=i["customer_name"], region=i["region"])["records"][0]
        elif token == "X":
            call("get_customer", customer_id=state["customer"]["id"])
        elif token.startswith("B"):
            a = {"customer_id": state["customer"]["id"], "order_by": "placed_at", "descending": True, "limit": 1}
            if token != "B_processing": a["status"] = "completed"
            if token == "B_completed_time": a["order_by"] = "completed_at"
            state["order"] = call("list_orders", **a)["records"][0]
        elif token.startswith("C"):
            a = {"order_id": state["order"]["id"]}
            if token != "C_other": a["sku"] = i["sku"]
            records = call("list_order_lines", **a)["records"]
            state["line"] = next(r for r in records if r["sku"] != i["sku"]) if token == "C_other" else records[0]
        elif token.startswith("D"):
            a = {"line_id": state["line"]["id"], "purpose": "remedy" if token == "D_remedy" else "fulfilment", "valid_only": token != "D_all"}
            records = call("list_line_shipments", **a)["records"]
            if token == "D_all":
                state["inactive"] = next(r for r in records if r["status"] in {"cancelled", "superseded"})
            else:
                state["shipment"] = records[0]
        elif token in ("W", "W_a"):
            wid = state["customer"]["default_warehouse_id"] if token == "W_a" else state["shipment"]["warehouse_id"]
            state["warehouse"] = call("get_warehouse", warehouse_id=wid)["record"]
        elif token.startswith("E"):
            wid = state["customer"]["default_warehouse_id"] if token == "E_a" else state["inactive"]["warehouse_id"] if token == "E_cancelled" else state["shipment"]["warehouse_id"]
            a = {"warehouse_id": wid, "role": "warehouse_returns_receiving" if token == "E_other_role" else "warehouse_outbound_duty", "limit": 1}
            if token != "E_future": a["at"] = i["at"]
            state["assignment"] = call("list_assignments", **a)["records"][0]
        elif token.startswith("F"):
            pid = state["warehouse"]["manager_person_id"] if token == "F_w" else state["assignment"]["person_id"]
            state["person"] = call("get_person", person_id=pid)["record"]
        elif token == "G":
            call("submit_answer", answer={"order_id": state["order"]["id"], "warehouse_id": state["shipment"]["warehouse_id"],
                "person_id": state["person"]["id"], "email": state["person"]["work_email"]})
        else:
            raise ValueError(token)
    return s


def record_of(world, table, ident):
    return copy.deepcopy(next(r for r in world["tables"][table] if r["id"] == ident))


def context_for(world, task, achievements, additional):
    g = resolve(world, task)
    roles = {"A": ("customers", "customer_id"), "B": ("orders", "order_id"), "C": ("order_lines", "line_id"),
             "D": ("shipments", "shipment_id"), "E": ("assignments", "assignment_id")}
    verified = [{"table": roles[a][0], "record": record_of(world, roles[a][0], g[roles[a][1]])} for a in achievements]
    extra = []
    customer = record_of(world, "customers", g["customer_id"])
    warehouse = record_of(world, "warehouses", g["warehouse_id"])
    def add(table, row):
        if not any(x["table"] == table and x["record"]["id"] == row["id"] for x in verified + extra):
            extra.append({"table": table, "record": copy.deepcopy(row)})
    for kind in additional:
        if kind == "customer_default_warehouse_profile":
            add("warehouses", record_of(world, "warehouses", customer["default_warehouse_id"]))
        elif kind == "actual_warehouse_profile":
            add("warehouses", warehouse)
        elif kind == "static_manager_person_with_email":
            add("people", record_of(world, "people", warehouse["manager_person_id"]))
        elif kind == "shipment_of_other_SKU_line_in_target_order":
            row = next(r for r in world["tables"]["shipments"] if r["order_id"] == g["order_id"] and g["line_id"] not in r["order_line_ids"])
            add("shipments", row)
        elif kind in ("effective_outbound_assignment_at_other_warehouse", "its_person_record_with_email"):
            from .core import active
            row = next(r for r in world["tables"]["assignments"] if r["warehouse_id"] == customer["default_warehouse_id"] and r["role"] == "warehouse_outbound_duty" and active(r, task["inputs"]["at"]))
            if kind.startswith("effective_"): add("assignments", row)
            else: add("people", record_of(world, "people", row["person_id"]))
        else:
            raise ValueError(kind)
    return {"validated_target_records": verified, "additional_records": extra}


def render_records(root, traces, questions, previews):
    lines = ["# Twenty synthetic environment trajectories", "", "The author script selects the actions. All observations and process scores come from the actual environment. No model calls or invented reasoning are included.", ""]
    for t in traces:
        lines += ["## " + t["id"], "", "Initial observation:", "```json", json.dumps(t["initial"], ensure_ascii=False, indent=2), "```", ""]
        for e in t["steps"]:
            lines += [f"### Call {e['step']}", "", "```json", json.dumps(e, ensure_ascii=False, indent=2), "```", ""]
        lines += ["Outcome:", "```json", json.dumps(t["final"], ensure_ascii=False, indent=2), "```", ""]
    (root / "public/training/TRAJECTORIES_20_FULL.md").write_text("\n".join(lines), encoding="utf-8")
    lines = ["# Twelve workflow test questions", "", "Only the public task and initial observation are shown. Author answers, reference paths and internal process scores are withheld.", ""]
    for q in questions:
        lines += ["## " + q["id"], "", "```json", json.dumps(previews[q["id"]], ensure_ascii=False, indent=2), "```", ""]
    (root / "public/test/QUESTIONS_12_FULL.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--train-plan", type=Path, default=Path("workflow_composition_design/br01_dependency_20_plan_v3.json"))
    parser.add_argument("--test-plan", type=Path, default=Path("workflow_composition_design/br01_workflow_test12_design_v2.json"))
    args = parser.parse_args()
    if args.out.exists(): raise FileExistsError("fresh output required")
    args.out.mkdir(parents=True)
    train_plan, test_plan = json.loads(args.train_plan.read_text(encoding="utf-8")), json.loads(args.test_plan.read_text(encoding="utf-8"))
    worlds, tasks, traces, notes = {}, {}, [], {}
    for n, (condition, flags) in enumerate(train_plan["conditions"].items()):
        ident = "TR" + condition[1:]
        worlds[ident], tasks[ident] = make_world("training:" + condition, flags["warehouse_differs"], flags["manager_differs"], n * 10)
    for p in train_plan["trajectory_plans"]:
        ident = "TR" + p["condition"][1:]
        s = new_session(worlds[ident], tasks[ident], True)
        initial = s.initial(True)
        execute_training(s, p["steps"])
        full = s.success is True and len(s.scorer.reached) == 7
        assert len(s.events) == p["expected_calls"], p["id"]
        assert full == (p["expected_outcome"] == "success"), p["id"]
        assert s.termination_reason == ("tool_call_budget_exhausted" if p["expected_outcome"] == "budget_exhaustion" else "submitted")
        final = {"task_success": s.success, "full_success": full, "points": len(s.scorer.reached),
                 "termination_reason": s.termination_reason, "calls": len(s.events)}
        traces.append({"id": p["id"], "task_id": ident, "source": "scripted_environment_replay", "synthetic": True,
            "model_calls": 0, "contains_model_reasoning": False, "initial": initial,
            "steps": [public_event(e, True) for e in s.events], "final": final})
        notes[p["id"]] = {"condition": p["condition"], "planned_roles": p["steps"], "milestones": s.author_events}
    questions, previews, test_notes = [], {}, {}
    for n, p in enumerate(test_plan["cases"]):
        ident = p["id"]
        if "paired_with" in p:
            worlds[ident] = copy.deepcopy(worlds[p["paired_with"]])
            base_task = test_notes[p["paired_with"]]["base_task"]
        else:
            worlds[ident], base_task = make_world("test:" + ident, True, True, 60 + n * 3)
        task = copy.deepcopy(base_task)
        task["initial_records"] = context_for(worlds[ident], task, p["initial_target_achievements"], p["additional_records"])
        task["enabled_tools"] = [name for name in catalog_for(DEPENDENCY_CONTRACT) if name not in p["disabled_tools"]]
        questions.append({"id": ident, "task": task, "tool_call_budget": 14})
        previews[ident] = new_session(worlds[ident], task).initial(False)
        assert len(new_session(worlds[ident], task).initial_achievements) == len(p["initial_target_achievements"])
        test_notes[ident] = {"base_task": copy.deepcopy(base_task), "reference": p["reference"],
            "initial_achievements": p["initial_target_achievements"], "minimum_calls": p["planned_min_full_process_calls"],
            "paired_with": p.get("paired_with"), "disabled_tools": p["disabled_tools"]}
    save(args.out, "manifest.json", {"version": VERSION, "progress_scheme": DEPENDENCY_SCHEME, "tool_contract": DEPENDENCY_CONTRACT,
        "training_budget": 32, "test_budget": 14, "training_worlds": 4, "training_trajectories": 20,
        "test_cases": 12, "distinct_test_worlds": 6, "model_calls": 0,
        "initial_record_contract": "validated_initial_target_records_v1", "tool_availability_contract": "explicit_current_tool_list_v1"})
    save(args.out, "public/tools.json", tool_schema(DEPENDENCY_CONTRACT))
    save(args.out, "public/training/tasks.json", tasks)
    save(args.out, "public/training/trajectories.jsonl", traces, jsonl=True)
    save(args.out, "public/test/questions.jsonl", questions, jsonl=True)
    save(args.out, "private/worlds.json", worlds)
    all_tasks = {**tasks, **{q["id"]: q["task"] for q in questions}}
    save(args.out, "private/answers.json", {k: resolve(worlds[k], task) for k, task in all_tasks.items()})
    save(args.out, "private/annotations.json", {"training": notes, "test": test_notes})
    save(args.out, "private/APPROVED_TRAIN_PLAN.json", train_plan)
    save(args.out, "private/APPROVED_TEST_PLAN.json", test_plan)
    (args.out / "public/COMMON_RULES.md").write_text(COMMON_RULES + "\n", encoding="utf-8")
    for ident, initial in previews.items(): save(args.out, "public/test/initial/" + ident + ".json", initial)
    render_records(args.out, traces, questions, previews)
    save(args.out, "PROVENANCE.json", {"source": "fresh deterministic fixture; no old IDs or model outputs reused",
        "model_calls": 0, "train_plan_sha256": hashlib.sha256(args.train_plan.read_bytes()).hexdigest(),
        "test_plan_sha256": hashlib.sha256(args.test_plan.read_bytes()).hexdigest(),
        "note": "V18 C_other broad candidate acquisition receives C credit; wrong-SKU evidence lies in D_other, not a later duplicate zero."})
    print(json.dumps({"built": str(args.out), "training": len(traces), "full_successes": sum(t["final"]["full_success"] for t in traces),
        "wrong_submissions": sum(t["final"]["task_success"] is False and t["final"]["termination_reason"] == "submitted" for t in traces),
        "test_cases": len(questions), "model_calls": 0}))


if __name__ == "__main__":
    main()
