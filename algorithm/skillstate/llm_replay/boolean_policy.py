"""Synthesize a single free-text skill from the public Boolean observations."""
from collections import defaultdict

from .. import boolean_evidence


PROPOSE = """Write a reusable English skill that helps solve new inputs in this
instance. Compare all twenty observations with the selected L1 hypotheses.
Use the public fact definitions to check how conditions and their priority
explain the observed submissions. A correct submission identifies the winner
for that input. An incorrect one excludes only the submitted label.
An option can have no confirmed examples.

Explain how to apply the best supported conclusions to a new observation.
Distinguish uncertain alternatives when the training evidence cannot decide
between them. Labels, frequencies and record IDs are not input features.
Choose whatever presentation makes the skill useful to a reader."""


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
