"""Author policies and English instructions for the six paired venues."""
from .core import DEVICES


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

# Each evaluator and its given-rules wording live together.
CONDITIONS = {
    "P": (lambda b: b["presentation"], "there is a presentation"),
    "R": (lambda b: b["remote_attendees"], "there are remote attendees"),
    "T": (lambda b: b["training"], "this is a training session"),
    "L": (lambda b: b["large_meeting"], "this is a large meeting"),
    "G": (lambda b: b["breakout_groups"], "there are breakout groups"),
    "T|L": (lambda b: b["training"] or b["large_meeting"],
            "this is a training session or a large meeting, including when both are true"),
    "R&G": (lambda b: b["remote_attendees"] and b["breakout_groups"],
            "there are both remote attendees and breakout groups"),
    "R|T": (lambda b: b["remote_attendees"] or b["training"],
            "there are remote attendees or this is a training session, including when both are true"),
    "P&R": (lambda b: b["presentation"] and b["remote_attendees"],
            "there is a presentation and there are remote attendees"),
    "T&!G": (lambda b: b["training"] and not b["breakout_groups"],
             "this is a training session without breakout groups"),
    "P&!G": (lambda b: b["presentation"] and not b["breakout_groups"],
             "there is a presentation without breakout groups"),
    "L&!G": (lambda b: b["large_meeting"] and not b["breakout_groups"],
             "this is a large meeting without breakout groups"),
    "G&!P": (lambda b: b["breakout_groups"] and not b["presentation"],
             "there are breakout groups and there is no presentation"),
}


def target_for(booking, instance="MR01"):
    return {"a", "b"} | {device for device, rule in zip("cdef", POLICIES[instance], strict=True)
                         if CONDITIONS[rule][0](booking)}


def policy_text(instance):
    lines = [f"Complete operating policy for {instance}",
             "Turn on main lighting (a) and the door occupancy sign (b) for every meeting."]
    for device, rule in zip("cdef", POLICIES[instance], strict=True):
        article = "" if device == "e" else "the "
        lines.append(f"Turn on {article}{DEVICES[device].lower()} ({device}) exactly when {CONDITIONS[rule][1]}.")
    lines.append("Keep background music (x) and decorative lights (y) off for every meeting. "
                 "Every device outside the required on-set must be off at confirmation.")
    return "\n".join(lines) + "\n"
