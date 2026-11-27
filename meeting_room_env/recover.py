"""Recover the eight device truth tables from one public replay directory."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path


FLAGS = ("presentation", "remote_attendees", "training", "large_meeting", "breakout_groups")
DEVICES = "abcdefxy"
PROFILES = tuple(product((False, True), repeat=5))


def recover(directory):
    outcomes = json.loads((directory / "RESULTS.json").read_text(encoding="utf-8"))["episodes"]
    ids = [row["id"] for row in outcomes]
    assert sorted(ids) == [f"R{i:02d}" for i in range(1, 21)]
    assert {p.stem for p in directory.glob("*.jsonl")} == set(ids)
    examples = {}
    pairs = {}
    for row in outcomes:
        steps = [json.loads(s) for s in (directory / (row["id"] + ".jsonl")).read_text(encoding="utf-8").splitlines()]
        opening = steps[0]["request"]["messages"][1]["content"]
        observation = json.loads(opening.removeprefix("Prepare this room for the booked meeting.\n"))
        booking = observation["booking"]
        assert set(booking) == set(FLAGS) and all(type(booking[k]) is bool for k in FLAGS)
        profile = tuple(booking[k] for k in FLAGS)
        final = steps[-1]["event"]
        assert type(row["task_success"]) is bool and final["status"] == "ready"
        assert set(final["on"]) <= set(DEVICES)
        on = set(final["on"])
        pairs.setdefault(profile, []).append((row["task_success"], observation["on"], on))
        if row["task_success"]:
            examples[profile] = on
    assert len(pairs) == 10
    for pair in pairs.values():
        (bad, a, x), (good, b, y) = sorted(pair, key=lambda record: record[0])
        assert not bad and good and a == b and len(x ^ y) == 1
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
