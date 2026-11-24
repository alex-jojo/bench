"""Public protocol, fixture loading and single-submission prediction sessions."""
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
from types import MappingProxyType


DATA = Path(__file__).resolve().parent / "data"
COLORS = {"K1": "R", "K2": "B", "K3": "G"}
KEYS = tuple(COLORS)
BRANCHES = ("BOTH_LEFT", "SPLIT", "BOTH_RIGHT")
INSTANCES = tuple(f"Q{i:02}" for i in range(1, 13))
PROTOCOL = (
    "The queue lists six distinct cards from front to back. Each color occurs twice. "
    "R, B and G mean red, blue and green. The digits identify a card and do not affect its behavior. "
    "The available keys are K1, K2 and K3. The same key can have different effects in different queue states. "
    "The queue keeps the same six card IDs. A press that leaves the queue unchanged still costs one action."
)
LEARNING = (
    "Compare the queues before and after each recorded press to infer how the keys work. "
    "Each history has its own target and budget. Reaching the exact target ends the episode "
    "immediately with reward 1. Running out of actions elsewhere gives reward 0. "
    "Both successful and failed histories contain evidence."
)


def instance_path(instance):
    if instance not in INSTANCES:
        raise ValueError(f"Unknown instance: {instance}")
    return DATA / instance


def load_public(instance, filename):
    if filename not in ("histories.json", "questions.json", "inspection_colors.json"):
        raise ValueError("Unknown public fixture")
    return json.loads((instance_path(instance) / "public" / filename).read_text(encoding="utf-8"))


@lru_cache(maxsize=len(INSTANCES))
def inspection_colors(instance):
    colors = load_public(instance, "inspection_colors.json")
    if set(colors) != set(KEYS) or sorted(colors.values()) != ["B", "G", "R"]:
        raise ValueError(f"Invalid inspection colors for {instance}")
    return MappingProxyType(colors)


def public_context(instance):
    if instance not in INSTANCES:
        raise ValueError(f"Unknown instance: {instance}")
    return {"protocol": PROTOCOL}


def get_record(rows, ident):
    for row in rows:
        if row["id"] == ident:
            return row
    raise ValueError(f"Unknown record: {ident}")


def valid_queue(queue):
    return (isinstance(queue, (list, tuple)) and len(queue) == 6
            and all(isinstance(card, str) and re.fullmatch(r"[RBG][0-9]+", card) for card in queue)
            and len(set(queue)) == 6 and Counter(card[0] for card in queue) == {"R": 2, "B": 2, "G": 2})


def branch(queue, key, instance="Q01"):
    if key not in KEYS:
        raise ValueError(f"Unknown key: {key}")
    color = inspection_colors(instance)[key]
    count = sum(card[0] == color for card in queue[:3])
    return ("BOTH_RIGHT", "SPLIT", "BOTH_LEFT")[count]


def strict_json(line):
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("Duplicate JSON key")
        return obj

    def invalid_constant(token):
        raise ValueError(f"Invalid JSON constant: {token}")

    return json.loads(line, object_pairs_hook=unique, parse_constant=invalid_constant)


def valid_submission(value, before):
    if not isinstance(value, dict) or set(value) != {"next_state"}:
        return False
    state = value["next_state"]
    return isinstance(state, list) and valid_queue(state) and set(state) == set(before)


class PredictionSession:
    def __init__(self, question):
        self.question = question
        self.done = False

    def initial(self):
        return {**public_context(self.question.get("instance_id", "Q01")), **self.question, "submission_budget": 1,
                "instruction": 'Predict the complete queue after one press. Return only '
                               '{"next_state":[...]} using the six original card IDs in order.'}

    def submit(self, line):
        if self.done:
            raise ValueError("Prediction session has ended")
        self.done = True
        try:
            recorded = valid_submission(strict_json(line), self.question["before"])
        except ValueError:
            recorded = False
        return {"recorded": recorded, "terminal": True}
