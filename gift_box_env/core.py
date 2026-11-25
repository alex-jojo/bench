"""Public packing protocol and author-side grading."""
from collections import Counter
import json


FIELDS = ("birthday", "member", "first_order", "gift_wrap", "courier")
SHELF = {
    "a": "Tea", "b": "Cookies", "c": "Birthday card", "d": "Tasting sample",
    "e": "Decorative ribbon", "f": "Extra cushioning pad",
    "x": "Brand sticker", "y": "Coaster",
}
BUDGET = 12
INVALID_ACTION = "Expected pack(item) with a shelf ID, or seal()."
BATCH_ERROR = ("Multiple tool calls were submitted in one turn. No action was executed. "
               "The box is unchanged. Use the observed box to choose exactly one action.")


def is_batch(action):
    """Recognize multiple calls for feedback only. Never execute a member of a batch."""
    if isinstance(action, list):
        return sum(isinstance(value, dict) and "tool" in value for value in action) >= 2
    if not isinstance(action, str):
        return False
    text = action.strip()
    if text.startswith("```") and text.endswith("```"):
        text = text.partition("\n")[2][:-3].strip()
    decoder = json.JSONDecoder()
    calls = 0
    while text:
        try:
            value, end = decoder.raw_decode(text)
        except ValueError:
            break
        if isinstance(value, list) and is_batch(value):
            return True
        if isinstance(value, dict) and "tool" in value:
            calls += 1
            if calls == 2:
                return True
        text = text[end:].lstrip()
    return False


def profile_for(number):
    return {name: bool(number & (1 << i)) for i, name in enumerate(FIELDS)}


def observation(profile):
    return {"order": dict(profile), "shelf": dict(SHELF), "box": [], "calls_left": BUDGET}


def clauses(predicate):
    """A dictionary is one conjunction. A list allows alternative conjunctions."""
    if predicate is None:
        return ()
    return predicate if isinstance(predicate, list) else (predicate,)


def required_items(profile, policy):
    return [item for item, predicate in policy.items()
            if any(all(profile[key] == value for key, value in group.items())
                   for group in clauses(predicate))]


class Box:
    """All eight items are in stock. The session never reads a packing policy."""

    def __init__(self):
        self.items = []
        self.calls = 0
        self.status = "open"

    def step(self, action):
        if self.status != "open":
            raise RuntimeError("The session is closed.")
        self.calls += 1
        original = action
        if isinstance(action, str):
            try:
                action = json.loads(action)
            except ValueError:
                action = None
        valid = isinstance(action, dict) and set(action) == {"tool", "arguments"}
        args = action["arguments"] if valid else None
        tool = action["tool"] if valid else None
        if tool == "pack" and isinstance(args, dict) and set(args) == {"item"} and (
            isinstance(args["item"], str) and args["item"] in SHELF
        ):
            self.items.append(args["item"])
            event = {"ok": True}
        elif tool == "seal" and args == {}:
            self.status = "sealed"
            event = {"ok": True}
        else:
            event = {"ok": False, "error": BATCH_ERROR if is_batch(original) else INVALID_ACTION}
        if self.status == "open" and self.calls == BUDGET:
            self.status = "exhausted"
        return {**event, "box": self.items.copy(), "calls_left": BUDGET - self.calls, "status": self.status}


def step_reward(action, event, expected):
    if not event["ok"] or action["tool"] != "pack":
        return 0
    item = action["arguments"]["item"]
    return int(item in expected and event["box"].count(item) == 1)


def grade(session, expected):
    target, actual = Counter(expected), Counter(session.items)
    return {"task_success": session.status == "sealed" and actual == target,
            "status": session.status, "missing": sorted((target - actual).elements()),
            "extra": sorted((actual - target).elements())}
