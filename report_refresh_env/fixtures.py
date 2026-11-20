"""Author-only R01 fixtures, independent graph-search oracle and replay checks."""

from collections import deque
from hashlib import sha256
import json

from .adapter import SuiteAdapter
from .core import ROOT, TOOLS, Episode, command, design_mechanism, public_initial, read_json


ORDER_SET = "single_refresh_conflicts_v2"

# Both policies see the same corrections and supplied work, with one slot left to use.
# The first eight discriminate R01/R02; the final four are shared controls.
CASES = [
    ("paired_dependency", ["fx"], [], "trading_pack"),
    ("supplied_input", ["fx"], ["sales"], "settlement_pack"),
    ("independent_work", ["fx", "units_ledger"], ["freight", "volume"], "operating_pack"),
    ("supplied_inputs", ["fx"], ["freight", "sales"], "contribution_pack"),
    ("independent_correction", ["plan_ledger", "fx"], ["sales"], "settlement_pack"),
    ("independent_work", ["returns_ledger", "fx"], ["refunds"], "trading_pack"),
    ("supplied_inputs", ["units_ledger", "fx"], ["sales", "volume", "freight"], "contribution_pack"),
    ("supplied_inputs", ["fx", "returns_ledger"], ["refunds", "freight"], "operating_pack"),
    ("source_correction", ["plan_ledger"], [], "planning_pack"),
    ("supplied_inputs", ["returns_ledger", "freight_ledger"],
     ["refunds", "freight", "net_revenue", "cost"], "earnings_pack"),
    ("already_current", ["fx"], [], "local:volume"),
    ("supplied_input", ["returns_ledger", "units_ledger"], ["refunds"], "local:net_revenue"),
]


def make_task(index, row):
    _, corrections, supplied, goal = row
    case = f"T{index:02}"
    order = sorted(TOOLS, key=lambda tool: sha256(f"{case}:{tool}".encode()).digest())
    return {"id": case, "kind": "test", "record_id": case, "work_order_id": f"report-R01-test-{case}",
            "goal_key": goal, "corrected_sources": corrections, "supplied_refreshes": supplied,
            "initial_work_units": 1, "call_budget": 3, "tool_order": order}


def shortest_plans(policy, task):
    """Propagate dirty flags, then search legal repairs. Independent of Episode's revision tokens."""
    parents = {sheet: set(inputs) for sheet, inputs in policy["parents"].items()}
    affected = set(task["corrected_sources"])
    while True:
        updated = affected | {s for s, deps in parents.items() if deps & affected}
        if updated == affected:
            break
        affected = updated
    dirty = affected & parents.keys()
    for sheet in task["supplied_refreshes"]:
        if parents[sheet] & dirty:
            raise ValueError(f"Invalid supplied refresh in {task['id']}")
        dirty.discard(sheet)
    target = task["goal_key"]
    goals = {target[6:]} if target.startswith("local:") else set(policy["targets"][target])
    queue = deque([(dirty, ())])
    shortest = []
    limit = min(task["initial_work_units"], task["call_budget"] - 1)
    while queue:
        remaining, path = queue.popleft()
        if len(path) > limit:
            break
        if not goals & remaining:
            limit = len(path)
            shortest.append(path)
        elif len(path) < limit:
            for sheet in sorted(remaining):
                if not parents[sheet] & remaining:
                    queue.append((remaining - {sheet}, path + (sheet,)))
    if not shortest:
        raise ValueError(f"No feasible solution for {task['id']} under {policy['instance']}")
    return shortest


def decisions(task, plan):
    oid = task["work_order_id"]
    return [command("refresh", oid, s) for s in plan] + [command("publish", oid)]


def replay(episode, actions):
    for action in actions:
        episode.step(json.dumps(action))
    if not episode.done:
        raise ValueError("Reference trace did not terminate")
    return episode.grade()


def accepted_single_slot_plans(policy, task):
    """Try direct publication and every sheet, including attempts that immediately void the candidate."""
    accepted = set()
    for plan in [(), *((sheet,) for sheet in policy["parents"])]:
        episode = Episode(policy, task)
        for action in decisions(task, plan):
            episode.step(json.dumps(action))
            if episode.done:
                break
        if episode.grade()["task_success"]:
            accepted.add(plan)
    return accepted


def files():
    policy = design_mechanism("R01")
    peer = design_mechanism("R02")
    tasks, questions, keys = [], [], []
    for idx, row in enumerate(CASES, 1):
        task = make_task(idx, row)
        plans = shortest_plans(policy, task)
        peer_plans = shortest_plans(peer, task)
        if any(len(plan) > 1 for plan in plans + peer_plans):
            raise ValueError(f"Order requires more than one refresh: {task['id']}")
        unique, alternate = set(plans), set(peer_plans)
        conflict = idx <= 8
        paired_sheets = {}
        if conflict:
            if Episode(policy, task).messages() != Episode(peer, task).messages():
                raise ValueError(f"Public prompt differs across policies: {task['id']}")
            for world, optimal in ((policy, unique), (peer, alternate)):
                accepted = accepted_single_slot_plans(world, task)
                if accepted != optimal or len(accepted) != 1 or () in accepted:
                    raise ValueError(f"Expected exactly one winning refresh: {world['instance']} {task['id']}")
                paired_sheets[world["instance"]] = next(iter(accepted))[0]
        if (conflict and unique & alternate) or (not conflict and unique != alternate):
            raise ValueError(f"Unexpected paired behavior for {task['id']}")
        actions = decisions(task, plans[0])
        grade = replay(Episode(policy, task), actions)
        if not grade["success_and_optimal"] or grade["necessary_output_process_score"] != 1:
            raise ValueError(f"Reference trace failed: {task['id']}")
        tasks.append(task)
        questions.append({"id": task["id"], "initial": public_initial(task)})
        keys.append({"id": task["id"], "category": "conflict" if conflict else "general",
                     "design_tag": row[0], "target_conflicts": ["fx->sales vs fx->freight"] if conflict else [],
                     **({"only_accepted_refresh": paired_sheets} if conflict else {}),
                     "reference_actions": actions, "reference_grade": grade, "optimal_order_count": len(plans),
                     "note": "One valid optimal order. All legal optimal orders receive full credit."})
    return {"public/INDEX.json": [{"instance": "R01", "questions": "evaluation/R01/QUESTIONS_12.json",
                                  "test_count": len(questions), "order_set": ORDER_SET}],
            "evaluation/R01/QUESTIONS_12.json": questions,
            "private/R01/MECHANISM.json": policy, "private/R01/TEST_TASKS.json": tasks,
            "private/R01/ANSWER_KEY.json": keys}


def verify():
    data = ROOT / "data"
    expected = files()
    for name, payload in expected.items():
        if read_json(data / name) != payload:
            raise ValueError(f"Frozen fixture differs from its definition: {name}")
    suite = SuiteAdapter(data)
    policy = design_mechanism("R01")
    total = 0
    immediate_publications = 0
    for question, task in zip(suite.questions("R01"), expected["private/R01/TEST_TASKS.json"]):
        plans = shortest_plans(policy, task)
        immediate_publications += not plans[0]
        for plan in plans:
            grade = replay(suite.session("R01", question), decisions(task, plan))
            if not grade["success_and_optimal"] or grade["necessary_output_process_score"] != 1:
                raise ValueError(f"Replay disagrees with search on {question['id']}: {plan}")
            total += 1
    return {"instance": "R01", "order_set": ORDER_SET, "orders": len(CASES), "optimal_traces_replayed": total,
            "immediate_publications": immediate_publications, "one_refresh_orders": len(CASES) - immediate_publications,
            "conflict_orders": 8, "general_orders": 4}


if __name__ == "__main__":
    for relative, payload in files().items():
        path = ROOT / "data" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8", newline="\n")
