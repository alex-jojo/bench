"""Synthesize a single free-text skill from the public Boolean observations."""
from collections import defaultdict

from .. import boolean_evidence


# The shared CHECK_EVIDENCE instruction precedes this field mapping.
PROPOSE = """Each bucket contains an L1 skill and its original observations.
Each entry in inputs forms one training triple with the bucket's submitted
label and correct value. The allowed_labels list includes all four options,
even those without a confirmed example. Its order does not imply priority.

Write one English skill for a reader who will see a new input from this
instance without the histories. Explain the supported conditions on the
public facts, their first-match order and the default. Describe uncertainty
where the evidence leaves alternatives open. Use your own words and format."""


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
