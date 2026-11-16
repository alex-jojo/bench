"""Finite-scope certificate and workflow recovery from PUBLIC training only."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

from .core import active, timestamp
from .scoring import TABLES, WORKFLOW_ACTIONS


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def public_contexts(public):
    tasks = read(public / "training/tasks.json")
    traces = [json.loads(line) for line in (public / "training/trajectories.jsonl").read_text(encoding="utf-8").splitlines()]
    db = {k: {table: {} for table in set(TABLES.values())} for k in tasks}
    for trace in traces:
        for event in trace["steps"]:
            obs, table = event["observation"], TABLES.get(event["action"]["tool"])
            if obs.get("ok") and table:
                rows = obs.get("records", [obs["record"]] if "record" in obs else [])
                for row in rows:
                    previous = db[trace["task_id"]][table].setdefault(row["id"], row)
                    assert previous == row, "snapshot facts changed between attempts"
    contexts = {}
    def one(rows):
        assert len(rows) == 1, rows
        return rows[0]
    for key, task in tasks.items():
        t, i = db[key], task["inputs"]
        customer = one([r for r in t["customers"].values() if r["name"] == i["customer_name"] and r["region"] == i["region"]])
        eligible = [r for r in t["orders"].values() if r["customer_id"] == customer["id"] and r["status"] == "completed"]
        order = max(eligible, key=lambda r: timestamp(r["placed_at"]))
        line = one([r for r in t["order_lines"].values() if r["order_id"] == order["id"] and r["sku"] == i["sku"]])
        shipment = one([r for r in t["shipments"].values() if r["order_id"] == order["id"] and line["id"] in r["order_line_ids"] and r["purpose"] == "fulfilment" and r["status"] not in {"cancelled", "superseded"}])
        duty = one([r for r in t["assignments"].values() if r["warehouse_id"] == shipment["warehouse_id"] and r["role"] == "warehouse_outbound_duty" and active(r, i["at"])])
        warehouse = t["warehouses"][shipment["warehouse_id"]]
        w = customer["default_warehouse_id"] != shipment["warehouse_id"]
        p = warehouse["manager_person_id"] != duty["person_id"]
        contexts[key] = {"table": t, "inputs": i, "customer": customer, "order": order, "line": line,
                         "shipment": shipment, "duty": duty, "warehouse": warehouse, "condition": int(w) * 2 + int(p)}
    assert {c["condition"] for c in contexts.values()} == {0, 1, 2, 3}
    return contexts, traces


def candidate_targets(ctx, h):
    c, t, i = ctx["condition"], ctx["table"], ctx["inputs"]
    wid = ctx["shipment"]["warehouse_id"] if h[0][c] else ctx["customer"]["default_warehouse_id"]
    candidates = [r for r in t["assignments"].values() if r["warehouse_id"] == wid and r["role"] == "warehouse_outbound_duty" and active(r, i["at"])]
    assert len(candidates) == 1
    pid = ctx["duty"]["person_id"] if h[1][c] else ctx["warehouse"]["manager_person_id"]
    person = t["people"][pid]
    targets = {"customers": ("A", ctx["customer"]["id"]), "orders": ("B", ctx["order"]["id"]),
               "order_lines": ("C", ctx["line"]["id"]), "shipments": ("D", ctx["shipment"]["id"]),
               "assignments": ("E", candidates[0]["id"]), "people": ("F", pid)}
    answer = {"order_id": ctx["order"]["id"], "warehouse_id": wid, "person_id": pid, "email": person["work_email"]}
    return targets, answer


def incompatibility(ctx, trace, h):
    targets, answer = candidate_targets(ctx, h)
    reached, outcome = set(), None
    for e in trace["steps"]:
        before = set(reached)
        a, obs = e["action"], e["observation"]
        table = TABLES.get(a["tool"])
        if obs.get("ok"):
            if table in targets:
                label, ident = targets[table]
                rows = obs.get("records", [obs["record"]] if "record" in obs else [])
                matching = [r for r in rows if r["id"] == ident]
                if matching and (label != "F" or matching[0].get("work_email") == answer["email"]): reached.add(label)
            if a["tool"] == "submit_answer":
                outcome = all(a["arguments"]["answer"].get(k) == v for k, v in answer.items())
                if outcome: reached.add("G")
        if e.get("termination_reason") == "tool_call_budget_exhausted": outcome = False
        predicted = {"reward": len(reached - before), "cumulative_reward": len(reached), "progress": round(len(reached) / 7, 6)}
        for field, value in predicted.items():
            if e[field] != value:
                return {"trajectory": trace["id"], "step": e["step"], "field": field, "observed": e[field], "predicted": value}
        if "task_success" in e and e["task_success"] != outcome:
            return {"trajectory": trace["id"], "step": e["step"], "field": "task_success", "observed": e["task_success"], "predicted": outcome}
    if trace["final"]["task_success"] != outcome or trace["final"]["points"] != len(reached):
        return {"trajectory": trace["id"], "field": "final"}
    return None


def recover(public):
    """Does not read private worlds, saved gold, test records, or test answers."""
    contexts, traces = public_contexts(public)
    functions = list(itertools.product((0, 1), repeat=4))
    remaining, excluded = [], []
    for h in itertools.product(functions, repeat=2):
        witness = next((v for t in traces if (v := incompatibility(contexts[t["task_id"]], t, h)) is not None), None)
        if witness is None: remaining.append(h)
        else: excluded.append({"warehouse_table": h[0], "person_table": h[1], "witness": witness})
    assert remaining
    signatures = {tuple(tuple(candidate_targets(contexts[k], h)[1].values()) for k in sorted(contexts)) for h in remaining}
    assert len(signatures) == 1, "training does not identify target behavior"
    # Pick a constant representative only if it survived actual feedback.
    constants = [h for h in remaining if len(set(h[0])) == len(set(h[1])) == 1]
    assert len(constants) == 1, "no unique simplest constant binding representation"
    selected = constants[0]
    masks, mask_witnesses = {}, {}
    for role, tool in [("X", "get_customer"), ("W", "get_warehouse")]:
        kept, rejected = [], []
        for mask in itertools.product((False, True), repeat=4):
            bad = next((t for t in traces if t["final"]["full_success"] and mask[contexts[t["task_id"]]["condition"]]
                        and not any(e["action"]["tool"] == tool for e in t["steps"])), None)
            if bad is None: kept.append(mask)
            else: rejected.append({"required_condition_mask": mask, "counterexample": bad["id"]})
        assert kept == [(False,) * 4]
        masks[role], mask_witnesses[role] = kept, rejected
    prior = {n: {"E": [], "F": []} for n in range(4)}
    for t in traces:
        if not t["final"]["full_success"]: continue
        seen = set()
        for e in t["steps"]:
            tool, obs = e["action"]["tool"], e["observation"]
            if obs.get("ok"):
                if tool == "get_customer": seen.add("X")
                if tool == "get_warehouse": seen.add("W")
            if e["reward"] == 1:
                targets, _ = candidate_targets(contexts[t["task_id"]], selected)
                table = TABLES.get(tool)
                label = targets[table][0] if table in targets else "G"
                if label in ("E", "F"):
                    prior[contexts[t["task_id"]]["condition"]][label].append({"before": sorted(seen), "trajectory": t["id"], "step": e["step"]})
                seen.add(label)
    predecessor = {}
    for c in range(4):
        w, p = bool(c // 2), bool(c % 2)
        expected = {"E": {"A"} | ({"B", "C", "D"} if w else set()),
                    "F": {"A"} | ({"B", "C", "D"} if w else set()) | ({"E"} if p else set())}
        predecessor[str(c)] = {}
        for role in ("E", "F"):
            events = prior[c][role]
            intersection = set.intersection(*(set(e["before"]) for e in events))
            assert intersection == expected[role], (c, role, intersection, expected[role])
            atoms = set(WORKFLOW_ACTIONS[:-1]) | {"X", "W"}
            atoms.remove(role)
            exclusions = {a: next((e for e in events if a not in e["before"]), None) for a in atoms - intersection}
            assert all(exclusions.values())
            predecessor[str(c)][role] = {"allowed_extra_AND_atoms": sorted(intersection),
                "remaining_AND_masks": 2 ** len(intersection), "excluded_atom_witnesses": exclusions,
                "equivalence_basis": "remaining atoms are already implied by public observed-reference availability in this condition; initial valid records count as already available"}
    policy = {"version": "public_training_recovered_v1", "warehouse_source": "fulfilment" if selected[0][0] else "customer_default",
              "person_source": "duty" if selected[1][0] else "manager", "X_required": False, "W_required": False,
              "reuse_valid_initial_records": True, "known_local_selection_rules": "shared public COMMON_RULES.md"}
    read_files = [public / "tools.json", public / "COMMON_RULES.md", public / "training/tasks.json", public / "training/trajectories.jsonl"]
    certificate = {"status": "TRAINING_PUBLIC_FEEDBACK_FACTORS_VERIFIED_WITHIN_DECLARED_SCOPE",
        "reads_no_private_worlds_or_tests": True,
        "public_inputs": {str(p.relative_to(public)): hashlib.sha256(p.read_bytes()).hexdigest() for p in read_files},
        "source_truth_table_pairs": 256, "remaining_expressions": len(remaining), "remaining_behavior_classes": len(signatures),
        "excluded_binding_candidates": excluded, "binding_positive_feedback_cannot_be_rescued_by_extra_AND_gates": True,
        "conditional_step_requirement_masks": masks, "conditional_step_counterexamples": mask_witnesses,
        "conditioned_E_F_AND_predecessors": predecessor,
        "scope": {"source_guards": ["warehouse equality", "actual-warehouse manager/duty equality"],
                  "extra_constraints": "conditional X/W requirements and monotone AND target-acquisition predecessors; public reference rules fixed",
                  "local_selection_rules": "public, not claimed learned", "ID_specific_rules": False,
                  "arbitrary_OR_or_new_guards": False},
        "model_calls": 0, "workflow": policy,
        "pending_independent_checks": ["actual backend replay of all public events", "initial-context reference-availability invariants", "new-task execution with frozen policy"]}
    return policy, certificate


def execute_with_context(session, policy):
    """Execute using only task, initial records and actual observations; no gold."""
    i = session.task["inputs"]
    tables = {k: {} for k in set(TABLES.values())}
    initial = session.task.get("initial_records", {})
    for entries in initial.values():
        for item in entries: tables[item["table"]][item["record"]["id"]] = item["record"]
    def call(tool, **a):
        e = session.step(tool, a)
        o = e["observation"]
        if not o.get("ok"): raise ValueError(o)
        table = TABLES.get(tool)
        if table:
            for r in o.get("records", [o["record"]] if "record" in o else []): tables[table][r["id"]] = r
        return o
    def choose(table, condition):
        rows = [r for r in tables[table].values() if condition(r)]
        if len(rows) > 1: raise ValueError("ambiguous initial target")
        return rows[0] if rows else None
    c = choose("customers", lambda r: r["name"] == i["customer_name"] and r["region"] == i["region"])
    if c is None: c = call("search_customers", name=i["customer_name"], region=i["region"])["records"][0]
    o = choose("orders", lambda r: r["customer_id"] == c["id"] and r["status"] == "completed")
    if o is None: o = call("list_orders", customer_id=c["id"], status="completed", order_by="placed_at", descending=True, limit=1)["records"][0]
    line = choose("order_lines", lambda r: r["order_id"] == o["id"] and r["sku"] == i["sku"])
    if line is None: line = call("list_order_lines", order_id=o["id"], sku=i["sku"])["records"][0]
    s = choose("shipments", lambda r: r["order_id"] == o["id"] and line["id"] in r["order_line_ids"] and r["purpose"] == "fulfilment" and r["status"] not in {"cancelled", "superseded"})
    if s is None: s = call("list_line_shipments", line_id=line["id"], purpose="fulfilment", valid_only=True)["records"][0]
    wid = s["warehouse_id"] if policy["warehouse_source"] == "fulfilment" else c["default_warehouse_id"]
    a = choose("assignments", lambda r: r["warehouse_id"] == wid and r["role"] == "warehouse_outbound_duty" and active(r, i["at"]))
    if a is None: a = call("list_assignments", warehouse_id=wid, role="warehouse_outbound_duty", at=i["at"])["records"][0]
    if policy["person_source"] == "manager":
        w = tables["warehouses"].get(wid)
        if w is None: w = call("get_warehouse", warehouse_id=wid)["record"]
        pid = w["manager_person_id"]
    else: pid = a["person_id"]
    person = tables["people"].get(pid)
    if person is None: person = call("get_person", person_id=pid)["record"]
    call("submit_answer", answer={"order_id": o["id"], "warehouse_id": wid, "person_id": person["id"], "email": person["work_email"]})
    return session


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--public", type=Path, required=True)
    p.add_argument("--workflow", type=Path, required=True)
    p.add_argument("--certificate", type=Path, required=True)
    a = p.parse_args()
    if a.workflow.exists() or a.certificate.exists(): raise FileExistsError("freeze a new recovery result")
    policy, cert = recover(a.public)
    a.workflow.parent.mkdir(parents=True, exist_ok=True)
    a.certificate.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(policy, ensure_ascii=False, indent=2) + "\n"
    a.workflow.write_bytes(text.encode("utf-8"))
    cert["frozen_workflow_sha256"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    a.certificate.write_bytes((json.dumps(cert, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({k: cert[k] for k in ("status", "source_truth_table_pairs", "remaining_expressions", "remaining_behavior_classes", "frozen_workflow_sha256", "model_calls")}))


if __name__ == "__main__": main()
