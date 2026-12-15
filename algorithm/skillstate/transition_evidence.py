"""One-step evidence and prompts for the four public state prediction tasks."""
from collections import defaultdict

from . import l1_prompts


# Bucket encodings describe observations. Public action semantics come from the benchmark.
EFFECT_FORMAT = """In the observed effect, JSON Pointer indices start at zero.
level_delta is after minus before. A permutation lists the zero-based
input index for each output position."""


def action_name(event):
    """Use the scalar action shown to the solver while retaining full events for grouping."""
    name, = [event[key] for key in ("button", "valve", "key") if key in event]
    return name


INDUCE = """Infer when this action produces the observed effect. The rows were
selected for the same action and effect. Their agreement alone cannot justify
an unconditional rule. Use the public task guide to classify each before
state. Find a shared condition relevant to the action and check which
other properties vary. Compare each before with next_state to identify
the exact update, including what stays unchanged.
Write a rule that states the action, a condition testable on before, and
how to compute the complete next state when it applies. Leave other cases
open. Mark single examples or ambiguous conditions as tentative. Omit IDs
and example lists. Return only a JSON object with one concise English paragraph
in the skill field."""

REVIEW = l1_prompts.CHECK_CLAIM + """

Determine scope from before and action. Compare each applicable prediction with next_state,
including unchanged values. One update can produce different observed changes.
Return counterexample for a violated claim, including a stated necessary
condition or universal rule. Return no_counterexample for agreement or a
record clearly outside the stated scope. Do not infer the converse. Return
uncertain if the evidence cannot settle the claim. Return only JSON with
verdict, claim and reason. Cite decisive values in reason. Limit each text
field to 30 words."""

REWRITE = l1_prompts.REBUILD + """

Use in_bucket before and expected as positive examples. In
cross_feedback use before and next_state to check each alleged counterexample.
Identify the update that reproduces the positive examples. Compare their
pre-action properties with those of records where that update fails. Use
the public task guide to find a condition that separates the two groups.
A different observed change can still follow the same update.
Write the action, the condition on before and the exact update for the full
result, preserving unaffected values. Leave other cases open. Omit example
lists and IDs. Return only JSON with skill, one English paragraph of at most
150 words."""

PROPOSE = """Write one rule for the supplied action that computes the complete
next_state after one application. Each bucket contains an L1 hypothesis
and the observed transitions for that effect. Compare all before and
next_state pairs. One update can explain several observed effects.

Use only the original state and public action information in when. Make
branches mutually exclusive. In effect give an exact reusable update and
preserve unaffected values. Merge equivalent transformations and describe
any remaining ambiguity in unresolved. Cite bucket IDs only in
supporting_buckets. Do not enumerate training states or plan a sequence.
Return the rule in the requested JSON schema."""


def transition(row):
    """Drop episode goals, budgets, IDs and terminal feedback from both snapshots."""
    state = row["condition"]["state"]
    field = "colors" if "colors" in state else "value"
    return dict(before=state[field], next_state=row["after_state"][field])


def proposal_evidence(action, cards, records):
    by_bucket = defaultdict(list)
    for row in records:
        by_bucket[row["bucket_id"]].append(transition(row["source"]))
    return dict(action=action, buckets=[
        dict(bucket_id=c["bucket_id"], skill=c["skill"], effect=c["effect"],
             transitions=by_bucket[c["bucket_id"]]) for c in cards
    ])
