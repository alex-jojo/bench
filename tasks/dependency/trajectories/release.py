"""Generate runner-native scripted episodes from the matching CPU fixtures."""
from collections import Counter
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from .native import emit_case, public_history, write
from floor_plan_env.inference import stock as drawing_stock
from report_refresh_env.verify_grouped_histories import inventory as ledger_stock
from .public_plans import stock
from .suites import sources

FAMILIES = {
    "workshop": [f"W{i:02}" for i in range(1, 13)],
    "ledger": [f"R{i:02}" for i in range(1, 13)],
    "component": [f"CU{i:02}" for i in range(1, 13)],
    "export_only": ["CU01S"],
    "floor_plan": [f"FP{i:02}" for i in range(1, 13)],
    "workshop_revised": ["W12"],
}
DATA = Path(__file__).resolve().parent / "data"


def question_key(family, order):
    """Decision-relevant public inputs, independent of ID, wording and catalog ordering."""
    if family == "export_only":
        return (tuple(sorted(order["installed"].items())), tuple(sorted(order["required"].items())),
                frozenset(order["pinned"]), order["objective"])
    inventory = {"ledger": ledger_stock, "floor_plan": drawing_stock}.get(family, stock)
    return frozenset(inventory(order)), frozenset(order["required_output"].split(" AND "))


def generate(family, worlds, records_by_world=None):
    if family not in FAMILIES or not worlds or len(set(worlds)) != len(worlds) or not set(worlds) <= set(FAMILIES[family]):
        raise ValueError(f"Unknown or repeated training instance in {family}: {worlds}")
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        for world in worlds:
            outcomes = []
            ids = set()
            questions = set()
            records = records_by_world[world] if records_by_world is not None else None
            for record, ep, opening in sources(family, world, records):
                ident = record["id"]
                if ident in ids:
                    raise ValueError(f"Duplicate training case {world}/{ident}")
                ids.add(ident)
                actions = [s["action"] for s in record["steps"]]
                if not 4 <= len(actions) <= 8:
                    raise ValueError(f"Expected 4 to 8 actions in {world}/{ident}, got {len(actions)}")
                grade = emit_case(archive, family, world, ident, ep, opening, actions)
                order, actual = public_history(archive, family, world, ident)
                key = question_key(family, order)
                if key in questions:
                    raise ValueError(f"Repeated training question: {world}/{ident}")
                questions.add(key)
                expected = [(s["action"], s["observation"]) for s in record["steps"]]
                if actual != expected:
                    raise ValueError(f"Public receipt mismatch: {world}/{ident}")
                success = grade.get("task_success", grade.get("success"))
                previous = record.get("terminal", record.get("outcome"))
                if type(success) is not bool or success is not previous["task_success"]:
                    raise ValueError(f"Outcome mismatch: {world}/{ident}")
                outcomes.append(success)
            if Counter(outcomes) != {True: 10, False: 10}:
                raise ValueError(f"Unbalanced training evidence in {world}")
        write(archive, "manifest.json", {"instances": worlds, "source": "scripted_cpu_replay",
              "model_calls": 0, "model_reasoning_present": False, "histories_per_instance": 20,
              "condition": "scripted_direct"})
    return buf.getvalue()
