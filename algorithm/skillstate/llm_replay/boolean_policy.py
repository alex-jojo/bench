"""One ordered classification proposal for all submissions in a Boolean instance."""
from collections import defaultdict
import re

from .. import boolean_evidence
from . import action_rules


PROPOSE = """Infer a single ordered decision list for this instance. Compare all
twenty independent inputs across the buckets. Derive a through f for each input
using the public definitions. Each bucket groups inputs by submitted label and
Boolean correct. Treat the L1 skills as hypotheses. Prefer observations when a
skill disagrees. A true result fixes the winning label. A false result excludes
only the submitted label for that input. A label may have no confirmed examples.

Find the simplest policy consistent with the evidence and public condition
syntax. Check overlaps in order. An earlier match can mask a later true
condition. Do not use label order, frequency, IDs or correctness as features.
Where explanations tie, give one best hypothesis and describe consequential
alternatives in unresolved.

Return JSON with rules and unresolved. In rules put one rule with id "R1" and
event {"submitted":"*"}. Write exactly four branches in priority order.
Use when for each of three conditions, followed by when="default".
Use lowercase fact letters a through f exactly once in total.
Use uppercase AND and OR, with parentheses for mixed operators. Set each effect
to one exact allowed label, using all four labels once. Cite relevant bucket
IDs only in supporting_buckets, including elimination evidence when needed."""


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


def proposal(prefix, cards, labels):
    schema = action_rules.policy_schema({"submitted": "*"}, cards)
    branches = schema["properties"]["rules"]["items"]["properties"]["branches"]
    branches.update(minItems=4, maxItems=4)
    branches["items"]["properties"]["effect"] = {"enum": labels}
    validate_rule = action_rules.validator(schema)

    # Validate only the public grammar. No prediction or replay is performed here.
    shapes = {"x", "x AND x", "x OR x", "x AND x AND x", "x OR x OR x"}
    if prefix == "MX":
        shapes.update({"(x AND x) OR x", "x AND x OR x"})
    elif prefix in ("CO", "HT"):
        shapes.update({"x AND (x OR x)", "x OR (x AND x)"})

    def validate(policy):
        rule, = validate_rule(policy)["rules"]
        first, second, third, default = rule["branches"]
        if default["when"].strip().lower() != "default":
            raise ValueError('The last branch must have when="default"')
        if {b["effect"] for b in rule["branches"]} != set(labels):
            raise ValueError("Use each allowed label exactly once, including the default")
        facts = []
        for branch in (first, second, third):
            condition = " ".join(branch["when"].split())
            letters = re.findall(r"[a-f]", condition)
            if "x" in condition or re.sub(r"[a-f]", "x", condition) not in shapes:
                raise ValueError(f"Invalid {prefix} condition {condition!r}. Follow the public syntax for a through f")
            facts.extend(letters)
        if sorted(facts) != list("abcdef"):
            raise ValueError(f"Use each fact a through f exactly once across the conditions. Received {facts}")
        return policy

    return schema, validate


def render(policy):
    rule, = policy["rules"]
    lines = ["Apply the first matching condition. Use the default if none matches.", ""]
    for index, branch in enumerate(rule["branches"], 1):
        lines.append(f"{index}. {branch['when'].strip()} -> {branch['effect']}")
    if policy["unresolved"]:
        lines.extend(["", "## Unresolved", "", *("- " + note for note in policy["unresolved"])])
    return "\n".join(lines) + "\n"
