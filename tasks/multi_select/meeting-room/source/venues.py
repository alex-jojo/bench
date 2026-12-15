"""Author policies and Given Rules for the six paired venues."""
from multi_select.given_rules import boolean_predicate, format_policy

from .core import FIELDS


# The four columns are projector, video terminal, amplification and shared whiteboard.
POLICIES = {
    "MR01": ("P", "R", "T|L", "R&G"),
    "MR02": ("P", "R", "L", "R&G"),
    "MR03": ("P", "R|T", "L", "G"),
    "MR04": ("P&R", "R|T", "L", "G"),
    "MR05": ("P", "R", "T", "R&G"),
    "MR06": ("P", "R", "T", "G"),
    "MR07": ("P", "R", "T|L", "G"),
    "MR08": ("P", "R|T", "T|L", "G"),
    "MR09": ("P", "R|T", "T&!G", "R&G"),
    "MR10": ("P&!G", "R|T", "T&!G", "R&G"),
    "MR11": ("P", "R", "L&!G", "G"),
    "MR12": ("P", "R", "L&!G", "G&!P"),
}

# Independent reference evaluators for the generated policy text.
CONDITIONS = {
    "P": lambda b: b["presentation"],
    "R": lambda b: b["remote_attendees"],
    "T": lambda b: b["training"],
    "L": lambda b: b["large_meeting"],
    "G": lambda b: b["breakout_groups"],
    "T|L": lambda b: b["training"] or b["large_meeting"],
    "R&G": lambda b: b["remote_attendees"] and b["breakout_groups"],
    "R|T": lambda b: b["remote_attendees"] or b["training"],
    "P&R": lambda b: b["presentation"] and b["remote_attendees"],
    "T&!G": lambda b: b["training"] and not b["breakout_groups"],
    "P&!G": lambda b: b["presentation"] and not b["breakout_groups"],
    "L&!G": lambda b: b["large_meeting"] and not b["breakout_groups"],
    "G&!P": lambda b: b["breakout_groups"] and not b["presentation"],
}


def target_for(booking, instance="MR01"):
    return {"a", "b"} | {device for device, rule in zip("cdef", POLICIES[instance], strict=True)
                         if CONDITIONS[rule](booking)}


def policy_text(instance):
    fields = dict(zip("PRTLG", FIELDS, strict=True))
    policy = {"a": {}, "b": {}}
    for device, rule in zip("cdef", POLICIES[instance], strict=True):
        policy[device] = boolean_predicate(rule, fields)
    policy.update(x=None, y=None)
    return format_policy(f"Complete operating policy for {instance}", policy) + "\n"
