"""Build one store or the complete suite by replaying packing scripts."""
import argparse
import json
from pathlib import Path
from random import Random

from multi_select.training_design import contrast_design

from .core import Box, grade, observation, profile_for, required_items
from .core import step_reward as training_reward
from .dataset import compact
from .design import STORES, policy_for, test_profiles


POLICY = policy_for("GB01")
# Five bits in core.FIELDS order, least significant bit first.
TRAIN = (22, 2, 12, 16, 17, 9, 15, 27, 25, 14)
TEST = test_profiles("GB01")
# One edit relative to a successful box on the same profile.
EDITS = ("+x", "-a", "+d", "+y", "-f", "+x", "-c", "+y", "+d", "-e")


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


def store_edits(store, policy):
    if store == "GB01":
        return EDITS
    rng = Random(13000 + int(store[2:]))
    # Allocate the two ordinary extra-item mistakes only to boxes with an absent optional item.
    eligible = [i for i, n in enumerate(TRAIN) if set("cdef") - set(required_items(profile_for(n), policy))]
    ordinary = set(rng.sample(eligible, 2))
    remaining = ["+x", "+x", "+y", "+y", "-", "-", "-", "-"]
    rng.shuffle(remaining)
    edits = []
    for i, n in enumerate(TRAIN):
        target = required_items(profile_for(n), policy)
        if i in ordinary:
            edit = "+" + rng.choice(sorted(set("cdef") - set(target)))
        else:
            edit = remaining.pop()
            if edit == "-":
                edit += rng.choice(target)
        edits.append(edit)
    return edits


def build(root, store="GB01"):
    policy = policy_for(store)
    root.mkdir(parents=True, exist_ok=False)
    write_json(root / "private/policy.json", policy)
    rng = Random(8590 + int(store[2:]))
    histories = []
    allowed = [n for n in range(32) if n not in test_profiles(store)]

    def contents(n):
        return required_items(profile_for(n), policy)

    design = contrast_design(TRAIN, allowed, lambda n: len(contents(n)))
    for (positive, negative, probes), edit in zip(design, store_edits(store, policy), strict=True):
        altered = contents(negative).copy()
        if probes:
            altered = list(probes)
        elif edit[0] == "+":
            altered.append(edit[1])
        elif len(altered) > 3:
            altered.remove(edit[1])
        else:
            altered.append("x")
        scripts = [(True, positive, contents(positive)), (False, negative, altered)]
        rng.shuffle(scripts)
        for success, number, items in scripts:
            rng.shuffle(items)
            record = replay(profile_for(number), items, f"R{len(histories)+1:02}", f"profile-{number:02}", contents(number))
            assert 4 <= len(record["steps"]) <= 8 and record["outcome"]["task_success"] == success
            histories.append(record)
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
