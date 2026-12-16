"""Synthesize a single free-text skill from the public Boolean observations."""
from collections import defaultdict

from .. import boolean_evidence


# The shared L2 system message defines how to resolve conflicting hypotheses.
PROPOSE = """Each bucket contains an L1 skill and its original observations.
Each entry in inputs forms one training triple with the bucket's submitted
label and correct value. The allowed_labels list includes all four options,
even those without a confirmed example. Its order does not imply priority.

Write one English skill that a reader can apply to a new input from this
instance without the histories. Give one complete decision policy.

- Write exactly three conditions in first-match order, followed by a default
  that applies only when all three conditions are false.
- Use each public fact a, b, c, d, e and f exactly once across the three
  conditions. Follow the public condition syntax for this instance.
- Assign one allowed label to each condition and the default. Use each of
  the four labels exactly once.

If several policies fit the evidence, give your best-supported complete
hypothesis and explain any remaining uncertainty separately. Before
answering, check the three conditions, the six facts and the four labels
against the public task structure."""


def evidence(cards, records, labels):
    """Keep all alternatives, including labels absent from historical actions."""
    members = defaultdict(list)
    for record in records:
        members[record["bucket_id"]].append(record["source"])
    buckets = []
    for card in cards:
        bid = card["bucket_id"]
        observed = boolean_evidence.induction_bucket(dict(event=card["event"], evidence=members[bid]))
        buckets.append(dict(bucket_id=bid, skill=card["skill"], **observed))
    return dict(allowed_labels=labels, buckets=buckets)
