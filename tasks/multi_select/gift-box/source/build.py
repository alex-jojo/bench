"""Build one store or the complete suite by replaying packing scripts."""
import argparse
import json
from pathlib import Path
from random import Random

from multi_select.training_design import successful_orders

from .core import Box, SHELF, grade, observation, profile_for, required_items
from .core import step_reward as training_reward
from .dataset import compact
from .design import STORES, policy_for, test_profiles


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value.encode("utf-8"))


def write_json(path, value):
    write(path, json.dumps(value, indent=2) + "\n")


def replay(profile, contents, ident, task, expected):
    session = Box()
    steps = []
    actions = [{"tool": "pack", "arguments": {"item": item}} for item in contents]
    actions.append({"tool": "seal", "arguments": {}})
    for action in actions:
        event = session.step(action)
        steps.append({"action": action, "observation": {**event, "reward": training_reward(action, event, expected)}})
    return {"id": ident, "task_id": task, "source": "synthetic_script_environment_replay",
            "initial": observation(profile), "steps": steps,
            "outcome": {"task_success": grade(session, expected)["task_success"]}}


def build_training(store):
    policy = policy_for(store)
    targets = [required_items(profile_for(n), policy) for n in range(32)]
    allowed = [n for n in range(32) if n not in test_profiles(store)]
    rng = Random(8590 + int(store[2:]))
    rng.shuffle(allowed)
    mistakes = {}
    for i, n in enumerate(allowed):
        target = targets[n]
        extras = sorted(SHELF.keys() - set(target))
        if len(target) == 2:
            # Exercise optional items on sparse orders that are too short for a success.
            items = target + rng.sample(extras, 4)
        elif len(target) >= 4 and i % 2:
            omitted = rng.choice(target)
            items = [item for item in target if item != omitted]
        else:
            items = target + [rng.choice(extras)]
        mistakes[n] = items
    successes = successful_orders(targets, mistakes, SHELF, rng)
    histories = []
    for i, n in enumerate(allowed, 1):
        items = list(targets[n] if n in successes else mistakes[n])
        rng.shuffle(items)
        record = replay(profile_for(n), items, f"R{i:02}", f"profile-{n:02}", targets[n])
        assert 4 <= len(record["steps"]) <= 8 and record["outcome"]["task_success"] == (n in successes)
        histories.append(record)
    return histories


def build(root, store="GB01"):
    policy = policy_for(store)
    root.mkdir(parents=True, exist_ok=False)
    write_json(root / "private/policy.json", policy)
    histories = build_training(store)
    write(root / "public/training/trajectories.jsonl", "".join(compact(x) + "\n" for x in histories))
    tests, answers = [], {}
    for i, number in enumerate(test_profiles(store), 1):
        ident = f"Q{i:02}"
        profile = profile_for(number)
        tests.append({"id": ident, "initial": observation(profile)})
        answers[ident] = required_items(profile, policy)
    write(root / "public/test/questions.jsonl", "".join(compact(x) + "\n" for x in tests))
    write_json(root / "private/answers.json", answers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--instance", choices=STORES, default="GB01")
    mode.add_argument("--suite", action="store_true")
    args = parser.parse_args()
    if args.suite:
        args.out.mkdir(parents=True, exist_ok=False)
        for store in STORES:
            build(args.out / store, store)
    else:
        build(args.out, args.instance)
