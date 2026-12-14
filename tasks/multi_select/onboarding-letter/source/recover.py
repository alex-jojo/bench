"""Infer section truth tables from public English messages and final labels alone."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path


FACTS = {
    "cohort_training": ("They won't be attending cohort training.", "They'll attend cohort training."),
    "company_equipment": ("we won't issue company equipment.", "we'll issue company equipment."),
    "cross_city_move": ("They're staying in the same city", "They're moving from another city"),
    "support_requested": ("haven't requested relocation support.", "have requested relocation support."),
    "normally_remote": ("They'll usually work on site", "They'll usually work remotely"),
}
PROFILES = tuple(product((False, True), repeat=5))
SECTIONS = "abcdefxy"


def flags_from_order(text):
    paragraph = text.split("\n\n")[1] if "\n\n" in text else text
    flags = {}
    for name, (negative, positive) in FACTS.items():
        if (positive in paragraph) == (negative in paragraph):
            raise ValueError(f"Missing or ambiguous fact {name}")
        flags[name] = positive in paragraph
    return flags


def recover_messages(records):
    """Independently enumerate every Boolean function on zero, one or two facts."""
    examples = {}
    for row in records:
        success = row.get("outcome", row)["task_success"]
        if type(success) is not bool:
            raise ValueError("Expected a Boolean outcome")
        if not success:
            continue
        if "initial" in row:
            opening = row["initial"]["request"]
            actions = [step["action"] for step in row["steps"]]
        else:
            messages = row["messages"]
            opening = next(m["content"] for m in messages if m["role"] == "user")
            actions = [json.loads(m["content"]) for m in messages if m["role"] == "assistant"]
        n = PROFILES.index(tuple(flags_from_order(opening).values()))
        if not actions or actions.pop() != {"tool": "submit", "arguments": {}}:
            raise ValueError("Expected a final submit call")
        ids = {a["arguments"]["section"] for a in actions if a["tool"] == "add_section"}
        if n in examples or len(ids) != len(actions) or not ids <= set(SECTIONS):
            raise ValueError("Invalid or repeated training example")
        examples[n] = ids
    if len(examples) != 10:
        raise ValueError("Expected ten distinct successful conversations")
    candidates = {tuple(bool(mask & (1 << (2*p[i] + p[j]))) for p in PROFILES)
                  for i, j in combinations(range(5), 2) for mask in range(16)}
    rules = {}
    for key in SECTIONS:
        matches = [t for t in candidates if all(t[n] == (key in ids) for n, ids in examples.items())]
        if len(matches) != 1:
            raise ValueError(f"Section {key} has {len(matches)} compatible rules")
        rules[key] = matches[0]
    return rules


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("histories", type=Path)
    records = [json.loads(line) for line in parser.parse_args().histories.read_bytes().splitlines()]
    print(json.dumps({"fields": list(FACTS), "profiles": PROFILES, "rules": recover_messages(records)}))
