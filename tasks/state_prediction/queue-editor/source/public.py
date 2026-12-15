"""Public protocol, fixture loading and single-submission prediction sessions."""
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
from types import MappingProxyType

from state_transition_protocol import REFERENCE_GUIDE, STATE_DEPENDENCE_HINT, is_prediction, prediction_question, strict_json


DATA = Path(__file__).resolve().parent / "data"
COLORS = {"K1": "R", "K2": "B", "K3": "G"}
KEYS = tuple(COLORS)
BRANCHES = ("BOTH_LEFT", "SPLIT", "BOTH_RIGHT")
INSTANCES = tuple(f"Q{i:02}" for i in range(1, 13))
BRANCH_GUIDE = (
    "Before each press, find both cards of the color assigned to the chosen key. "
    "Use BOTH_LEFT when both are in positions 1 through 3, BOTH_RIGHT when both are in positions 4 through 6, "
    "and SPLIT when one is in each half. Within this instance, the same key and case always use the same rearrangement rule."
)
PROTOCOL = (
    "The queue lists six distinct cards from front to back. Each color occurs twice. "
    "R, B and G mean red, blue and green. The digits identify a card and do not affect its behavior. "
    "The inspection_colors map gives the color inspected by each of K1, K2 and K3. "
    f"{STATE_DEPENDENCE_HINT} "
    "The queue keeps the same six card IDs. A press that leaves the queue unchanged still costs one action. "
    "Reaching a recorded target ends that attempt with reward 1. Exhausting the budget elsewhere earns 0."
)
LEARNING = (
    "Compare the queues before and after presses with the same key and case to infer their rearrangement rule. "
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
    return {"protocol": PROTOCOL, "inspection_colors": dict(inspection_colors(instance)), "branch_guide": BRANCH_GUIDE}


def rearrangement_guide(instance):
    lookup = "Identify the rearrangement for the chosen key and branch. If a rule table is provided, read rules[action][branch]."
    if instance == "Q01":
        operation = (
            "Match the inspected color in the original queue. For swap, exchange the two specified cards in place. "
            "For move, remove the specified card and insert it at the specified end, keeping the other five cards in order."
        )
    else:
        operation = (
            "An order lists six source positions in the original queue, numbered 1 through 6 from front to back. "
            "Form next_state by copying the cards from before in that order."
        )
    return lookup + " " + operation


def effect_guide(instance):
    return REFERENCE_GUIDE + "\n\n" + rearrangement_guide(instance)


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


def valid_submission(value, before):
    if not is_prediction(value):
        return False
    state = value["next_state"]
    return isinstance(state, list) and valid_queue(state) and set(state) == set(before)


class PredictionSession:
    def __init__(self, question):
        self.question = prediction_question(question, "key")
        self.done = False

    def initial(self):
        instance = self.question.get("instance_id", "Q01")
        return {**public_context(instance), **self.question, "submission_budget": 1, "effect_guide": effect_guide(instance),
                "instruction": 'Start with the queue in "before" and press the key in "action" once. '
                               'Return exactly one JSON object with the single key "next_state". '
                               'Its value is an array of the six original card IDs in order from front to back.'}

    def submit(self, line):
        if self.done:
            raise ValueError("Prediction session has ended")
        self.done = True
        try:
            recorded = valid_submission(strict_json(line), self.question["before"])
        except ValueError:
            recorded = False
        return {"recorded": recorded, "terminal": True}
