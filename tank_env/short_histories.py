"""Generate twenty reproducible, identifiable goal histories per Tank instance."""
import json
import random

from .build import BRANCHES, candidate
from .engine import advance, load_rules
from .public import INSTANCES, comparison, instance_dir, load_public


def held_out():
    states = set()
    for instance in INSTANCES:
        rules = load_rules(instance)
        for q in load_public("questions.json", instance):
            states.add(tuple(q["before"]))
            states.add(tuple(advance(rules, q["before"], q["action"])))
    return states


def recover(rows):
    """A positive pre-level reveals its signed unit change even if the result is zero."""
    effects = {}
    for row in rows:
        for step in row["steps"]:
            if min(step["before"]) > 0:
                branch = step["valve"], comparison(step["before"], step["valve"])
                delta = tuple(a-b for a, b in zip(step["after"], step["before"]))
                if effects.setdefault(branch, delta) != delta:
                    raise ValueError(f"Inconsistent observations for {branch}")
    return effects


def generate(instance, original, reserved):
    rng = random.Random(140 + int(instance[2:]))
    rules = load_rules(instance)
    rows = list(original) if instance == "TK01" else []
    starts = {tuple(row["initial"]) for row in rows}
    for reward in (1, 0):
        group = [row for row in rows if row["reward"] == reward]
        missing = set(BRANCHES) - recover(group).keys()
        for index in range(len(group), 10):
            length = 4 + (index + reward) % 5
            best, coverage = None, set()
            for _ in range(500):
                row = candidate(rules, rng, reward, length)
                if not row or tuple(row["initial"]) in starts:
                    continue
                states = {tuple(s["after"]) for s in row["steps"]}
                states.update((tuple(row["initial"]), tuple(row["goal"])))
                if states & reserved:
                    continue
                useful = missing & recover([row]).keys()
                if best is None or len(useful) > len(coverage):
                    best, coverage = row, useful
                    if coverage == missing:
                        break
            if best is None:
                raise ValueError(f"No held-out-safe history for {instance}")
            missing -= coverage
            starts.add(tuple(best["initial"]))
            rows.append(dict(id=f"H{len(rows)+1:02}", **best))
        if missing:
            raise ValueError(f"{instance} reward {reward} lacks evidence for {missing}")
    return rows


def main():
    from .build import histories
    original = histories(load_rules(), random.Random(421))
    reserved = held_out()
    for instance in INSTANCES:
        rows = generate(instance, original, reserved)
        path = instance_dir(instance) / "public/histories.json"
        path.write_bytes((json.dumps(rows, indent=2) + "\n").encode())


if __name__ == "__main__":
    main()
