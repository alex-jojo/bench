"""Build the same model-facing messages as the MR v2 benchmark."""
import json

from .core import ROOT, data_for, initial_observation, questions
from .scenarios import organizer_note, room_task, table, with_reference
from .transcript import demonstrations, experience


def get_case(instance, case_id):
    for case in questions(instance):
        if case["id"] == case_id:
            return case
    raise ValueError(f"Unknown booking: {instance}/{case_id}")


def histories(instance):
    path = data_for(instance) / "public/training/trajectories.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def learning_rules():
    """Return the shared public context for learning from interactive histories."""
    return (ROOT / "learning.txt").read_text(encoding="utf-8").strip()


def opening(instance, case_id, condition="direct", *, protocol="interactive", skill=None):
    """Return two chat messages. Only given_rules reads the venue policy file."""
    if (condition == "skill") != (skill is not None):
        raise ValueError("Supply a skill only with the skill condition.")
    initial = initial_observation(get_case(instance, case_id), instance)
    if protocol == "interactive":
        body = room_task(case_id, initial)
    elif protocol == "selection":
        body = "\n\n".join((
            f"# Room setup · {instance}/{case_id}",
            organizer_note(initial["booking"]),
            "Which devices should be on when the room is ready?",
            table(("ID", "Device"), initial["devices"].items()),
        ))
    else:
        raise ValueError(f"Unknown protocol: {protocol}")
    system = (ROOT / f"{protocol}.txt").read_text(encoding="utf-8").strip()
    if condition == "given_rules":
        policy = (data_for(instance) / "private/policy.txt").read_text(encoding="utf-8").strip()
        body = with_reference(body, "rules", policy)
    elif condition == "direct20":
        records = histories(instance)
        if protocol == "interactive":
            return demonstrations({"role": "system", "content": system}, {"role": "user", "content": body}, records)
        evidence = "\n".join(json.dumps(experience(r), separators=(",", ":")) for r in records)
        body = with_reference(body, "experiences", evidence)
    elif condition == "skill":
        body = with_reference(body, "skill", skill)
    elif condition != "direct":
        raise ValueError(f"Unknown condition: {condition}")
    return [{"role": "system", "content": system}, {"role": "user", "content": body}]
