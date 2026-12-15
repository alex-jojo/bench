"""OL v3 company policies. Only the appointment is universal."""
from multi_select.given_rules import boolean_predicate, format_policy


# Each row is in section order b, c, d, e, f, x, y. Adjacent companies
# change just one predicate. Each predicate uses one or two signed facts.
CONDITIONAL = "bcdefxy"
POLICIES = {
    "OL01": ("T&!M", "R|!T", "!E&!M", "!M&!S", "E|!R", "T|M", "S|!R"),
    "OL02": ("T&!M", "!T&!R", "!E&!M", "!M&!S", "E|!R", "T|M", "S|!R"),
    "OL03": ("T&M", "!T&!M", "!E&!R", "!S", "!T&!R", "!T|!R", "T|M"),
    "OL04": ("T&M", "!T&!M", "R|!E", "!S", "!T&!R", "!T|!R", "T|M"),
    "OL05": ("S&!T", "!T|!R", "S|!E", "!M", "T|!R", "T|M", "S|!M"),
    "OL06": ("S&!T", "!T|!R", "S|!E", "!S", "T|!R", "T|M", "S|!M"),
    "OL07": ("M&!S", "M&!T", "T|!E", "!M", "!M|!R", "E|!T", "E|!S"),
    "OL08": ("M&!S", "M&!T", "T|!E", "!M", "!E&!R", "E|!T", "E|!S"),
    "OL09": ("S&!R", "!T&!R", "!T&!E", "!M&!S", "!M&!R", "!T|!E", "T|M"),
    "OL10": ("S&!R", "!T&!M", "!T&!E", "!M&!S", "!M&!R", "!T|!E", "T|M"),
    "OL11": ("M&R", "M&!T", "!E&!R", "!M", "!S&!R", "S|!M", "M|!T"),
    "OL12": ("M&R", "M&!T", "!E&!R", "!S", "!S&!R", "S|!M", "M|!T"),
}

FACTS = {
    "T": "cohort_training",
    "E": "company_equipment",
    "M": "cross_city_move",
    "S": "support_requested",
    "R": "normally_remote",
}


def terms(rule):
    """A single literal, a conjunction or an inclusive disjunction."""
    operator = "|" if "|" in rule else "&"
    return operator, rule.split(operator)


def applies(rule, flags):
    operator, literals = terms(rule)
    combine = any if operator == "|" else all
    return combine(flags[FACTS[token[-1]]] != token.startswith("!") for token in literals)


def policy_text(company):
    policy = {"a": {}}
    for key, rule in zip(CONDITIONAL, POLICIES[company], strict=True):
        policy[key] = boolean_predicate(rule, FACTS)
    return format_policy(f"Complete section policy for {company}", policy) + "\n"
