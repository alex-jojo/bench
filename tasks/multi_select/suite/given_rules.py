"""Render instance policies for the given_rules condition only."""
from gift_box_env.core import clauses


def boolean_predicate(rule, fields):
    """Expand a signed MR or OL expression into GB's alternatives of conjunctions."""
    return [{fields[token.removeprefix("!")]: not token.startswith("!")
             for token in group.split("&")} for group in rule.split("|")]


def format_policy(title, policy):
    """Use one catalog ID per line. An empty conjunction always applies, None never does."""
    lines = [title + ":"]
    for item, predicate in policy.items():
        if predicate is None:
            condition = "never"
        elif not predicate:
            condition = "always"
        else:
            alternatives = [" and ".join(f"{key}={str(value).lower()}" for key, value in group.items())
                            for group in clauses(predicate)]
            condition = "when " + " or ".join(alternatives)
        lines.append(f"- {item}: {condition}")
    return "\n".join(lines)
