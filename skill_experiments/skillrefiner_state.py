"""Use the single-trajectory state baseline's public input for a SkillRefiner summary."""
import json


STATE_SUMMARY = "state_transition_evidence_v1"
PROMPTS_FILE = "state_summary_prompts.json"
OUTPUT = """Compare the complete state before and after each recorded action. For each informative step, identify the action, its observable pre-action conditions, and what changed or stayed the same. Cite the trajectory ID and step number. Check each candidate effect against the cited states and any other applicable steps in this trajectory. Keep unresolved alternatives explicit.

The terminal reward describes the outcome of the whole attempt. Use transitions from successful and unsuccessful attempts alike. Ground claims in the recorded states and actions.

Return one English JSON object with "summary" (a concise account of the supported transition rules and their limits) and "observations" (an array of strings citing the step evidence)."""


def uses_state_summaries(adapter):
    schema = getattr(adapter, "skill_schema", "") or ""
    return schema.startswith("state_prediction/") or getattr(adapter, "name", None) == "puzzle"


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
    trajectory = record["trace"] if getattr(adapter, "name", None) == "puzzle" else record
    if json.loads(user["content"]) != {"trajectories": [trajectory]}:
        raise ValueError(f"Baseline evidence differs from the public trajectory for {instance}/{ident}")
    return [{"role": "system", "content": prefix + "\n\n### Summary output\n\n" + OUTPUT}, user]
