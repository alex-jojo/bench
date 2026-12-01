"""Render the common one-press prediction prompt for every evidence condition."""
import json

from state_transition_protocol import REFERENCE_GUIDE, STATE_DEPENDENCE_HINT, prediction_question
from .build_histories import ROOT


BRANCH_GUIDE = """Classify the assigned pair on the map before the press.
- direct: a track joins the two stations, even if another route also exists.
- indirect: the stations have no direct track and are connected through other stations.
- disconnected: no route connects the stations.
Within this instance, the same button and relationship always select the same edit."""


def map_rules():
    return (ROOT / "public_rules.txt").read_text(encoding="utf-8").strip()


def public_rules():
    return map_rules() + "\n\n" + BRANCH_GUIDE


def map_context(pairs):
    return public_rules() + "\n\n" + STATE_DEPENDENCE_HINT + "\n\ninspection_pairs: " + json.dumps(pairs, sort_keys=True)


def prediction_messages(question, *, environment=None):
    question = prediction_question(question, "key")
    context = environment or (public_rules() + "\n\n" + STATE_DEPENDENCE_HINT)
    template = (ROOT / "system_prompt.txt").read_text(encoding="utf-8").strip()
    return [{"role": "system", "content": template.replace("{public_rules}", context).replace("{reference_guide}", REFERENCE_GUIDE)},
            {"role": "user", "content": json.dumps(question)}]
