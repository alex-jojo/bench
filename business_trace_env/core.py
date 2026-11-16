"""Read-only Python tool backend, resettable episodes, typed input and trace.

Uses no network, model, external service, database writes, or third-party package.
"""
from __future__ import annotations

import copy
from datetime import datetime

from .catalog import LEGACY_CONTRACT, DEPENDENCY_CONTRACT, catalog_for, validate, tool_schema
from .scoring import LEGACY_SCHEME, WORKFLOW_SCHEME, DEPENDENCY_SCHEME, scorer_type


def timestamp(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("timestamp must include timezone")
    return parsed


def active(row, at):
    return timestamp(row["valid_from"]) <= timestamp(at) and (row["valid_to"] is None or timestamp(at) < timestamp(row["valid_to"]))


def referenced_ids(value):
    found = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "id" or key.endswith("_id"):
                if isinstance(item, str):
                    found.add(item)
            elif key.endswith("_ids") and isinstance(item, list):
                found.update(x for x in item if isinstance(x, str))
            found |= referenced_ids(item)
    elif isinstance(value, list):
        for item in value:
            found |= referenced_ids(item)
    return found


def resolve(world, task):
    """Author-only gold from raw relations; no generation flags or saved answers."""
    tables, inputs = world["tables"], task["inputs"]

    def one(rows, label):
        if len(rows) != 1:
            raise ValueError("dataset needs exactly one " + label)
        return rows[0]

    customer = one([x for x in tables["customers"] if x["name"] == inputs["customer_name"] and x["region"] == inputs["region"]], "customer")
    orders = [x for x in tables["orders"] if x["customer_id"] == customer["id"] and x["status"] == "completed"]
    if not orders:
        raise ValueError("no completed order")
    newest = max(timestamp(x["placed_at"]) for x in orders)
    order = one([x for x in orders if timestamp(x["placed_at"]) == newest], "latest order")
    line = one([x for x in tables["order_lines"] if x["order_id"] == order["id"] and x["sku"] == inputs["sku"]], "SKU line")
    shipment = one([x for x in tables["shipments"] if x["order_id"] == order["id"] and line["id"] in x["order_line_ids"] and x["purpose"] == "fulfilment" and x["status"] not in {"cancelled", "superseded"}], "valid shipment")
    assignment = one([x for x in tables["assignments"] if x["warehouse_id"] == shipment["warehouse_id"] and x["role"] == "warehouse_outbound_duty" and active(x, inputs["at"])], "effective duty assignment")
    person = one([x for x in tables["people"] if x["id"] == assignment["person_id"]], "person")
    return {"customer_id": customer["id"], "order_id": order["id"], "line_id": line["id"],
            "shipment_id": shipment["id"], "warehouse_id": shipment["warehouse_id"],
            "assignment_id": assignment["id"], "person_id": person["id"], "email": person["work_email"]}


def answer_fields(gold):
    return {key: gold[key] for key in ("order_id", "warehouse_id", "person_id", "email")}


class Session:
    def __init__(self, world, task, budget, training=False, progress_scheme=LEGACY_SCHEME,
                 tool_contract=LEGACY_CONTRACT):
        if type(budget) is not int or budget < 1:
            raise ValueError("budget must be a positive integer")
        self.world, self.task = copy.deepcopy(world), copy.deepcopy(task)
        self.budget, self.training = budget, training
        self.gold = resolve(self.world, self.task)
        self.progress_scheme = progress_scheme
        catalog_for(tool_contract)
        self.tool_contract = tool_contract
        self.scorer = scorer_type(progress_scheme)(self.gold)
        self.known_ids = referenced_ids(self.task["inputs"])
        available = set(catalog_for(tool_contract))
        advertised = self.task.get("enabled_tools")
        if advertised is not None:
            if (not isinstance(advertised, list) or any(not isinstance(x, str) for x in advertised)
                    or len(set(advertised)) != len(advertised) or not set(advertised) <= available
                    or "submit_answer" not in advertised):
                raise ValueError("invalid enabled_tools")
            available = set(advertised)
        self.enabled_tools = available
        self.initial_achievements = set()
        bundle = self.task.get("initial_records")
        if bundle is not None:
            if tool_contract != DEPENDENCY_CONTRACT or progress_scheme != DEPENDENCY_SCHEME:
                raise ValueError("initial records require dependency tools and scoring")
            if not isinstance(bundle, dict) or set(bundle) != {"validated_target_records", "additional_records"}:
                raise ValueError("invalid initial records bundle")
            records, seen = [], set()
            for section, items in bundle.items():
                if not isinstance(items, list):
                    raise ValueError("initial records must be lists")
                for item in items:
                    if not isinstance(item, dict) or set(item) != {"table", "record"}:
                        raise ValueError("invalid initial record")
                    table, row = item["table"], item["record"]
                    if table not in self.world["tables"] or not isinstance(row, dict) or not isinstance(row.get("id"), str):
                        raise ValueError("invalid initial record table or id")
                    if row != self._lookup(table, row["id"]):
                        raise ValueError("initial record does not match backend")
                    if (table, row["id"]) in seen:
                        raise ValueError("duplicate initial record")
                    seen.add((table, row["id"]))
                    if section == "validated_target_records":
                        target = self.scorer.targets.get(table)
                        if target is None or row["id"] != self.gold[target[1]]:
                            raise ValueError("validated record is not a target record")
                    records.append(item)
                    self.known_ids |= referenced_ids(row)
            self.scorer.initialize(records)
            self.initial_achievements = set(self.scorer.initial_reached)
        self.events, self.author_events = [], []
        self.done, self.success, self.termination_reason = False, None, None

    def initial(self, feedback=False):
        if feedback and not self.training:
            raise ValueError("test episodes cannot expose process feedback")
        out = {"task": self.task, "tools": [t for t in tool_schema(self.tool_contract)
                if t["function"]["name"] in self.enabled_tools], "tool_call_budget": self.budget,
               "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode."}
        if self.tool_contract != LEGACY_CONTRACT or self.progress_scheme == DEPENDENCY_SCHEME:
            out["environment_contract"] = {"tools": self.tool_contract, "progress_scheme": self.progress_scheme}
        if feedback:
            out["feedback_contract"] = {"max_points": 11, "reward": "Each new information milestone earns one point. Repeats earn nothing. A single call can reach multiple milestones.", "progress": "cumulative_reward / 11"}
            if self.progress_scheme == WORKFLOW_SCHEME:
                out["feedback_contract"] = {"max_points": len(self.scorer.milestones),
                    "reward": "The first completion of a key workflow action earns one point, with at most one point per call. Actions with unmet prerequisites, repeated actions and unrelated actions earn zero.",
                    "progress": "cumulative_reward / 7"}
            elif self.progress_scheme == DEPENDENCY_SCHEME:
                remaining = len(self.scorer.milestones) - len(self.initial_achievements)
                out["feedback_contract"] = {"max_points": remaining,
                    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
                    "progress": "cumulative_reward / " + str(remaining)}
                if self.initial_achievements:
                    out["feedback_contract"]["initial_valid_achievements"] = len(self.initial_achievements)
        return out

    def _lookup(self, table, ident):
        rows = [r for r in self.world["tables"][table] if r["id"] == ident]
        if len(rows) != 1:
            raise ValueError("record not found")
        return copy.deepcopy(rows[0])

    def _invoke(self, name, a):
        if name not in self.enabled_tools:
            raise ValueError("unknown tool" if "enabled_tools" not in self.task else "tool not available in this task")
        validate(name, a, self.tool_contract)
        if name != "submit_answer" and referenced_ids(a) - self.known_ids:
            raise ValueError("unobserved ID: obtain it from a prior tool observation")
        t = self.world["tables"]
        if name == "list_line_shipments":
            line = self._lookup("order_lines", a["line_id"])
            rows = [r for r in t["shipments"] if r["order_id"] == line["order_id"] and line["id"] in r["order_line_ids"]]
            if a.get("purpose") is not None:
                rows = [r for r in rows if r["purpose"] == a["purpose"]]
            if a.get("valid_only", False):
                rows = [r for r in rows if r["status"] not in {"cancelled", "superseded"}]
            return {"ok": True, "records": copy.deepcopy(rows)}
        if name == "search_customers":
            return {"ok": True, "records": copy.deepcopy([r for r in t["customers"] if r["name"] == a["name"] and r["region"] == a["region"]])}
        if name == "list_orders":
            self._lookup("customers", a["customer_id"])
            rows = [r for r in t["orders"] if r["customer_id"] == a["customer_id"]]
            if a.get("status") is not None:
                rows = [r for r in rows if r["status"] == a["status"]]
            key = a.get("order_by", "placed_at")
            if key not in {"placed_at", "completed_at"}:
                raise ValueError("order_by must be placed_at or completed_at")
            rows = sorted([r for r in rows if r[key] is not None], key=lambda r: timestamp(r[key]), reverse=a.get("descending", True)) + [r for r in rows if r[key] is None]
            return {"ok": True, "records": copy.deepcopy(rows[:a.get("limit")])}
        if name in {"list_order_lines", "list_shipments"}:
            self._lookup("orders", a["order_id"])
            table = "order_lines" if name == "list_order_lines" else "shipments"
            rows = [r for r in t[table] if r["order_id"] == a["order_id"]]
            if name == "list_order_lines" and a.get("sku") is not None:
                rows = [r for r in rows if r["sku"] == a["sku"]]
            if name == "list_shipments":
                if a.get("order_line_id") is not None:
                    line = self._lookup("order_lines", a["order_line_id"])
                    if line["order_id"] != a["order_id"]:
                        raise ValueError("order_line_id belongs to a different order")
                    rows = [r for r in rows if a["order_line_id"] in r["order_line_ids"]]
                if a.get("purpose") is not None:
                    rows = [r for r in rows if r["purpose"] == a["purpose"]]
                if a.get("valid_only", False):
                    rows = [r for r in rows if r["status"] not in {"cancelled", "superseded"}]
            return {"ok": True, "records": copy.deepcopy(rows)}
        if name == "list_assignments":
            self._lookup("warehouses", a["warehouse_id"])
            rows = [r for r in t["assignments"] if r["warehouse_id"] == a["warehouse_id"]]
            if a.get("role") is not None:
                rows = [r for r in rows if r["role"] == a["role"]]
            if a.get("at") is not None:
                rows = [r for r in rows if active(r, a["at"])]
            rows = sorted(rows, key=lambda r: timestamp(r["valid_from"]), reverse=a.get("descending", True))
            return {"ok": True, "records": copy.deepcopy(rows[:a.get("limit")])}
        getters = {"get_customer": ("customers", "customer_id"), "get_order": ("orders", "order_id"),
                   "get_order_line": ("order_lines", "line_id"), "get_shipment": ("shipments", "shipment_id"),
                   "get_warehouse": ("warehouses", "warehouse_id"), "get_assignment": ("assignments", "assignment_id"),
                   "get_person": ("people", "person_id")}
        if name in getters:
            table, key = getters[name]
            return {"ok": True, "record": self._lookup(table, a[key])}
        if name == "submit_answer":
            expected = answer_fields(self.gold)
            self.success = all(a["answer"].get(k) == v for k, v in expected.items())
            self.done, self.termination_reason = True, "submitted"
            return {"ok": True, "accepted": True}
        raise ValueError("unknown tool")

    def step(self, name, arguments):
        if self.done:
            raise RuntimeError("episode already ended")
        try:
            result = self._invoke(name, copy.deepcopy(arguments))
        except (ValueError, TypeError, KeyError, IndexError) as exc:
            result = {"ok": False, "error": str(exc)}
        return self._record(name, arguments, result)

    def format_error(self, details):
        """A controller parse failure consumes a turn without executing a tool."""
        if self.done:
            raise RuntimeError("episode already ended")
        return self._record("__invalid_model_output__", {}, {"ok": False, **copy.deepcopy(details)})

    def _record(self, name, arguments, result):
        points = self.scorer.observe(name, arguments if isinstance(arguments, dict) else {}, result, self.success)
        self.known_ids |= referenced_ids(result)
        count = len(self.events) + 1
        if not self.done and count >= self.budget:
            self.done, self.success, self.termination_reason = True, False, "tool_call_budget_exhausted"
        event = {"step": count, "action": {"tool": name, "arguments": copy.deepcopy(arguments)},
                 "observation": result, "remaining_calls": self.budget - count,
                 **{k: points[k] for k in ("reward", "cumulative_reward", "progress")}, "done": self.done}
        if self.done:
            event.update(task_success=self.success, termination_reason=self.termination_reason)
        self.events.append(copy.deepcopy(event))
        self.author_events.append({"step": count, "new_milestones": points["new_milestones"]})
        return copy.deepcopy(event)


def public_event(event, feedback=False):
    out = copy.deepcopy(event)
    if not feedback:
        for key in ("reward", "cumulative_reward", "progress", "task_success"):
            out.pop(key, None)
    return out
