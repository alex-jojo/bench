"""Render a shared task definition with the instruction appropriate to the input."""
import json

from state_transition_protocol import STATE_DEPENDENCE_HINT, prediction_question
from .build_histories import ROOT


def prediction_messages(question):
    question = prediction_question(question, "key")
    if "rules" in question:
        instruction = """Use inspection_pairs[action] to classify the two assigned stations on the starting map:
- direct: a track joins the two stations, even if another route also exists.
- indirect: the stations have no direct track and are connected through other stations.
- disconnected: no route connects the stations.
Read rules[action][relationship] to get the operation and its exact target track. Apply that edit once."""
    elif "histories" in question:
        instruction = STATE_DEPENDENCE_HINT + " Use the supplied histories to infer the result from the observed presses."
    else:
        instruction = STATE_DEPENDENCE_HINT + " Use the starting map and button assignments to make your best prediction."
    template = (ROOT / "system_prompt.txt").read_text(encoding="utf-8").strip()
    return [{"role": "system", "content": template.replace("{evidence_instruction}", instruction)},
            {"role": "user", "content": json.dumps(question)}]
