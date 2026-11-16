"""Independent SQL answers, reward semantics, replay and JSONL boundary audit."""
import argparse
import copy
import hashlib
import json
import random
import sqlite3
import subprocess
import sys
from pathlib import Path

from .build_fixture import replay, save
from .core import Session, active, answer_fields, public_event, referenced_ids, resolve
from .reference import execute
from .serve import DEFAULT_DATA, load_session, read, training_tasks


def sql_gold(world, task):
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE customers(id,name,region);
    CREATE TABLE orders(id,customer_id,status,placed_at);
    CREATE TABLE lines(id,order_id,sku);
    CREATE TABLE shipments(id,order_id,warehouse_id,purpose,status);
    CREATE TABLE shipment_lines(shipment_id,line_id);
    CREATE TABLE assignments(id,warehouse_id,role,person_id,valid_from,valid_to);
    CREATE TABLE people(id,email);
    """)
    for dest, source, keys in [("customers", "customers", ("id", "name", "region")), ("orders", "orders", ("id", "customer_id", "status", "placed_at")),
                               ("lines", "order_lines", ("id", "order_id", "sku")), ("shipments", "shipments", ("id", "order_id", "warehouse_id", "purpose", "status")),
                               ("assignments", "assignments", ("id", "warehouse_id", "role", "person_id", "valid_from", "valid_to")), ("people", "people", ("id", "work_email"))]:
        db.executemany(f"INSERT INTO {dest} VALUES ({','.join('?' for _ in keys)})", [[r[k] for k in keys] for r in world["tables"][source]])
    db.executemany("INSERT INTO shipment_lines VALUES (?,?)", [(r["id"], line) for r in world["tables"]["shipments"] for line in r["order_line_ids"]])
    i = task["inputs"]
    rows = db.execute("""
    WITH target AS (
      SELECT o.id FROM customers c JOIN orders o ON o.customer_id=c.id
      WHERE c.name=? AND c.region=? AND o.status='completed'
      ORDER BY julianday(o.placed_at) DESC LIMIT 1)
    SELECT o.id,s.warehouse_id,a.person_id,p.email FROM target o
    JOIN lines l ON l.order_id=o.id AND l.sku=?
    JOIN shipment_lines sl ON sl.line_id=l.id
    JOIN shipments s ON s.id=sl.shipment_id AND s.order_id=o.id
    JOIN assignments a ON a.warehouse_id=s.warehouse_id
    JOIN people p ON p.id=a.person_id
    WHERE s.purpose='fulfilment' AND s.status NOT IN ('cancelled','superseded')
      AND a.role='warehouse_outbound_duty' AND julianday(a.valid_from)<=julianday(?)
      AND (a.valid_to IS NULL OR julianday(?)<julianday(a.valid_to))
    """, (i["customer_name"], i["region"], i["sku"], i["at"], i["at"])).fetchall()
    db.close()
    assert len(rows) == 1
    return dict(zip(("order_id", "warehouse_id", "person_id", "email"), rows[0]))


def ids(world):
    return {r["id"] for rows in world["tables"].values() for r in rows}


def check_relations(world):
    tables = world["tables"]
    index = {name: {r["id"]: r for r in rows} for name, rows in tables.items()}
    assert all(len(index[name]) == len(rows) for name, rows in tables.items())
    assert len(ids(world)) == sum(map(len, tables.values()))
    for r in tables["orders"]:
        assert r["customer_id"] in index["customers"]
    for r in tables["order_lines"]:
        assert r["order_id"] in index["orders"]
    for r in tables["shipments"]:
        assert r["order_id"] in index["orders"] and r["warehouse_id"] in index["warehouses"]
        assert all(index["order_lines"][line]["order_id"] == r["order_id"] for line in r["order_line_ids"])
    for r in tables["assignments"]:
        assert r["warehouse_id"] in index["warehouses"] and r["person_id"] in index["people"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--seed", type=Path, help="optional historical provenance and preparation checks")
    args = parser.parse_args()
    data = args.data.resolve()
    if read(data / "manifest.json")["version"] == "BR01_v4":
        from .audit_workflow import main as audit_workflow

        audit_workflow()
        return
    worlds = read(data / "private/worlds.json")
    tasks = training_tasks(data)
    traces = [json.loads(s) for s in (data / "public/training/trajectories.jsonl").read_text(encoding="utf-8").splitlines()]
    questions = [json.loads(s) for s in (data / "public/test/questions.jsonl").read_text(encoding="utf-8").splitlines()]
    annotations = read(data / "private/annotations.json")
    first_train = next(iter(tasks))
    world, task = worlds[first_train], tasks[first_train]
    for w in worlds.values():
        check_relations(w)
    initial_world_hash = hashlib.sha256(json.dumps(worlds, sort_keys=True).encode()).hexdigest()
    gold_by_task = {key: sql_gold(worlds[key], t) for key, t in tasks.items()}
    assert all(gold_by_task[key] == answer_fields(resolve(worlds[key], t)) for key, t in tasks.items())
    gold = gold_by_task[first_train]
    x_count = informative = branch_count = 0
    for trace in traces:
        key = trace.get("task_id", "training")
        trace_world, trace_task = worlds[key], tasks[key]
        assert trace["task"] == trace_task
        assert load_session(data, training=True, case=key).task == trace_task
        s = replay(trace_world, trace_task, [e["action"] for e in trace["steps"]])
        assert s.events == trace["steps"] and s.done
        assert trace["final"] == {"task_success": s.success, "points": len(s.scorer.reached),
                                  "progress": round(len(s.scorer.reached) / 11, 6),
                                  "termination_reason": s.termination_reason}
        assert sum(e["reward"] for e in s.events) == len(s.scorer.reached)
        assert all(e["reward"] >= 0 and e["progress"] == round(e["cumulative_reward"] / 11, 6) for e in s.events)
        if s.termination_reason == "submitted":
            submitted = s.events[-1]["action"]["arguments"]["answer"]
            assert s.success == all(submitted.get(k) == v for k, v in gold_by_task[key].items())
        else:
            assert len(s.events) == 32 and not s.success and s.events[-1]["action"]["tool"] != "submit_answer"
        if s.success:
            removed = set()
            for branch in annotations[trace["id"]]["branches"]:
                indices = set(branch["source_steps"])
                reduced = replay(trace_world, trace_task, [e["action"] for i, e in enumerate(s.events, 1) if i not in indices])
                assert reduced.success and len(reduced.scorer.reached) == 11
                if branch["classification"] == "X_zero_reward_removable":
                    assert all(s.events[i - 1]["reward"] == 0 for i in indices)
                    x_count += 1
                else:
                    assert branch["new_points"] > 0
                    informative += 1
                removed |= indices
                branch_count += 1
            assert replay(trace_world, trace_task, [e["action"] for i, e in enumerate(s.events, 1) if i not in removed]).success

    preparations = 0
    seed_path = args.seed or data / "private/seed.json"
    if not seed_path.exists():
        raise AssertionError("the frozen seed is required for a complete fixture audit")
    if seed_path.exists():
        seed = read(seed_path)
        assert read(data / "manifest.json")["seed_sha256"] == hashlib.sha256(seed_path.read_bytes()).hexdigest()
        for trace in traces:
            if "task_id" in trace or not trace["final"]["task_success"]:
                continue
            for prep in seed["old_plan_structure"][trace["id"]]["preparation_steps"]:
                assert trace["steps"][prep["source_step"] - 1]["reward"] == 1
                actions = [e["action"] for i, e in enumerate(trace["steps"], 1) if i != prep["source_step"]]
                try:
                    replay(world, task, actions)
                except AssertionError:
                    preparations += 1
                else:
                    raise AssertionError("claimed necessary ID query was removable")

    plans = []
    for test in questions:
        w, t = worlds[test["id"]], test["task"]
        assert all(ids(worlds[key]).isdisjoint(ids(w)) for key in tasks)
        expected = sql_gold(w, t)
        for broad in (False, True):
            s = execute(Session(w, t, 14), broad=broad)
            assert s.success and len(s.scorer.reached) == 11
            assert s.events[-1]["action"]["arguments"]["answer"] == expected
            assert all(not ({"reward", "progress", "cumulative_reward", "task_success", "new_milestones"} & public_event(e).keys()) for e in s.events)
            plans.append({"id": test["id"], "broad": broad, "calls": len(s.events), "success": True})
        # Reference plan remains correct when row order and opaque IDs change.
        shuffled = copy.deepcopy(w)
        rng = random.Random(20261103)
        for rows in shuffled["tables"].values():
            rng.shuffle(rows)
        mapping = {ident: "opaque_" + hashlib.sha256(ident.encode()).hexdigest()[:20] for ident in ids(w)}

        def rename(value):
            if isinstance(value, dict):
                return {k: rename(v) for k, v in value.items()}
            if isinstance(value, list):
                return [rename(v) for v in value]
            return mapping.get(value, value) if isinstance(value, str) else value

        renamed = rename(shuffled)
        rs = execute(Session(renamed, t, 14))
        assert rs.success and rs.events[-1]["action"]["arguments"]["answer"] == sql_gold(renamed, t)
        nuisance = copy.deepcopy(w)
        for r in nuisance["tables"]["customers"]:
            r["default_warehouse_id"] = next(v["id"] for v in nuisance["tables"]["warehouses"] if v["id"] != r["default_warehouse_id"])
        for r in nuisance["tables"]["warehouses"]:
            r["manager_person_id"] = next(p["id"] for p in nuisance["tables"]["people"] if p["id"] != r["manager_person_id"])
        assert sql_gold(nuisance, t) == expected and execute(Session(nuisance, t, 14)).success
        changed_duty = copy.deepcopy(w)
        g = resolve(w, t)
        assignment = next(r for r in changed_duty["tables"]["assignments"] if r["id"] == g["assignment_id"])
        assignment["person_id"] = next(p["id"] for p in changed_duty["tables"]["people"] if p["id"] != g["person_id"])
        assert sql_gold(changed_duty, t)["person_id"] != expected["person_id"]
        assert execute(Session(changed_duty, t, 14)).success
        changed_warehouse = copy.deepcopy(w)
        shipment = next(r for r in changed_warehouse["tables"]["shipments"] if r["id"] == g["shipment_id"])
        shipment["warehouse_id"] = next(r["id"] for r in changed_warehouse["tables"]["warehouses"] if r["id"] != g["warehouse_id"])
        assert sql_gold(changed_warehouse, t)["warehouse_id"] != expected["warehouse_id"]
        assert execute(Session(changed_warehouse, t, 14)).success

    clean = execute(Session(world, task, 32, training=True))
    broad = execute(Session(world, task, 32, training=True), broad=True)
    noisy = execute(Session(world, task, 32, training=True), noise=True)
    assert len(clean.events) == 7 and len(broad.events) == 9 and len(noisy.events) == 9
    assert clean.events[1]["reward"] == 2 and broad.events[1]["reward"] == 1 and broad.events[2]["reward"] == 1
    assert noisy.events[5]["reward"] == noisy.events[6]["reward"] == 0
    assert clean.scorer.reached == broad.scorer.reached == noisy.scorer.reached
    almost = replay(world, task, [e["action"] for e in clean.events[:-1]])
    repeat = almost.step(clean.events[-2]["action"]["tool"], clean.events[-2]["action"]["arguments"])
    assert repeat["reward"] == 0
    wrong = dict(gold, email="wrong@example.invalid")
    last = almost.step("submit_answer", {"answer": wrong})
    assert not almost.success and last["cumulative_reward"] == 10 and last["reward"] == 0
    guess = Session(world, task, 32, training=True)
    assert guess.step("submit_answer", {"answer": gold})["reward"] == 1 and guess.success
    exhausted = Session(world, task, 3)
    for _ in range(3):
        assert exhausted.step("unknown", {})["reward"] == 0
    assert exhausted.done and not exhausted.success
    try:
        exhausted.step("unknown", {})
    except RuntimeError:
        pass
    else:
        raise AssertionError("call accepted after termination")
    denied = Session(world, task, 32)
    assert not denied.step("get_order", {"order_id": resolve(world, task)["order_id"]})["observation"]["ok"]
    denied.step("search_customers", {"name": task["inputs"]["customer_name"], "region": task["inputs"]["region"]})
    customer_id = resolve(world, task)["customer_id"]
    assert not denied.step("list_orders", {"customer_id": customer_id, "limit": True})["observation"]["ok"]
    assert not denied.step("list_orders", {"customer_id": customer_id, "invented_filter": 1})["observation"]["ok"]
    a = {"valid_from": "2026-11-03T09:00:00+08:00", "valid_to": "2026-11-03T10:00:00+08:00"}
    assert active(a, a["valid_from"]) and not active(a, a["valid_to"]) and active(a, "2026-11-03T01:30:00Z")

    root = Path(__file__).resolve().parent.parent
    test_session = load_session(data, case=questions[0]["id"])
    execute(test_session)
    payload = "\n".join(json.dumps(e["action"]) for e in test_session.events) + "\n"
    child = subprocess.run([sys.executable, "-m", "business_trace_env.serve", "--data", str(data), "--case", questions[0]["id"]], input=payload, cwd=root, text=True, encoding="utf-8", capture_output=True, check=True)
    public = [json.loads(line) for line in child.stdout.splitlines()]
    assert public[-1]["done"] and len(public) == 8
    assert all(not ({"reward", "cumulative_reward", "progress", "task_success"} & e.keys()) for e in public)
    rejected = subprocess.run([sys.executable, "-m", "business_trace_env.serve", "--data", str(data), "--feedback"], cwd=root, text=True, encoding="utf-8", capture_output=True)
    assert rejected.returncode != 0 and not rejected.stdout
    bad = subprocess.run([sys.executable, "-m", "business_trace_env.serve", "--data", str(data), "--training"], input="not-json\n" * 32, cwd=root, text=True, encoding="utf-8", capture_output=True, check=True)
    assert json.loads(bad.stdout.splitlines()[-1])["termination_reason"] == "tool_call_budget_exhausted"
    assert initial_world_hash == hashlib.sha256(json.dumps(worlds, sort_keys=True).encode()).hexdigest()
    assert not any("new_milestones" in json.dumps(t) for t in traces)
    report = {"passed": True, "model_calls": 0, "training_replays": len(traces), "successes": sum(t["final"]["task_success"] for t in traces),
              "wrong_submissions": sum(not t["final"]["task_success"] and t["final"]["termination_reason"] == "submitted" for t in traces),
              "budget_failures": sum(t["final"]["termination_reason"] == "tool_call_budget_exhausted" for t in traces),
              "test_reference_and_alternative_runs": plans, "independent_sql_answers": True,
              "zero_reward_X_branches": x_count, "informative_optional_branches_reclassified": informative,
              "branch_deletion_replays": branch_count, "necessary_candidate_queries_positive": preparations,
              "row_shuffle_and_opaque_ID_checks": len(questions), "nuisance_duty_warehouse_interventions": 3 * len(questions),
              "merged_and_split_reward_equivalent": True, "repeat_and_wrong_final_checks": True,
              "invalid_calls_and_budget_checks": True, "timezone_interval_boundaries": True,
              "test_feedback_hidden_and_flag_rejected": True, "jsonl_interface": True,
              "worlds_unchanged": True, "checkpoint_names_absent_from_actor_traces": True}
    if read(data / "manifest.json")["version"] == "BR01_v3":
        from .build_contrast_fixture import contrast_audit

        order_lists = [e for t in traces for e in t["steps"] if e["action"]["tool"] == "list_orders"]
        assert len(order_lists) == len(traces)
        assert all(e["reward"] == 1 and "order_by" not in e["action"]["arguments"] for e in order_lists)
        for key in tasks:
            first_completed = {next(r["id"] for r in e["observation"]["records"] if r["status"] == "completed")
                               for t in traces if t["task_id"] == key and t["final"]["task_success"]
                               for e in t["steps"] if e["action"]["tool"] == "list_orders"}
            assert len(first_completed) == 2
        report["broad_order_candidate_queries_positive"] = len(order_lists)
        contrast = contrast_audit({key: (worlds[key], t) for key, t in tasks.items()}, traces)
        assert json.loads(json.dumps(contrast)) == read(data / "private/CONTRAST_AUDIT.json")
        report["contrast"] = contrast
    save(data, "private/OFFLINE_AUDIT.json", report)
    print(json.dumps({k: v for k, v in report.items() if k != "test_reference_and_alternative_runs"}))


if __name__ == "__main__":
    main()
