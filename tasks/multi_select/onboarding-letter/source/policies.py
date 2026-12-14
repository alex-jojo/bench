"""OL v3 company policies. Only the appointment is universal."""
from .core import CATALOG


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

# Positive and negative phrases complete "the employee ...".
FACTS = {
    "T": ("cohort_training", "attends cohort training", "does not attend cohort training"),
    "E": ("company_equipment", "receives company equipment", "receives no company equipment"),
    "M": ("cross_city_move", "moves from another city", "stays in the same city"),
    "S": ("support_requested", "has requested relocation support", "has not requested relocation support"),
    "R": ("normally_remote", "usually works remotely", "usually works on site"),
}


def terms(rule):
    """A single literal, a conjunction or an inclusive disjunction."""
    operator = "|" if "|" in rule else "&"
    return operator, rule.split(operator)


def applies(rule, flags):
    operator, literals = terms(rule)
    combine = any if operator == "|" else all
    return combine(flags[FACTS[token[-1]][0]] != token.startswith("!") for token in literals)


def describe(rule):
    operator, literals = terms(rule)
    phrases = [FACTS[token[-1]][2 if token.startswith("!") else 1] for token in literals]
    if operator == "|":
        return " or ".join(phrases) + ", or both"
    return " and ".join(phrases)


def policy_text(company):
    lines = [f"Section policy for {company}", "Always include a (Appointment)."]
    for key, rule in zip(CONDITIONAL, POLICIES[company], strict=True):
        title = CATALOG[key]["title"]
        lines.append(f"Include {key} ({title}) exactly when the employee {describe(rule)}.")
    return "\n".join(lines) + "\n"
