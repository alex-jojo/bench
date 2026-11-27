"""Use the single-trajectory state baseline's public input for a SkillRefiner summary."""
import json


STATE_SUMMARY = "state_transition_evidence_v1"
PROMPTS_FILE = "state_summary_prompts.json"
OUTPUT = """Return one English JSON object. Write "observations" first as an array of strings, then "summary" as a short string.

In observations, go through the trajectory in order. Cite the trajectory ID and step number. Copy the state values before the action, the recorded action, and the state values after it, keeping their original IDs and order. State the observable pre-action condition and describe the change, including an unchanged state where it occurs.

In summary, group evidence by action and observed condition. Check that each proposed effect reproduces the recorded after-state from its before-state. Where the evidence fits several rules, report the observed effect and leave the alternatives open. The terminal reward describes the whole attempt. Steps from successful and unsuccessful attempts both provide transition evidence."""


def uses_state_summaries(adapter):
    schema = getattr(adapter, "skill_schema", "") or ""
    return schema.startswith("state_prediction/") or getattr(adapter, "name", None) == "puzzle"


def check_state_evidence(adapter, instance, record, user):
    trajectory = record["trace"] if getattr(adapter, "name", None) == "puzzle" else record
    if json.loads(user["content"]) != {"trajectories": [trajectory]}:
        raise ValueError(f"Baseline evidence differs from the public trajectory for {instance}/{adapter.training_id(record)}")


def summary_messages(adapter, instance, record, rules):
    ident = adapter.training_id(record)
    if hasattr(adapter, "induction_messages"):
        baseline = adapter.induction_messages(instance, ident)
    else:
        # The four-environment launcher reads the already frozen baseline messages.
        baseline = adapter.pack["induction"][ident]
    system, user = baseline
    prefix, separator, _ = system["content"].rpartition("\n\n### Skill output\n\n")
    if (not separator or system["role"] != "system" or user["role"] != "user"
            or not prefix.startswith(rules + "\n\n")):
        raise ValueError(f"Unexpected single-trajectory baseline prompt for {instance}/{ident}")
    check_state_evidence(adapter, instance, record, user)
    return [{"role": "system", "content": prefix + "\n\n### Summary output\n\n" + OUTPUT}, user]
