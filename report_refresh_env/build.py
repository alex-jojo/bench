"""Single-worksheet report preparation from an empty workbook."""

from collections import Counter
import json

from .core import ROOT, ScoredOrder, command, read_json, tool_schema


ORDER_SET = "empty_workbook_v1"
DATA = ROOT / "data" / "build"
TEMPLATES = ("schedule_A", "schedule_B", "schedule_C", "schedule_D")
SYSTEM = """Prepare the requested report pack from an empty workbook. A certified ledger extract is available. You can create any listed worksheet from its template. Each report section requires one supporting worksheet under the current reporting policy. The same section uses the same template across orders in this instance.

Call create with the chosen sheet, then call publish to submit the pack. Publication checks that the required worksheet exists and ends the order on acceptance or rejection. You have one creation slot. Creating any listed sheet spends it. Inspect reports the remaining resources. Every attempted action consumes one call, including publication.

Return one JSON object per turn in this format:
{"action":{"name":"<tool>","arguments":{"work_order_id":"<current ID>"}}}
For create, also include sheet in arguments. Use the fewest calls possible."""


def public_initial(question):
    return {
        "work_order_id": "report-build-" + question["id"],
        "target": "Publish the " + question["pack"] + " pack.",
        "required_section": question["required_section"],
        "available_source": "certified ledger extract",
        "existing_worksheets": [],
        "resources": {"release_candidates": 1, "work_units": 1},
        "remaining_calls": 3,
        "tools": [tool_schema(name, TEMPLATES) for name in ("create", "inspect", "publish")],
    }


class BuildEpisode(ScoredOrder):
    def __init__(self, policy, question):
        self.initial = public_initial(question)
        self.work = self.initial["resources"]["work_units"]
        self.max_calls = self.initial["remaining_calls"]
        self.task = {"work_order_id": self.initial["work_order_id"], "initial_work_units": self.work}
        self.required_sheet = policy[question["required_section"]]
        if self.required_sheet not in TEMPLATES:
            raise ValueError("Unknown supporting worksheet in reporting policy")
        self.built = set()
        self.needed = {self.required_sheet}
        self.minimum_calls = 2
        self._start_scoring()

    def messages(self, kind="none", context="", *, rules_format="workshop"):
        body = dict(self.initial)
        if kind == "none":
            if context:
                raise ValueError("The direct condition must have empty reference context")
        elif kind in ("experiences", "skill", "rules") and context.strip():
            body["reference_context"] = {"kind": kind, "content": context}
        else:
            raise ValueError("Invalid reference condition")
        return [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": json.dumps(body, separators=(",", ":"))}]

    def _snapshot(self):
        return {"existing_worksheets": sorted(self.built), "earned_sheets": sorted(self.earned),
                "work_units": self.work, "calls": self.calls}

    def _apply(self, action):
        name, args = action["name"], action["arguments"]
        if name not in ("create", "inspect", "publish"):
            return "unavailable_tool"
        keys = {"work_order_id", "sheet"} if name == "create" else {"work_order_id"}
        if set(args) != keys or args["work_order_id"] != self.task["work_order_id"]:
            return "invalid_arguments"
        if name == "inspect":
            return "inspected"
        if name == "publish":
            self.done = True
            self.success = self.required_sheet in self.built
            if self.success:
                return "publication_accepted"
            self.failure = "publication_rejected"
            return self.failure
        sheet = args["sheet"]
        if sheet not in TEMPLATES:
            return "invalid_arguments"
        if self.work == 0:
            return "no_creation_slots"
        self.work -= 1
        self.built.add(sheet)
        if sheet == self.required_sheet:
            self.earned.add(sheet)
        return "sheet_created"


class BuildSuite:
    name = "report_build"

    def __init__(self):
        self.policies = read_json(DATA / "private/POLICIES.json")
        self.orders = read_json(DATA / "evaluation/QUESTIONS_12.json")

    def instances(self):
        return list(self.policies)

    def questions(self, instance):
        if instance not in self.policies:
            raise ValueError(f"Unknown report build policy: {instance}")
        return [{"id": q["id"], "initial": public_initial(q)} for q in self.orders]

    def session(self, instance, question):
        policy = self.policies[instance]
        for order in self.orders:
            if order["id"] == question["id"] and question.get("initial") == public_initial(order):
                return BuildEpisode(policy, order)
        raise ValueError("Question differs from the frozen build orders")

    def reference(self, instance, rules_format):
        if rules_format != "workshop":
            raise ValueError("The build suite uses the workshop dependency dictionary")
        return json.dumps({"required_worksheet_by_section": self.policies[instance]}, separators=(",", ":"))

    def order_set(self, instance):
        return ORDER_SET

    def artifacts(self):
        return [ROOT / "build.py", ROOT / "adapter.py", ROOT / "core.py", ROOT / "run_direct.py",
                *sorted(DATA.rglob("*.json"))]


def verify():
    suite = BuildSuite()
    worlds = ("R01", "R02")
    questions = suite.questions("R01")
    if [q["id"] for q in questions] != [f"T{i:02}" for i in range(1, 13)] or questions != suite.questions("R02"):
        raise ValueError("Expected twelve identical public orders in the paired policies")
    totals = {world: Counter() for world in worlds}
    for index, question in enumerate(questions):
        winners = {}
        for world in worlds:
            winning = []
            for sheet in (None, *TEMPLATES):
                ep = suite.session(world, question)
                oid = question["initial"]["work_order_id"]
                if sheet is not None:
                    ep.step(json.dumps(command("create", oid, sheet)))
                ep.step(json.dumps(command("publish", oid)))
                if ep.grade()["task_success"]:
                    if sheet is None or not ep.grade()["success_and_optimal"]:
                        raise ValueError(f"Unexpected winning plan in {world} {question['id']}")
                    winning.append(sheet)
            section = question["initial"]["required_section"]
            reference = json.loads(suite.reference(world, "workshop"))
            if winning != [reference["required_worksheet_by_section"][section]]:
                raise ValueError(f"Reference and accepted actions disagree on {world} {question['id']}")
            winners[world] = winning[0]
            if index < 8:
                totals[world][winning[0]] += 1
        if (winners["R01"] != winners["R02"]) != (index < 8):
            raise ValueError(f"Unexpected policy conflict in {question['id']}")
    if any(counts != {s: 2 for s in TEMPLATES} for counts in totals.values()):
        raise ValueError("Unbalanced worksheet choices in conflict orders")
    return {"order_set": ORDER_SET, "orders_per_instance": len(questions), "instances": list(worlds),
            "conflict_orders": 8, "shared_controls": 4, "winning_plans_replayed": 24,
            "candidate_plans_checked": len(questions) * len(worlds) * (len(TEMPLATES) + 1)}
