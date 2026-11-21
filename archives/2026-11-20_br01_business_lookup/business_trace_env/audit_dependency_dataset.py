"""Audit real train20 replay, initial evidence, recovery and workflow test12."""
import argparse
import copy
import hashlib
import json
import random
import subprocess
import sys
from pathlib import Path

from .audit import check_relations, ids, sql_gold
from .build_dependency_dataset import VERSION
from .core import Session, answer_fields, public_event, referenced_ids
from .dependency_identification import execute_with_context, public_contexts, recover
from .serve import load_session, read, training_tasks


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    if a.out.exists(): raise FileExistsError("fresh audit output required")
    data = a.data.resolve()
    config = read(data / "manifest.json")
    assert config["version"] == VERSION
    worlds, answers, notes = read(data / "private/worlds.json"), read(data / "private/answers.json"), read(data / "private/annotations.json")
    tasks = training_tasks(data)
    traces = [json.loads(line) for line in (data / "public/training/trajectories.jsonl").read_text(encoding="utf-8").splitlines()]
    questions = [json.loads(line) for line in (data / "public/test/questions.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(tasks) == 4 and len(traces) == 20 and len(questions) == 12
    assert len({worlds[q["id"]]["id"] for q in questions}) == 6
    all_tasks = {**tasks, **{q["id"]: q["task"] for q in questions}}
    for key, task in all_tasks.items():
        check_relations(worlds[key])
        assert answer_fields(answers[key]) == sql_gold(worlds[key], task)
    learning_ids = set().union(*(ids(worlds[k]) for k in tasks))
    test_ids = set().union(*(ids(worlds[q["id"]]) for q in questions))
    assert learning_ids.isdisjoint(test_ids)
    assert len(set().union(*(ids(worlds[k]) for k in tasks))) == sum(len(ids(worlds[k])) for k in tasks)

    branches, replays = [], []
    for t in traces:
        s = load_session(data, True, t["task_id"])
        assert s.initial(True) == t["initial"]
        assert t["synthetic"] and t["model_calls"] == 0 and not t["contains_model_reasoning"]
        for e in t["steps"]:
            result = s.step(e["action"]["tool"], e["action"]["arguments"])
            assert public_event(result, True) == e, (t["id"], e["step"])
            assert e["reward"] in (0, 1)
        f = t["final"]
        assert f == {"task_success": s.success, "full_success": s.success is True and len(s.scorer.reached) == 7,
                     "points": len(s.scorer.reached), "termination_reason": s.termination_reason, "calls": len(s.events)}
        assert sum(e["reward"] for e in s.events) == len(s.scorer.reached)
        if f["full_success"]:
            remove = {e["step"] for e in s.events if e["action"]["tool"] == "get_customer"}
            if not remove: remove = {e["step"] for e in s.events if e["action"]["tool"] == "get_warehouse"}
            assert remove and all(s.events[n-1]["reward"] == 0 for n in remove)
            reduced = load_session(data, True, t["task_id"])
            for e in s.events:
                if e["step"] not in remove: reduced.step(e["action"]["tool"], e["action"]["arguments"])
            assert reduced.success and len(reduced.scorer.reached) == 7 and len(reduced.events) < len(s.events)
            branches.append({"trajectory": t["id"], "removed_steps": sorted(remove), "reduced_calls": len(reduced.events)})
        else:
            if s.termination_reason == "tool_call_budget_exhausted": assert len(s.events) == 32
        replays.append({"id": t["id"], **f})
    assert sum(r["full_success"] for r in replays) == 15
    assert sum(r["termination_reason"] == "submitted" and not r["task_success"] for r in replays) == 4
    assert sum(r["termination_reason"] == "tool_call_budget_exhausted" for r in replays) == 1

    # Recovery recomputed using only public data, before reading test outcomes.
    recovered, recovered_cert = recover(data / "public")
    frozen_path = data / "private/RECOVERED_WORKFLOW.json"
    frozen_hash = hashlib.sha256(frozen_path.read_bytes()).hexdigest()
    cert = read(data / "private/IDENTIFIABILITY.json")
    assert recovered == read(frozen_path) == cert["workflow"]
    assert frozen_hash == cert["frozen_workflow_sha256"]
    assert json.loads(json.dumps(recovered_cert["excluded_binding_candidates"])) == cert["excluded_binding_candidates"]
    assert recovered_cert["remaining_behavior_classes"] == 1
    contexts, _ = public_contexts(data / "public")
    # Audit all permitted first-reference entrances in this concrete schema.
    for key, ctx in contexts.items():
        g, table = answers[key], worlds[key]["tables"]
        assert all(r["warehouse_id"] != g["warehouse_id"] for r in table["shipments"] if r["id"] != g["shipment_id"])
        assert [r["id"] for r in table["assignments"] if r["person_id"] == g["person_id"]] == [g["assignment_id"]]
        manager_holders = [r["id"] for r in table["warehouses"] if r["manager_person_id"] == g["person_id"]]
        assert manager_holders == ([] if ctx["condition"] % 2 else [g["warehouse_id"]])
        assert all(not referenced_ids(v) for v in tasks[key]["inputs"].values())

    test_rows, negative = [], []
    rng = random.Random(20261106)
    for q in questions:
        key, task = q["id"], q["task"]
        s = load_session(data, case=key)
        assert s.initial(False) == read(data / "public/test/initial" / (key + ".json"))
        assert s.initial_achievements == set(notes["test"][key]["initial_achievements"])
        assert s.gold["email"] not in json.dumps(s.initial(False), ensure_ascii=False)
        frozen_world = copy.deepcopy(s.world)
        execute_with_context(s, recovered)
        assert s.success and len(s.scorer.reached) == 7
        assert len(s.events) == notes["test"][key]["minimum_calls"] == 7 - len(s.initial_achievements)
        assert sum(e["reward"] for e in s.events) == len(s.events)
        assert s.events[-1]["cumulative_reward"] == len(s.events)
        assert s.events[-1]["progress"] == 1
        assert s.world == frozen_world
        assert all(not ({"reward", "cumulative_reward", "progress", "task_success", "new_milestones"} & public_event(e).keys()) for e in s.events)
        test_rows.append({"id": key, "initial_points": len(s.initial_achievements), "new_points": len(s.events),
                          "calls": len(s.events), "full_success": True, "actual_actions": [e["action"] for e in s.events]})
        if notes["test"][key]["paired_with"]:
            parent = notes["test"][key]["paired_with"]
            assert worlds[key] == worlds[parent]
            parent_task = next(v["task"] for v in questions if v["id"] == parent)
            assert task["inputs"] == parent_task["inputs"] and task["request"] == parent_task["request"]
        shuffled = copy.deepcopy(worlds[key])
        for rows in shuffled["tables"].values(): rng.shuffle(rows)
        from .catalog import DEPENDENCY_CONTRACT
        from .scoring import DEPENDENCY_SCHEME
        shuffled_s = Session(shuffled, task, 14, progress_scheme=DEPENDENCY_SCHEME, tool_contract=DEPENDENCY_CONTRACT)
        execute_with_context(shuffled_s, recovered)
        assert shuffled_s.success and len(shuffled_s.events) == len(s.events)
        for disabled in notes["test"][key]["disabled_tools"]:
            fresh = load_session(data, case=key)
            advertised = {x["function"]["name"] for x in fresh.initial()["tools"]}
            assert disabled not in advertised
            bad = fresh.step(disabled, {})
            assert not bad["observation"]["ok"] and bad["reward"] == 0
            execute_with_context(fresh, recovered)
            assert fresh.success and len(fresh.events) == len(s.events) + 1
            negative.append({"id": key, "type": "unlisted_optional_tool", "tool": disabled, "event": bad})
    assert hashlib.sha256(frozen_path.read_bytes()).hexdigest() == frozen_hash

    # Invalid but real initial rows cannot be asserted to be target rows.
    task = copy.deepcopy(next(q["task"] for q in questions if q["id"] == "WF09"))
    row = task["initial_records"]["additional_records"].pop()
    task["initial_records"]["validated_target_records"].append(row)
    try:
        Session(worlds["WF09"], task, 14, progress_scheme=DEPENDENCY_SCHEME, tool_contract=DEPENDENCY_CONTRACT)
        raise AssertionError("wrong validated target accepted")
    except ValueError as exc: assert "not a target" in str(exc)
    task = copy.deepcopy(next(q["task"] for q in questions if q["id"] == "WF06"))
    task["initial_records"]["validated_target_records"][0]["record"]["name"] = "forged"
    try:
        Session(worlds["WF06"], task, 14, progress_scheme=DEPENDENCY_SCHEME, tool_contract=DEPENDENCY_CONTRACT)
        raise AssertionError("forged row accepted")
    except ValueError as exc: assert "does not match" in str(exc)

    # Show directly that each additional business chain is a real wrong binding.
    def entries(s, table):
        bundle = s.task["initial_records"]
        return [x["record"] for section in bundle.values() for x in section if x["table"] == table]
    for key in ("WF07", "WF08", "WF09", "WF10"):
        s = load_session(data, case=key)
        initial_points = len(s.scorer.reached)
        order = entries(s, "orders")[0]
        if key in ("WF08", "WF10"):
            person = entries(s, "people")[0]
            warehouse = entries(s, "shipments")[0]["warehouse_id"]
        else:
            warehouse = entries(s, "warehouses")[0]["id"] if key == "WF07" else entries(s, "shipments")[0]["warehouse_id"]
            e = s.step("list_assignments", {"warehouse_id": warehouse, "role": "warehouse_outbound_duty", "at": s.task["inputs"]["at"]})
            assert e["observation"]["ok"] and e["reward"] == 0
            assignment = e["observation"]["records"][0]
            e = s.step("get_person", {"person_id": assignment["person_id"]})
            assert e["observation"]["ok"] and e["reward"] == 0
            person = e["observation"]["record"]
        s.step("submit_answer", {"answer": {"order_id": order["id"], "warehouse_id": warehouse, "person_id": person["id"], "email": person["work_email"]}})
        assert s.success is False and len(s.scorer.reached) == initial_points
        negative.append({"id": key, "type": "reuse_wrong_business_chain", "goal_success": False, "initial_points": initial_points, "new_points": 0})

    # Requeries are legal but extra; a bare missing reference really fails.
    for key, tool, arg, table in [("WF02", "get_customer", "customer_id", "customers"),
                                  ("WF04", "get_order_line", "line_id", "order_lines"),
                                  ("WF06", "get_assignment", "assignment_id", "assignments")]:
        s = load_session(data, case=key)
        e = s.step(tool, {arg: entries(s, table)[0]["id"]})
        assert e["observation"]["ok"] and e["reward"] == e["cumulative_reward"] == 0
        execute_with_context(s, recovered)
        assert s.success and len(s.events) == notes["test"][key]["minimum_calls"] + 1
        negative.append({"id": key, "type": "unnecessary_requery", "extra_calls": 1})
    s = load_session(data, case="WF03")
    e = s.step("list_line_shipments", {})
    assert not e["observation"]["ok"] and e["reward"] == 0
    execute_with_context(s, recovered)
    assert s.success
    negative.append({"id": "WF03", "type": "missing_line_then_recovery", "extra_calls": 1})
    # WF01/WF05 have no goal-person information before relevant tools.
    for key, tool in [("WF01", "list_orders"), ("WF05", "get_person")]:
        s = load_session(data, case=key)
        e = s.step(tool, {})
        assert not e["observation"]["ok"] and e["reward"] == 0
        negative.append({"id": key, "type": "missing_required_input", "event": e})

    s = load_session(data, case="WF12")
    execute_with_context(s, recovered)
    payload = "".join(json.dumps(e["action"]) + "\n" for e in s.events)
    child = subprocess.run([sys.executable, "-B", "-m", "business_trace_env.serve", "--data", str(data), "--case", "WF12"],
        input=payload, capture_output=True, text=True, encoding="utf-8", cwd=Path(__file__).resolve().parent.parent, check=True)
    visible = [json.loads(x) for x in child.stdout.splitlines()]
    assert len(visible) == 3 and visible[-1]["done"]
    assert all(not ({"reward", "cumulative_reward", "progress", "task_success", "new_milestones"} & e.keys()) for e in visible)
    assert "get_warehouse" not in {x["function"]["name"] for x in visible[0]["tools"]}
    report = {"passed": True, "scope": "approved bounded workflow family plus public local selection rules",
        "actual_training_replays": replays, "training_steps": sum(r["calls"] for r in replays),
        "successful_demonstrations_with_deleted_redundancy": branches, "training_test_ID_disjoint": True,
        "independent_SQL_all_worlds": True, "paired_worlds_verified": True,
        "certificate": {"status": "PROVEN_WITHIN_DECLARED_SCOPE", "public_feedback_behavior_classes": 1,
            "policy_frozen_from_public_training_only": True, "policy_sha256": frozen_hash,
            "all_real_feedback_replayed": True, "reference_availability_lower_bounds_verified": True,
            "new_test_cases_full_pass": 12, "test_answers_not_used_to_select_policy": True,
            "not_a_guarantee_of_model_learning": True},
        "test_executions": test_rows, "test_negative_witnesses": negative,
        "initial_forgery_rejected": True, "test_feedback_hidden": True,
        "initial_points_not_new_reward": True, "all_case_minimum_costs_verified_within_full_process_rubric": True,
        "model_calls": 0, "HTTP_calls": 0}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"passed": True, "train20_replayed": 20, "test12_frozen_recovered_policy_passed": 12,
        "training_steps": report["training_steps"], "negative_controls": len(negative), "redundancy_deletions": len(branches),
        "certificate": report["certificate"]["status"], "model_calls": 0}))


if __name__ == "__main__": main()
