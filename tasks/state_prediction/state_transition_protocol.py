"""Model-facing fields shared by the one-step state prediction benchmarks."""
import json


STATE_DEPENDENCE_HINT = "The same action can have different effects in different states."
REFERENCE_GUIDE = (
    "If histories are provided, compare the states before and after recorded actions to infer the applicable rule. "
    "If a skill is provided, use it to identify the applicable rule. "
    "With no reference material, use the public task description and the current state to make your best prediction."
)


def prediction_question(record, old_action):
    """Read a current question or a frozen question with the old action field."""
    question = dict(record)
    if old_action in question:
        action = question.pop(old_action)
        if "action" in question and question["action"] != action:
            raise ValueError(f"Conflicting action and {old_action}")
        question["action"] = action
    if "before" not in question or "action" not in question:
        raise ValueError("A prediction question requires before and action")
    return question


def _unique_keys(pairs):
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return value


def _invalid_constant(token):
    raise ValueError(f"Invalid JSON constant: {token}")


def strict_json(text):
    return json.loads(text, object_pairs_hook=_unique_keys, parse_constant=_invalid_constant)


def is_prediction(value):
    return isinstance(value, dict) and set(value) == {"next_state"}
