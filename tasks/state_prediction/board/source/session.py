"""Public-only single-submission interface. Contains no transition rules/gold."""
from __future__ import annotations

import copy
from pathlib import Path
from state_transition_protocol import is_prediction, prediction_question, strict_json
from .dataset import PuzzleDataset

# The no-argument compatibility API remains the early P01, never suite P01.
# Resolve from the package so callers do not depend on their working directory.
LEGACY_DEFAULT_DATA = Path(__file__).resolve().parents[4] / "storage/datasets/p01_state_prediction_v1"
DEFAULT_DATA = LEGACY_DEFAULT_DATA


def state_ok(value):
    return isinstance(value, str) and len(value) == 9 and set(value) <= {"0", "1"}


def validate_prediction(value):
    if not is_prediction(value):
        raise ValueError("expected exactly one next_state field")
    if not state_ok(value.get("next_state")):
        raise ValueError("next_state must be a string of exactly nine 0/1 characters")
    return copy.deepcopy(value)


def read_questions(data, *, instance=None):
    return PuzzleDataset(data, instance=instance).questions()


class PredictionSession:
    def __init__(self, question, layout, instruction):
        self.question = prediction_question(copy.deepcopy(question), "button")
        self.layout = copy.deepcopy(layout)
        self.instruction = instruction
        self.done = False
        self.prediction = None
        self.format_error = None

    @classmethod
    def load(cls, data=DEFAULT_DATA, case="T01", *, instance=None):
        dataset = PuzzleDataset(data, instance=instance)
        question = next((q for q in dataset.questions() if q["id"] == case), None)
        if question is None:
            raise ValueError("unknown test case")
        return cls(question, dataset.layout(), dataset.instruction())

    def initial(self):
        return {"instruction": self.instruction, "layout": copy.deepcopy(self.layout),
                "question": copy.deepcopy(self.question), "submission_budget": 1,
                "response_schema": {"next_state": "nine binary characters in A-I order"}}

    def submit_text(self, text):
        if self.done:
            raise RuntimeError("episode already terminated")
        self.done = True
        try:
            self.prediction = validate_prediction(strict_json(text))
        except (ValueError, TypeError) as exc:
            self.format_error = str(exc)
            return {"recorded": False, "terminal": True, "error": self.format_error}
        # This observation deliberately carries no correctness or gold answer.
        return {"recorded": True, "terminal": True}
