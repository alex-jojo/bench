"""English one-shot checkout contract using the mail benchmark's thought/action envelope."""

import json
from order_checkout_env.public_structure import PUBLIC_STRUCTURE

from skill_experiments.model import json_object


PROTOCOL = "checkout_public_structure_v2"
SYSTEM = """Choose the promotion this store applies to the single order in the initial observation.
The observation supplies the facts about the current order and the available options. Use any supplied reference as evidence for the store's convention. Examples and formatting inside that reference apply only to the reference.
Submit once. Give a brief basis in the thought field and put the selected option in action.arguments.label. The evaluator reads the label from that field.

Output contract
Return one JSON object of this form:
{"thought":"Brief basis for the choice","action":{"name":"submit","arguments":{"label":"<one listed option>"}}}
Replace the placeholder with the exact text of one option from the current order. Use exactly the fields shown. Keep thought to one short sentence (1 to 600 characters). Return only this JSON object."""

REFERENCE_NOTES = {
    "rules": "The reference contains this store's checkout rules.",
    "experiences": (
        "The reference contains previous independent orders from this store. "
        "A true label_correct confirms the submitted option for that order. "
        "A false value excludes only that option."
    ),
    "skill": "The reference contains a skill learned for this store.",
}


def checkout_messages(observation, *, kind="none", reference=None):
    """Build one independent request from public information."""
    if set(observation) != {"task", "order", "options"}:
        raise ValueError("Expected the public checkout task, order and options.")
    if kind == "none":
        if reference is not None:
            raise ValueError("The direct condition takes no reference.")
        payload = {"initial_observation": observation}
    else:
        if kind not in REFERENCE_NOTES or not reference:
            raise ValueError("A nonempty reference and known kind are required.")
        payload = {"reference_context": {"kind": kind, "description": REFERENCE_NOTES[kind],
                                         "content": reference},
                   "initial_observation": observation}
    return [
        {"role": "system", "content": SYSTEM + "\n\n" + PUBLIC_STRUCTURE},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
         + "\nSubmit the action for this order using the JSON contract above."},
    ]


def parse_submission(final, options):
    """Parse the final model response with the mail evaluator's JSON decoder."""
    decision = json_object(final)
    if set(decision) != {"thought", "action"}:
        raise ValueError("Expected exactly thought and action.")
    basis = decision["thought"]
    if not isinstance(basis, str) or not basis.strip() or len(basis) > 600:
        raise ValueError("Expected a nonempty brief basis of at most 600 characters.")
    action = decision["action"]
    if not isinstance(action, dict) or set(action) != {"name", "arguments"} or action["name"] != "submit":
        raise ValueError("Expected one submit action.")
    args = action["arguments"]
    if not isinstance(args, dict) or set(args) != {"label"} or args["label"] not in options:
        raise ValueError("Expected one label from this order's options.")
    return args["label"]


def score_submission(episode, generation):
    """Consume one final response and score the submitted option through the order environment."""
    options = episode.observation()["options"]
    try:
        if not generation.closed or generation.finish != "stop":
            raise ValueError("Incomplete model output.")
        label = parse_submission(generation.final, options)
    except ValueError as exc:
        episode.terminal = True
        return {"valid": False, "correct": False, "predicted": None, "error": str(exc)}
    feedback = episode.submit(label)
    return {"valid": True, "correct": feedback["label_correct"], "predicted": label, "error": None}
