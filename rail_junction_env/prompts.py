"""Render a shared task definition with the instruction appropriate to the input."""
import json

from state_transition_protocol import prediction_question
from .build_histories import ROOT


def prediction_messages(question):
    question = prediction_question(question, "key")
    if "rules" in question:
        instruction = "Use the supplied transition table directly. Read rules[action][relationship] to get the operation and its target track."
    elif "histories" in question:
        instruction = "Use the supplied histories to infer the edit for this key and relationship. Compare the before and after maps for observed presses in the same branch."
    else:
        instruction = "Use the supplied map and button assignments to make your best prediction."
    template = (ROOT / "system_prompt.txt").read_text(encoding="utf-8").strip()
    return [{"role": "system", "content": template.replace("{evidence_instruction}", instruction)},
            {"role": "user", "content": json.dumps(question)}]
