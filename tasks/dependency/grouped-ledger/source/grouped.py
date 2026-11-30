"""Execute grouped-ledger work orders on the actual incoming records."""

from copy import deepcopy
import json
import re

from .core import ROOT, ScoredOrder, read_json
from .protocol import messages as work_order_messages
from .grouped_ledger import (DATA, DIMS, encode, expand, processing_rules, projected_amounts,
                             required_operations, source_rows, totals)


DELIVERABLES = {
    "source_rows": ("Source posting register", "Deliver one original posting per row with its period, store, source account and signed amount."),
    "mapped_rows": ("Reporting-line detail", "Deliver the original postings with a reporting line assigned to each source account."),
    "store_totals": ("Store close schedule", "Deliver one signed total per period, store and reporting line."),
    "dictionary_attached": ("Dictionary handoff", "Hand off the worksheet with the correct account dictionary attached for this batch."),
    "account_index": ("Account index handoff", "Deliver the batch index linking each source account code to its supplier record key."),
    "period_expanded": ("Period handoff", "Hand off the worksheet with the period key materialized on its records."),
    "store_expanded": ("Store handoff", "Hand off the worksheet with the store key materialized on its records."),
    "account_expanded": ("Account handoff", "Hand off the worksheet with the original source account codes materialized on its records."),
}


def starting_outputs(case):
    stock = {"base_worksheet", *case["supplied"]}
    if all(dim + "_expanded" in stock for dim in DIMS):
        stock.add("source_rows")
    return stock


def inventory_order(order):
    """Render the frozen public receipt as the initial inventory visible to the actor."""
    stock = order["starting_stock"]
    present = re.findall(r"\(([a-z_]+)\)", stock) if isinstance(stock, str) else list(stock)
    outputs = {"base_worksheet", *DELIVERABLES}
    if "base_worksheet" not in present or not set(present) <= outputs:
        raise ValueError("Invalid grouped-ledger starting inventory")
    return {**order, "starting_stock": present,
            "initially_missing_outputs": sorted(outputs.difference(present))}


def public_order(case):
    stock = starting_outputs(case)
    receipt = ["The supplied batch is already on the base worksheet (base_worksheet)."]
    for dim in sorted(DIMS):
        if dim + "_expanded" in stock:
            receipt.append(f"The {dim} groups are already expanded ({dim}_expanded).")
    if not any(dim + "_expanded" in stock for dim in DIMS):
        receipt.append("The supplied batch is fully grouped.")
    if "source_rows" in stock:
        receipt.append("Individual source postings are already present (source_rows).")
    if "account_index" in stock:
        receipt.append("The batch account index is already present (account_index).")
    if "dictionary_attached" in stock:
        receipt.append("The certified account dictionary is already attached to the batch (dictionary_attached).")
    else:
        receipt.append("The account dictionary is supplied separately.")
    receipt.append("The supplier has performed no other listed processing.")
    target, budget = case["required_output"], case["work_units"]
    title, description = DELIVERABLES[target]
    if case.get("batch") == "adjustments":
        title = "Year-end adjustment register"
        description += " Preserve the year-end adjustment batch's separate entries, including equal signed amounts."
    return {"id": case["id"], "initial": {
        "work_order_id": "ledger-close-" + case["id"][1:], "title": title, "target": description,
        "required_output": target, "starting_stock": " ".join(receipt),
        "resources": {"release_candidates": 1, "base_worksheets": 1, "work_units": budget},
        "remaining_calls": budget + 2, "submission_tool": "publish"}}


REPORT_FORMS = "Mapping replaces source_rows with mapped_rows. Aggregation replaces mapped_rows with store_totals."


def training_interface():
    public = read_json(DATA.parent / "grouped_training_v10/public/INTERFACE.json")
    public["common_instructions"] += "\n\n" + REPORT_FORMS
    return public


def public_interface():
    public = read_json(DATA / "evaluation/WORK_ORDERS.json")
    public["common_instructions"] += "\n\n" + REPORT_FORMS
    return public


class GroupedSuite:
    def __init__(self):
        self.public = public_interface()
        self.key = read_json(DATA / "private/ANSWER_KEY.json")
        self.configs = read_json(DATA / "private/MECHANISMS.json")
        self.exports = read_json(DATA / "private/EXPORTS.json")
        self.rules = {w: processing_rules(config, self.public["tools"]) for w, config in self.configs.items()}
        self.pairs = read_json(DATA / "private/PAIRED_CASES.json")
        self.orders, self.cases = {}, {}
        for pair, cases in self.pairs.items():
            for world in pair.split("-"):
                self.orders[world] = self.public["orders_by_pair"][pair]
                self.cases[world] = {c["id"]: c for c in cases}

    def instances(self):
        return list(self.configs)

    def questions(self, instance):
        if instance not in self.instances():
            raise ValueError(f"Unknown ledger instance: {instance}")
        return deepcopy(self.orders[instance])

    def order_set(self, instance):
        return self.public["order_set"]

    def artifacts(self):
        files = ("grouped.py", "grouped_ledger.py", "verify_grouped_orders.py", "core.py", "adapter.py")
        return [*(ROOT / f for f in files), *sorted(DATA.rglob("*.json"))]

    def session(self, instance, question):
        if question not in self.orders[instance]:
            raise ValueError("Work order differs from the frozen actor-facing record")
        case = self.cases[instance][question["id"]]
        return GroupedOrder(self, instance, question["initial"], case)

    def reference(self, instance, rules_format):
        if rules_format != "workshop":
            raise ValueError("Grouped-ledger rules use the workshop dependency dictionary")
        return json.dumps({
            "scope": "These processing rules apply to every work order in this instance.",
            "processing": self.rules[instance],
            "report_forms": REPORT_FORMS,
            "planning": "Use the outputs already present. Produce any missing inputs and publish when the worksheet contains the work order's required_output."
        }, separators=(",", ":"))


class GroupedOrder(ScoredOrder):
    turn_guidance = ""

    def __init__(self, suite, instance, order, case):
        self.public, self.order = suite.public, inventory_order(order)
        config = suite.configs[instance]
        rules = suite.rules[instance]
        self.mode = config["dictionary"]
        batch = case.get("batch", "monthly")
        export = suite.exports[batch]
        self.catalog = export[self.mode]
        self.reference_data = suite.key[batch]
        self.dictionary = self.reference_data["account_dictionary"]
        self.raw = sorted(tuple(row) for row in self.reference_data["raw_postings"])
        self.frontier = encode(export["postings"], config["layers"])
        self.bound = self.account_index = None
        self.classified = self.summary = None
        # Supplier preparation must be physically possible using only the stated outputs.
        pending = {name for name, rule in rules.items()
                   if rule["produces"][0] in case["supplied"]}
        self.initial_spent_operations = pending.copy()
        while pending:
            for name in sorted(pending):
                if self._process(name):
                    pending.remove(name)
                    break
            else:
                raise ValueError(f"Unreachable supplier stock for {instance} {case['id']}: {pending}")
        self.required_output = order["required_output"]
        self.completed = []
        self.work = order["resources"]["work_units"]
        self.task = {"work_order_id": order["work_order_id"], "initial_work_units": self.work}
        self.max_calls = order["remaining_calls"]
        self.needed = required_operations(rules, self._available_outputs(), self.required_output)
        self.minimum_calls = len(self.needed) + 1
        self._start_scoring(show_process_score=True)

    def messages(self, kind="none", context="", *, rules_format="workshop"):
        return work_order_messages(self.public["common_instructions"], self.order,
                                   self.public["tools"], kind, context, turn_guidance=self.turn_guidance)

    def _snapshot(self):
        return {"completed": list(self.completed), "dictionary_attached": self.bound is not None,
                "account_index": self.account_index is not None,
                "earned": sorted(self.earned), "calls": self.calls, "work_units": self.work}

    def _public_state(self, status):
        state = super()._public_state(status)
        if status in ("processing_completed", "inspected"):
            state["available_outputs"] = self._available_outputs()
        if status == "inspected":
            state["episode_completed_operations"] = list(self.completed)
        return state

    def grade(self):
        return {**super().grade(),
                "initial_spent_operations": sorted(self.initial_spent_operations),
                "episode_completed_operations": list(self.completed)}

    def _available_outputs(self):
        # Opening a group carries its key onto every child record, including on supplier-prepared rows.
        outputs = {"base_worksheet"}
        if self.frontier:
            fields, _ = self.frontier[0]
            outputs.update(self.public["tools"]["expand_" + dim]["produces"] for dim in fields)
        if self.bound is not None:
            outputs.add("dictionary_attached")
        if self.account_index is not None:
            outputs.add("account_index")
        if self.summary is not None:
            outputs.add("store_totals")
        elif self.classified is not None:
            outputs.add("mapped_rows")
        elif source_rows(self.frontier) is not None:
            outputs.add("source_rows")
        return sorted(outputs)

    def _accepted(self):
        codes = self.reference_data["source_codes_by_token"]
        if self.required_output == "account_index":
            return self.account_index == {code: token for token, code in codes.items()}
        if self.required_output == "dictionary_attached":
            return self.bound == {token: (code, self.dictionary[code]) for token, code in codes.items()}
        if self.required_output.endswith("_expanded"):
            dim = self.required_output.removesuffix("_expanded")
            return (all(dim in fields for fields, _ in self.frontier) and
                    projected_amounts(self.frontier, dim) == sorted((r[DIMS.index(dim)], r[3]) for r in self.raw))
        if self.required_output == "source_rows":
            rows = source_rows(self.frontier)
            return self.classified is None and rows is not None and sorted(rows) == self.raw
        expected = sorted((*r, self.dictionary[r[2]]) for r in self.raw)
        if self.required_output == "mapped_rows":
            return self.summary is None and self.classified is not None and sorted(self.classified) == expected
        return self.required_output == "store_totals" and self.summary == totals(expected)

    def _process(self, name):
        if name.startswith("expand_"):
            dim = name.removeprefix("expand_")
            opened = expand(self.frontier, dim)
            if opened is None:
                return False
            self.frontier = opened
        elif name == "index_accounts":
            if self.mode == "code_keyed":
                pairs = self.catalog["roster"].items()
            else:
                if self.bound is None:
                    return False
                pairs = ((token, self.bound[token][0]) for token in self.catalog["roster"])
            self.account_index = {code: token for token, code in pairs}
        elif name == "load_dictionary":
            if self.mode == "code_keyed":
                if self.account_index is None:
                    return False
                lines = self.catalog["lines_by_code"]
                self.bound = {token: (code, lines[code]) for code, token in self.account_index.items()}
            else:
                self.bound = {token: tuple(record) for token, record in self.catalog["records_by_token"].items()}
        elif name == "map_lines":
            rows = source_rows(self.frontier)
            if rows is None or self.account_index is None or self.bound is None or self.classified is not None:
                return False
            self.classified = [(*row, self.bound[self.account_index[row[2]]][1]) for row in rows]
        elif name == "aggregate":
            if self.classified is None or self.summary is not None:
                return False
            self.summary = totals(self.classified)
        return True

    def _apply(self, action):
        name = action["name"]
        if name not in self.public["tools"]:
            return "unavailable_tool"
        if action["arguments"] != {"work_order_id": self.task["work_order_id"]}:
            return "invalid_arguments"
        if name == "inspect":
            return "inspected"
        if name == self.order["submission_tool"]:
            self.done = True
            self.success = self._accepted()
            if self.success:
                return "publication_accepted"
            self.failure = "publication_rejected"
            return self.failure
        if not self.work:
            return "no_work_units"
        self.work -= 1
        output = self.public["tools"][name]["produces"]
        if name in self.initial_spent_operations:
            self.failure = "reprocessing_initially_spent_operation"
        elif name in self.completed or output in self._available_outputs():
            self.failure = "reprocessing_completed_stage"
        elif not self._process(name):
            self.failure = "missing_processing_prerequisite"
        if self.failure:
            self.done = self.scrapped = True
            return "candidate_void"
        self.completed.append(name)
        if name in self.needed:
            self.earned.add(name)
        return "processing_completed"


def verify():
    from .verify_grouped_orders import verify as verify_design
    return verify_design()
