"""Project one row per public benchmark action, keyed by family and instance."""
import argparse
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from ...skill_state import public_events, trajectory_actions
from .public_steps import extract_steps


def catalog():
    from skill_experiments.family_inputs import FAMILIES
    return {(family, f"{prefix}{n:02d}") for family, prefixes in FAMILIES.items()
            for prefix in prefixes for n in range(1, 13)}


def resolve(instance, family=None):
    matches = [entry for entry in catalog() if entry[1] == instance and
               (family is None or entry[0] == family)]
    if len(matches) != 1:
        raise ValueError(f"Unknown or ambiguous instance {instance!r}; specify its benchmark family")
    return matches[0]


def project_instance(family, instance):
    from skill_experiments.family_inputs import FamilyInputs
    yield from project_inputs(FamilyInputs(family, instance), instance)


def project_inputs(inputs, instance):
    family = inputs.family
    for example in inputs.training(instance):
        case = inputs.training_id(example)
        raw = inputs.induction_messages(instance, case)[-1]["content"]
        events = public_events(raw)
        rows = list(extract_steps(family, instance, case, events))
        native = trajectory_actions(events)
        end = native.get("end_action")
        if str(end.get("name") if isinstance(end, dict) else end).startswith("automatic_"):
            native.pop("end_action")
        if [r["action_id"] for r in rows] != list(native):
            raise ValueError(f"Incomplete action projection for {family}/{instance}/{case}")
        yield from rows


def run(instances, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    counts = {}
    with NamedTemporaryFile("w", encoding="utf-8", newline="\n", dir=out.parent, delete=False) as stream:
        tmp = Path(stream.name)
    try:
        with tmp.open("w", encoding="utf-8", newline="\n") as stream:
            for entry in instances:
                family, instance = resolve(entry) if isinstance(entry, str) else entry
                key = f"{family}/{instance}"
                counts[key] = 0
                for row in project_instance(family, instance):
                    stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
                    counts[key] += 1
        tmp.replace(out)
    finally:
        tmp.unlink(missing_ok=True)
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance")
    parser.add_argument("--family")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    instances = sorted(e for e in catalog() if args.family is None or e[0] == args.family)
    if args.instance:
        instances = [resolve(args.instance, args.family)]
    if not instances:
        parser.error("No matching benchmark family")
    print(json.dumps(run(instances, args.out)))


if __name__ == "__main__":
    main()
