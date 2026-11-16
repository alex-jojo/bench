"""Author-side progress scorer. Never expose checkpoint names in actor events."""
import copy

MILESTONES = ("A", "B1", "B2", "C1", "C2", "D1", "D2", "E1", "E2", "F", "G")
LEGACY_SCHEME = "eleven_equal_information_milestones_v1"
WORKFLOW_SCHEME = "seven_equal_workflow_actions_v1"
DEPENDENCY_SCHEME = "seven_equal_target_achievements_v1"
WORKFLOW_ACTIONS = ("A", "B", "C", "D", "E", "F", "G")
TABLES = {"search_customers": "customers", "get_customer": "customers",
          "list_orders": "orders", "get_order": "orders",
          "list_order_lines": "order_lines", "get_order_line": "order_lines",
          "list_shipments": "shipments", "list_line_shipments": "shipments", "get_shipment": "shipments",
          "get_warehouse": "warehouses", "list_assignments": "assignments",
          "get_assignment": "assignments", "get_person": "people"}
USES = {"customer_id": "customers", "order_id": "orders", "line_id": "order_lines",
        "order_line_id": "order_lines", "shipment_id": "shipments", "warehouse_id": "warehouses",
        "assignment_id": "assignments", "person_id": "people"}


class ProgressScorer:
    milestones = MILESTONES

    def __init__(self, gold):
        self.gold = copy.deepcopy(gold)
        self.records = {table: {} for table in set(TABLES.values())}
        self.selected = {table: set() for table in self.records}
        self.reached = set()

    def observe(self, name, arguments, result, success):
        before = set(self.reached)
        if result.get("ok"):
            table = TABLES.get(name)
            if table:
                rows = result.get("records", [result["record"]] if "record" in result else [])
                for row in rows:
                    self.records[table][row["id"]] = copy.deepcopy(row)
                if len(rows) == 1:
                    self.selected[table].add(rows[0]["id"])
            # A successful explicit downstream use is evidence of selection.
            if name != "submit_answer":
                for key, table in USES.items():
                    value = arguments.get(key)
                    if isinstance(value, str):
                        self.selected[table].add(value)
            self._evaluate()
            if name == "submit_answer" and success:
                self.reached.add("G")
        return {"reward": len(self.reached - before), "cumulative_reward": len(self.reached),
                "progress": round(len(self.reached) / len(MILESTONES), 6),
                "new_milestones": sorted(self.reached - before)}

    def _evaluate(self):
        g, r, s = self.gold, self.records, self.selected
        stages = [
            ("A", lambda: g["customer_id"] in r["customers"] and g["customer_id"] in s["customers"]),
            ("B1", lambda: g["order_id"] in r["orders"]),
            ("B2", lambda: g["order_id"] in s["orders"]),
            ("C1", lambda: g["line_id"] in r["order_lines"]),
            ("C2", lambda: g["line_id"] in s["order_lines"]),
            ("D1", lambda: g["shipment_id"] in r["shipments"]),
            ("D2", lambda: g["shipment_id"] in s["shipments"] or g["warehouse_id"] in s["warehouses"]),
            ("E1", lambda: g["assignment_id"] in r["assignments"]),
            ("E2", lambda: g["assignment_id"] in s["assignments"] or g["person_id"] in s["people"]),
            ("F", lambda: r["people"].get(g["person_id"], {}).get("work_email") == g["email"]),
        ]
        for label, satisfied in stages:
            if not satisfied():
                break
            self.reached.add(label)


class WorkflowScorer:
    """One point on the first target action after its workflow prerequisites."""
    milestones = WORKFLOW_ACTIONS
    targets = {"customers": ("A", "customer_id"), "orders": ("B", "order_id"),
               "order_lines": ("C", "line_id"), "shipments": ("D", "shipment_id"),
               "assignments": ("E", "assignment_id"), "people": ("F", "person_id")}

    def __init__(self, gold):
        self.gold = copy.deepcopy(gold)
        self.reached = set()

    def observe(self, name, arguments, result, success):
        before = set(self.reached)
        if result.get("ok"):
            table = TABLES.get(name)
            if table in self.targets:
                label, key = self.targets[table]
                rows = result.get("records", [result["record"]] if "record" in result else [])
                prerequisites = self.milestones[:self.milestones.index(label)]
                matches = [r for r in rows if r["id"] == self.gold[key]]
                if (set(prerequisites) <= self.reached and matches
                        and (label != "F" or matches[0].get("work_email") == self.gold["email"])):
                    self.reached.add(label)
            if name == "submit_answer" and success:
                self.reached.add("G")
        return {"reward": len(self.reached - before), "cumulative_reward": len(self.reached),
                "progress": round(len(self.reached) / len(self.milestones), 6),
                "new_milestones": sorted(self.reached - before)}


class TargetAchievementScorer(WorkflowScorer):
    """First acquisition of each target record; no artificial prefix gate.

    A candidate result containing the target counts as acquisition, not proof
    that the actor selected it. Selection is checked by downstream parameters
    and the final answer. Execution prerequisites belong to the tool backend.
    """

    def __init__(self, gold):
        super().__init__(gold)
        self.initial_reached = set()

    def initialize(self, records):
        """Count only actual target records as prior evidence, never new reward."""
        if self.reached:
            raise ValueError("initial evidence must precede execution")
        for item in records:
            table, row = item["table"], item["record"]
            if table in self.targets:
                label, key = self.targets[table]
                if row["id"] == self.gold[key] and (label != "F" or row.get("work_email") == self.gold["email"]):
                    self.initial_reached.add(label)
        self.reached = set(self.initial_reached)

    def observe(self, name, arguments, result, success):
        before = set(self.reached)
        if result.get("ok"):
            table = TABLES.get(name)
            if table in self.targets:
                label, key = self.targets[table]
                rows = result.get("records", [result["record"]] if "record" in result else [])
                matches = [r for r in rows if r["id"] == self.gold[key]]
                if matches and (label != "F" or matches[0].get("work_email") == self.gold["email"]):
                    self.reached.add(label)
            if name == "submit_answer" and success:
                self.reached.add("G")
        earned = len(self.reached - self.initial_reached)
        remaining = len(self.milestones) - len(self.initial_reached)
        return {"reward": len(self.reached - before), "cumulative_reward": earned,
                "progress": round(earned / remaining, 6) if remaining else 1.0,
                "new_milestones": sorted(self.reached - before)}


def milestone_count(scheme=LEGACY_SCHEME):
    return len(scorer_type(scheme).milestones)


def scorer_type(scheme):
    return {LEGACY_SCHEME: ProgressScorer, WORKFLOW_SCHEME: WorkflowScorer,
            DEPENDENCY_SCHEME: TargetAchievementScorer}[scheme]
