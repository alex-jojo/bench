"""Public inputs and one-step submissions for the Tank instance suite."""
import json
from pathlib import Path


DATA = Path(__file__).resolve().parent / "data" / "TK01"
PROMPTS = Path(__file__).resolve().parent / "prompts" / "TK01"
INSTANCES = tuple(f"TK{i:02}" for i in range(1, 13))
CASES = ("HIGH", "EQUAL", "LOW")
PAIRS = {"V1": (0, 1), "V2": (1, 2), "V3": (2, 3)}
PROTOCOL = (
    "Water levels are four nonnegative integers in A, B, C, D order. "
    "V1 compares A with B, V2 compares B with C, and V3 compares C with D. "
    "Compare the levels before opening the valve: HIGH means left > right, "
    "EQUAL means left = right, and LOW means left < right. Each valve uses a "
    "fixed hidden rule for each comparison. All changes happen together. "
    "A valve may affect any tank. Levels cannot fall below zero and have no upper limit."
)


def instance_dir(instance):
    if instance not in INSTANCES:
        raise ValueError(f"Unknown Tank instance: {instance}")
    return DATA.parent / instance


def load_public(filename, instance="TK01"):
    return json.loads((instance_dir(instance) / "public" / filename).read_text(encoding="utf-8"))


def get_record(records, record_id):
    for row in records:
        if row["id"] == record_id:
            return row
    raise ValueError(f"Unknown record: {record_id}")


def comparison(levels, valve):
    left, right = PAIRS[valve]
    if levels[left] == levels[right]:
        return "EQUAL"
    return "HIGH" if levels[left] > levels[right] else "LOW"


def valid_levels(levels):
    return (isinstance(levels, list) and len(levels) == 4
            and all(type(x) is int and x >= 0 for x in levels))


def strict_json(line):
    def unique(pairs):
        obj = dict(pairs)
        if len(pairs) != len(obj):
            raise ValueError("Duplicate JSON key")
        return obj

    return json.loads(line, object_pairs_hook=unique)


def valid_submission(value):
    return (isinstance(value, dict) and set(value) == {"next_state"}
            and valid_levels(value["next_state"]))


class PredictionSession:
    def __init__(self, question):
        self.question = question
        self.done = False
        self.prediction = None

    def initial(self, condition="direct"):
        if condition not in ("direct", "given_rules"):
            raise ValueError(f"Unknown prompt condition: {condition}")
        prompt = (PROMPTS / "direct.txt").read_text(encoding="utf-8").strip()
        protocol, instruction = prompt.rsplit("\n\n", 1)
        if condition == "given_rules":
            from .engine import rule_reference
            protocol += "\n\n" + rule_reference(self.question.get("instance_id", "TK01"))
        return {"protocol": protocol, "instruction": instruction, **self.question}

    def submit(self, line):
        if self.done:
            raise ValueError("Episode has ended")
        self.done = True
        try:
            value = strict_json(line)
        except ValueError:
            value = None
        if valid_submission(value):
            self.prediction = value["next_state"]
        return {"recorded": self.prediction is not None, "terminal": True}
