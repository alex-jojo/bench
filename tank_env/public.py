"""Public inputs and one-step submissions for the Tank instance suite."""
import json
from pathlib import Path

from state_transition_protocol import is_prediction, prediction_question, strict_json


DATA = Path(__file__).resolve().parent / "data" / "TK01"
PROMPTS = Path(__file__).resolve().parent / "prompts" / "TK01"
INSTANCES = tuple(f"TK{i:02}" for i in range(1, 13))
CASES = ("HIGH", "EQUAL", "LOW")
PAIRS = {"V1": (0, 1), "V2": (1, 2), "V3": (2, 3)}
PROTOCOL = (
    "Water levels are four nonnegative integers in A, B, C, D order. "
    "V1 is assigned to tanks A and B, V2 to B and C, and V3 to C and D. "
    "Compare the assigned tanks before opening the valve. Use HIGH when the left level exceeds the right, "
    "EQUAL when they match, and LOW when the left level is smaller. Each tank's change is -1, 0 or +1. "
    "All changes happen together. "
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


def valid_submission(value):
    return (is_prediction(value)
            and valid_levels(value["next_state"]))


class PredictionSession:
    def __init__(self, question):
        self.question = prediction_question(question, "valve")
        self.done = False
        self.prediction = None

    def initial(self, condition="direct"):
        if condition not in ("direct", "given_rules"):
            raise ValueError(f"Unknown prompt condition: {condition}")
        direct = (PROMPTS / "direct.txt").read_text(encoding="utf-8").strip()
        protocol, instruction = direct.rsplit("\n\n", 1)
        prompt = {"protocol": protocol, "instruction": instruction, **self.question}
        if condition == "given_rules":
            from .engine import load_rules
            instance = self.question.get("instance_id", "TK01")
            guide = (PROMPTS / "given_rules.txt").read_text(encoding="utf-8").strip()
            prompt["protocol"] += f"\n\nFor {instance}, use the supplied rules.\n\n{guide}"
            prompt["rules"] = load_rules(instance)
        return prompt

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
