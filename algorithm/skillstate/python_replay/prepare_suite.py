"""Prepare all public training inputs and report action and channel coverage."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from .bucket_skills import build_tasks, dump
from .effect_buckets import action_section, group, observed_effect
from .python_triples import catalog, run
from .task_effects import TRANSFORMS


def audit(rows, data, instance, count):
    tasks = build_tasks(data, instance)
    members = [m for task in tasks for m in task["evidence"]]
    section = action_section(data, instance)
    completions = section.get("completion_steps", [])
    protocol = section.get("protocol_steps", [])
    expected = {(r["case"], r["action_id"]) for r in rows}
    actual = {(r["case"], r["action_id"]) for r in (*members, *completions, *protocol)}
    if (len({r["case"] for r in rows}) != 20 or len(members) + len(completions) + len(protocol) != count
            or len(actual) != count or actual != expected):
        raise ValueError(f"Incomplete training coverage for {instance}")
    channels = Counter(dict.fromkeys(("state", "observations", "feedback", "any"), 0))
    missing, unmapped = Counter(), Counter()
    for row in rows:
        effect = observed_effect(row)
        comparable = effect.get("state", {}).get("compared", False)
        channels["state"] += comparable
        channels["observations"] += bool(row["observations"])
        channels["feedback"] += bool(row["feedback"])
        channels["any"] += bool(comparable or row["observations"] or row["feedback"])
        missing.update(e["op"] for e in row["state_diff"] if e["op"].startswith("missing_"))
        unmapped.update(row["unmapped_paths"])
    target_counts = Counter(dict.fromkeys(("state", "observations", "feedback", "any"), 0))
    for task in tasks:
        effect = task["effect"]
        state = effect.get("state", {})
        available = [k for k in ("observations", "feedback") if effect.get(k)]
        if state.get("compared") or state.get("kind") in TRANSFORMS:
            available.append("state")
        if available:
            available.append("any")
        for k in available:
            target_counts[k] += len(task["evidence"])
    return {"singleton_buckets": sum(len(t["evidence"]) == 1 for t in tasks),
            "cross_case_buckets": sum(len({m["case"] for m in t["evidence"]}) > 1 for t in tasks),
            "verifiable_task_effects": dict(target_counts), "cases": 20, "actions": count, "buckets": len(tasks),
            "bucketed_actions": len(members), "completion_steps": len(completions), "protocol_steps": len(protocol),
            "verifiable_actions": dict(channels),
            "missing_state_fields": dict(missing), "unmapped_paths": dict(unmapped)}


def prepare(output, *, instances=None):
    output.mkdir(parents=True, exist_ok=True)
    groups = defaultdict(list)
    for family, iid in sorted(catalog() if instances is None else instances):
        groups[family, iid[:-2]].append((family, iid))
    manifest = {}
    for (family, prefix), entries in groups.items():
        root = output / family
        triples = root / f"{prefix}-triples.jsonl"
        counts = run(entries, triples)
        source = triples.read_bytes()
        rows = [json.loads(line) for line in source.splitlines()]
        data = group(rows)
        data["source_sha256"] = hashlib.sha256(source).hexdigest()
        for _, iid in entries:
            key = f"{family}/{iid}"
            manifest[key] = audit([r for r in rows if r["instance"] == iid], data, iid, counts[key])
        dump(root / f"{prefix}-buckets.json", data)
        dump(output / "input-summary.json", manifest)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--family", help="Limit projection to a benchmark family, e.g. dependency")
    args = parser.parse_args()
    instances = [entry for entry in catalog() if args.family is None or entry[0] == args.family]
    if not instances:
        parser.error(f"Unknown benchmark family: {args.family}")
    prepare(args.output, instances=instances)


if __name__ == "__main__":
    main()
