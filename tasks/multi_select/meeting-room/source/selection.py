"""Exact set grading for the optional single-response protocol."""
import json

from .core import DEVICES, data_for


def required_ids(instance, case_id):
    keys = json.loads((data_for(instance) / "private/answers.json").read_text(encoding="utf-8"))
    if case_id not in keys:
        raise ValueError(f"Unknown booking: {instance}/{case_id}")
    return set(keys[case_id])


def _unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def score(instance, case_id, response):
    target = required_ids(instance, case_id)
    try:
        obj = json.loads(response, object_pairs_hook=_unique)
        if not isinstance(obj, dict) or set(obj) != {"selected"} or not isinstance(obj["selected"], list):
            raise ValueError("Expected a single selected array")
        selected = obj["selected"]
        if any(not isinstance(k, str) or k not in DEVICES for k in selected):
            raise ValueError("Unknown candidate ID")
        if len(set(selected)) != len(selected):
            raise ValueError("Duplicate candidate ID")
    except ValueError as exc:
        return {"exact": False, "selected": None, "format_error": str(exc)}
    return {"exact": set(selected) == target, "selected": selected, "format_error": None}
