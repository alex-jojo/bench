"""Shared actor messages for single-action dependency work orders."""
import json


INSPECT_DESCRIPTION = (
    "Read available_outputs and remaining resources. episode_completed_operations lists successful "
    "processing operations in execution order since this work order began. Infer earlier processing "
    "from starting_stock and the applicable rules."
)


ACTION_INSTRUCTION = (
    '\nReturn exactly one JSON action per turn: {"action":{"name":"<listed tool>",'
    '"arguments":{"work_order_id":"<current ID>"}}}. All tools take only the current work_order_id.'
)


def messages(instructions, order, tools, kind="none", context="", *, turn_guidance=""):
    body = {**order, "tools": tools}
    missing = body.pop("initially_missing_outputs", None)
    if kind in ("rules", "skill", "experiences") and context.strip():
        body["reference_context"] = {"kind": kind, "content": context}
    elif kind != "none" or context:
        raise ValueError("Invalid reference condition")
    if missing is not None:
        body["initially_missing_outputs"] = missing
    system = instructions + ACTION_INSTRUCTION
    if turn_guidance:
        system += "\n\n" + turn_guidance
    return [{"role": "system", "content": system},
            {"role": "user", "content": json.dumps(body, separators=(",", ":"))}]


def resources(units):
    return {"release_candidates": 1, "base_worksheets": 1, "work_units": units}
