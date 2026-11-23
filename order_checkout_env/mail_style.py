"""Model-facing messages and scoring for the balanced checkout benchmark."""
from skill_experiments import bool_protocol

PROTOCOL = bool_protocol.PROTOCOL


def checkout_messages(observation, *, kind="none", reference=None):
    if set(observation) != {"task", "order", "options"}:
        raise ValueError("Expected the public checkout task, order and options.")
    return bool_protocol.messages("OD", observation, kind, reference)


def parse_submission(final, options):
    label = bool_protocol.parse_label(final, options)
    if label is None:
        raise ValueError("Expected one JSON label from the listed checkout options.")
    return label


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
