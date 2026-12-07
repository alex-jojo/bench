"""Extract one structured triple per public training action without model calls.

From an installed benchmark checkout:
    python -m algorithm.python_triples --out triples.jsonl
    python -m algorithm.python_triples --instance GB01 --out gb01.jsonl
"""
import argparse
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from skill_experiments.family_inputs import FamilyInputs

from .skill_state import public_events
from .skill_state_triples import timeline


# Each column is a list of output fields and source addresses in priority order.
# "previous" always refers to the immediately preceding action's receipt.
PROJECTIONS = {
    "MX01": ("boolean", {
        "condition": {"email": ["opening.input.email"]},
        "event": {"submitted": ["action"]},
        "outcome": {"correct": ["terminal.correct"]},
    }),
    "GB01": ("multi_select", {
        "condition": {"order": ["opening.initial.order"],
                      "box": ["before.box", "previous.observation.box", "first.initial.box"]},
        "event": {"tool": ["action.tool"], "item": ["action.arguments.item"]},
        "outcome": {"reward": ["after.observation.reward"]},
    }),
    "P01": ("state_prediction", {
        "condition": {"colors": ["before.colors", "previous.after.colors", "first.initial_observation.colors"]},
        "event": {"name": ["action.name"], "button": ["action.button"]},
        "outcome": {"colors": ["after.after.colors", "terminal.terminal_observation.colors"]},
    }),
    "W01": ("dependency", {
        "condition": {"work_order_id": ["opening.initial.work_order_id"],
                      "required_output": ["opening.initial.required_output"],
                      "starting_stock": ["opening.initial.starting_stock"],
                      "previously_observed_outputs": ["previous.observation.observation.available_outputs"]},
        "event": {"name": ["action.name"]},
        "outcome": {"available_outputs": ["after.observation.observation.available_outputs"]},
    }),
}


def project(fields, sources):
    values, refs = {}, {}
    for name, addresses in fields.items():
        for address in addresses:
            value = sources
            for part in address.split("."):
                if not isinstance(value, dict) or part not in value:
                    break
                value = value[part]
            else:
                values[name] = value
                refs[name] = address
                break
    return values, refs


def extract_case(instance, case, trace):
    _, columns = PROJECTIONS[instance]
    previous, previous_id = {}, None
    for index, step in enumerate(trace["steps"]):
        action_id = step["id"]
        after = {ref.removeprefix(action_id + "#"): value for ref, value in step["after"].items()}
        final = index == len(trace["steps"]) - 1
        sources = {"opening": trace["initial"], "first": trace["initial"] if index == 0 else {},
                   "previous": previous, "before": step["before"].get(action_id + "#before", {}),
                   "action": step["action"], "after": after,
                   "terminal": trace.get("terminal_result") if final else None}
        row = {"instance": instance, "case": case, "action_id": action_id,
               "recorded_action": step["action"], "previous_action_id": previous_id, "refs": {}}
        for column, fields in columns.items():
            row[column], row["refs"][column] = project(fields, sources)
        if not row["event"]:
            raise ValueError(f"{instance}/{case}/{action_id}: cannot identify recorded action")
        row["missing_outcome_fields"] = sorted(columns["outcome"].keys() - row["outcome"].keys())
        if final and "terminal_result" in trace:
            row["terminal_result"] = trace["terminal_result"]
        yield row
        previous, previous_id = after, action_id


def run(instances, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    counts = {}
    try:
        with NamedTemporaryFile("w", encoding="utf-8", dir=out.parent, delete=False) as stream:
            temporary = Path(stream.name)
            for instance in instances:
                family, _ = PROJECTIONS[instance]
                inputs = FamilyInputs(family, instance)
                counts[instance] = 0
                for training_row in inputs.training(instance):
                    case = inputs.training_id(training_row)
                    raw = inputs.induction_messages(instance, case)[-1]["content"]
                    for row in extract_case(instance, case, timeline(public_events(raw))):
                        stream.write(json.dumps(row, ensure_ascii=False) + "\n")
                        counts[instance] += 1
        temporary.replace(out)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance", choices=PROJECTIONS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(run([args.instance] if args.instance else PROJECTIONS, args.out)))
