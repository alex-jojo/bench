"""Recover device truth tables from public English orders and successful conversations."""
import argparse
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path

if __package__:
    from .scenarios import organizer_note
else:
    from scenarios import organizer_note


FLAGS = ("presentation", "remote_attendees", "training", "large_meeting", "breakout_groups")
DEVICES = "abcdefxy"
PROFILES = tuple(product((False, True), repeat=5))


@lru_cache(maxsize=1)
def order_profiles():
    profiles = {organizer_note(dict(zip(FLAGS, p))): p for p in PROFILES}
    if len(profiles) != len(PROFILES):
        raise ValueError("Two profiles share an organizer note")
    return profiles


def booking_from_order(text):
    """Invert the public English template without access to venue rules or answers."""
    note = ("\n\n".join(text.split("\n\n")[1:3]) if "\n\n" in text
            else f'From the organizer\n\n"{text}"')
    if note not in order_profiles():
        raise ValueError("Unrecognized organizer note")
    return dict(zip(FLAGS, order_profiles()[note]))


def recover(directory):
    if directory.is_file():
        return recover_messages([json.loads(line) for line in directory.read_bytes().splitlines()])
    outcomes = json.loads((directory / "RESULTS.json").read_text(encoding="utf-8"))["episodes"]
    ids = [row["id"] for row in outcomes]
    assert sorted(ids) == [f"R{i:02d}" for i in range(1, 21)]
    assert {p.stem for p in directory.glob("*.jsonl")} == set(ids)
    histories = []
    for row in outcomes:
        steps = [json.loads(s) for s in (directory / (row["id"] + ".jsonl")).read_text(encoding="utf-8").splitlines()]
        last = steps[-1]
        messages = [*last["request"]["messages"], last["response"]["choices"][0]["message"]]
        histories.append({"messages": messages, "task_success": row["task_success"]})
    return recover_messages(histories)


def recover_messages(histories):
    """Even without scores, ten successful transcripts must identify a unique rule."""
    examples = {}
    for row in histories:
        if "initial" in row:
            booking = booking_from_order(row["initial"]["request"])
            actions = [step["action"] for step in row["steps"]]
        else:
            messages = row["messages"]
            booking = booking_from_order(next(m["content"] for m in messages if m["role"] == "user"))
            actions = [json.loads(m["content"]) for m in messages if m["role"] == "assistant"]
        profile = tuple(booking[k] for k in FLAGS)
        success = row.get("outcome", row)["task_success"]
        if type(success) is not bool:
            raise ValueError("Missing terminal label")
        if success:
            if not actions or actions.pop() != {"tool": "ready", "arguments": {}}:
                raise ValueError("Success requires a submitted on-list")
            on = {a["arguments"]["device"] for a in actions if a["tool"] == "enable_device"}
            if not on <= set(DEVICES) or profile in examples:
                raise ValueError("Invalid successful booking")
            examples[profile] = on
    assert len(examples) == 10
    candidates = {tuple(bool(mask & (1 << (2*p[i]+p[j]))) for p in PROFILES)
                  for i, j in combinations(range(5), 2) for mask in range(16)}
    assert len(candidates) == 112
    rules = {}
    for d in DEVICES:
        matches = [rule for rule in candidates if all(rule[PROFILES.index(p)] == (d in on)
                                                       for p, on in examples.items())]
        if len(matches) != 1:
            raise ValueError(f"Device {d} has {len(matches)} compatible rules.")
        rules[d] = matches[0]
    return rules


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path)
    print(json.dumps({"field_order": FLAGS, "profile_order": PROFILES,
                      "device_truth_tables": recover(cli.parse_args().directory)}, indent=2))
