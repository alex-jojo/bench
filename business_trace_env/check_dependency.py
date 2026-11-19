"""Offline contract checks on existing worlds; creates no learning trajectories."""
import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path

from .audit import sql_gold
from .catalog import DEPENDENCY_CONTRACT, LEGACY_CONTRACT, tool_schema
from .core import answer_fields, public_event, timestamp
from .reference import execute
from .scoring import DEPENDENCY_SCHEME
from .serve import environment_settings, load_session, read, training_tasks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True, help="existing v4 worlds, read only")
    parser.add_argument("--out", type=Path, required=True, help="JSON check report, not a trajectory pack")
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError("preserve prior check reports")
    checks = []

    def fresh(case="T1", profile="dependency"):
        return load_session(args.data, training=True, case=case, profile=profile)

    def call(s, tool, **a):
        event = s.step(tool, a)
        assert event["observation"].get("ok"), event
        return event, event["observation"]

    def start(s):
        i = s.task["inputs"]
        _, o = call(s, "search_customers", name=i["customer_name"], region=i["region"])
        customer = o["records"][0]
        _, o = call(s, "list_orders", customer_id=customer["id"])
        order = max((r for r in o["records"] if r["status"] == "completed"), key=lambda r: timestamp(r["placed_at"]))
        return customer, order

    def line_and_shipment(s, order):
        _, o = call(s, "list_order_lines", order_id=order["id"], sku=s.task["inputs"]["sku"])
        line = o["records"][0]
        if s.tool_contract == DEPENDENCY_CONTRACT:
            _, o = call(s, "list_line_shipments", line_id=line["id"], purpose="fulfilment", valid_only=True)
        else:
            _, o = call(s, "list_shipments", order_id=order["id"], order_line_id=line["id"], purpose="fulfilment", valid_only=True)
        return line, o["records"][0]

    def duty(s, warehouse):
        event, o = call(s, "list_assignments", warehouse_id=warehouse,
                        role="warehouse_outbound_duty", at=s.task["inputs"]["at"])
        return event, o["records"][0]

    def person(s, ident):
        event, o = call(s, "get_person", person_id=ident)
        return event, o["record"]

    def submit(s, order, warehouse, p):
        return call(s, "submit_answer", answer={"order_id": order["id"], "warehouse_id": warehouse,
                                                "person_id": p["id"], "email": p["work_email"]})[0]

    assert environment_settings({}, "dependency") == (DEPENDENCY_SCHEME, DEPENDENCY_CONTRACT)
    legacy = fresh(profile="dataset")
    assert legacy.tool_contract == LEGACY_CONTRACT
    assert legacy.initial()["tools"] == tool_schema() == read(args.data / "public/tools.json")
    assert "environment_contract" not in legacy.initial()
    s = fresh()
    schema = {t["function"]["name"]: t["function"] for t in s.initial(True)["tools"]}
    assert "list_shipments" not in schema and "list_line_shipments" in schema
    assert schema["list_line_shipments"]["parameters"]["required"] == ["line_id"]
    checks.append("profile_and_public_schema_are_versioned")

    for name, a, error in [("list_shipments", {"order_id": "not-observed"}, "unknown tool"),
                           ("list_line_shipments", {}, "missing arguments"),
                           ("list_line_shipments", {"line_id": s.gold["line_id"]}, "unobserved ID")]:
        event = s.step(name, a)
        assert not event["observation"]["ok"] and error in event["observation"]["error"]
        assert event["reward"] == 0
    assert len(s.events) == 3 and s.gold["line_id"] not in s.known_ids
    execute(s)
    assert s.success and len(s.scorer.reached) == 7
    checks.append("line_reference_missing_unknown_and_removed_bypass_then_recovery")

    # Target E/F may legitimately precede C/D when the observed default is actual.
    for profile, expected in [("dependency", 7), ("dataset", 5)]:
        s = fresh(profile=profile)
        customer, order = start(s)
        e, assignment = duty(s, customer["default_warehouse_id"])
        f, p = person(s, assignment["person_id"])
        assert (e["reward"], f["reward"]) == ((1, 1) if profile == "dependency" else (0, 0))
        _, shipment = line_and_shipment(s, order)
        submit(s, order, shipment["warehouse_id"], p)
        assert s.success and len(s.scorer.reached) == expected
    checks.append("early_true_target_scores_without_prefix_and_v4_stays_unchanged")

    for case, manager_reward in [("T1", 1), ("T3", 0)]:
        s = fresh(case)
        _, order = start(s)
        _, shipment = line_and_shipment(s, order)
        _, o = call(s, "get_warehouse", warehouse_id=shipment["warehouse_id"])
        event, manager = person(s, o["record"]["manager_person_id"])
        assert event["reward"] == manager_reward
        _, assignment = duty(s, shipment["warehouse_id"])
        if manager_reward:
            submit(s, order, shipment["warehouse_id"], manager)
        else:
            _, p = person(s, assignment["person_id"])
            submit(s, order, shipment["warehouse_id"], p)
        assert s.success and len(s.scorer.reached) == 7
    checks.append("identical_person_values_score_identically_and_wrong_manager_stays_legal")

    answers = []
    for w_first in (True, False):
        s = fresh("T3")
        _, order = start(s)
        _, shipment = line_and_shipment(s, order)
        if w_first:
            assert call(s, "get_warehouse", warehouse_id=shipment["warehouse_id"])[0]["reward"] == 0
        _, assignment = duty(s, shipment["warehouse_id"])
        if not w_first:
            assert call(s, "get_warehouse", warehouse_id=shipment["warehouse_id"])[0]["reward"] == 0
        _, p = person(s, assignment["person_id"])
        answers.append(submit(s, order, shipment["warehouse_id"], p)["action"]["arguments"]["answer"])
        assert len(s.scorer.reached) == 7
    assert answers[0] == answers[1]
    checks.append("warehouse_profile_and_assignment_have_no_fake_order")

    s = fresh("T2")
    customer, order = start(s)
    line, shipment = line_and_shipment(s, order)
    assert customer["default_warehouse_id"] != shipment["warehouse_id"]
    event, assignment = duty(s, customer["default_warehouse_id"])
    assert event["reward"] == 0
    event, p = person(s, assignment["person_id"])
    assert event["reward"] == 0
    submit(s, order, shipment["warehouse_id"], p)
    assert s.success is False and len(s.scorer.reached) == 4
    checks.append("wrong_warehouse_chain_returns_real_records_without_target_credit")

    s = fresh()
    _, order = start(s)
    _, o = call(s, "list_order_lines", order_id=order["id"])
    lines = o["records"]
    target_line = next(r for r in lines if r["sku"] == s.task["inputs"]["sku"])
    wrong_line = next(r for r in lines if r["id"] != target_line["id"])
    event, o = call(s, "list_line_shipments", line_id=wrong_line["id"])
    assert event["reward"] == 0
    assert all(wrong_line["id"] in r["order_line_ids"] and r["order_id"] == wrong_line["order_id"] for r in o["records"])
    event, o = call(s, "list_line_shipments", line_id=target_line["id"], purpose="fulfilment", valid_only=True)
    assert event["reward"] == 1
    assert all(target_line["id"] in r["order_line_ids"] for r in o["records"])
    assert call(s, "get_shipment", shipment_id=o["records"][0]["id"])[0]["reward"] == 0
    checks.append("line_scoped_query_returns_only_its_order_line_and_repeats_score_zero")

    s = fresh()
    start(s)
    missing = s.step("get_person", {})
    assert not missing["observation"]["ok"] and missing["reward"] == 0
    execute(s)
    assert missing["reward"] == 0 and len(s.scorer.reached) == 7
    checks.append("failed_attempt_is_not_retrospectively_credited")

    s = fresh()
    customer, order = start(s)
    while not s.done:
        event, _ = call(s, "get_customer", customer_id=customer["id"])
        assert event["reward"] == 0
    assert len(s.events) == 32 and s.termination_reason == "tool_call_budget_exhausted"
    checks.append("valid_zero_progress_loop_uses_real_budget")

    reference_count = 0
    questions = [json.loads(line) for line in (args.data / "public/test/questions.jsonl").read_text(encoding="utf-8").splitlines()]
    cases = [(True, k) for k in training_tasks(args.data)] + [(False, q["id"]) for q in questions]
    for training, case in cases:
        for broad in (False, True):
            s = load_session(args.data, training, case, profile="dependency")
            frozen_world = copy.deepcopy(s.world)
            execute(s, broad=broad)
            assert s.success and len(s.scorer.reached) == 7
            assert answer_fields(s.gold) == sql_gold(s.world, s.task)
            assert s.world == frozen_world
            assert all(e["reward"] in (0, 1) for e in s.events)
            assert all(not ({"reward", "cumulative_reward", "progress", "task_success", "new_milestones"} & public_event(e).keys()) for e in s.events)
            reference_count += 1
    checks.append("all_existing_worlds_exact_and_candidate_references_match_independent_SQL")

    s = load_session(args.data, case="Q09", profile="dependency")
    execute(s)
    payload = "".join(json.dumps(e["action"]) + "\n" for e in s.events)
    child = subprocess.run([sys.executable, "-B", "-m", "business_trace_env.serve", "--data", str(args.data.resolve()),
                            "--profile", "dependency", "--case", "Q09"], input=payload, capture_output=True,
                           text=True, encoding="utf-8", cwd=Path(__file__).resolve().parent.parent, check=True)
    visible = [json.loads(line) for line in child.stdout.splitlines()]
    assert visible[0]["environment_contract"]["tools"] == DEPENDENCY_CONTRACT
    assert len(visible) == 8 and visible[-1]["done"]
    assert all(not ({"reward", "cumulative_reward", "progress", "task_success", "new_milestones"} & e.keys()) for e in visible)
    checks.append("dependency_JSONL_profile_and_hidden_test_feedback")

    report = {"passed": True, "source": "offline_contract_checks_existing_worlds",
              "checks": checks, "check_count": len(checks), "reference_checks": reference_count,
              "new_learning_trajectories": 0, "new_worlds": 0, "model_calls": 0, "HTTP_calls": 0}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=True))


if __name__ == "__main__":
    main()
