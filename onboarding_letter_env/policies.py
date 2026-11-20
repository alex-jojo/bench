"""Company rules for sections c, d, e and f, in catalog order."""
from .core import TEMPLATES


POLICIES = {
    "OL01": ("T", "E", "M&S", "R"),
    "OL02": ("T&R", "E", "M&S", "R"),
    "OL03": ("T", "E", "S", "R"),
    "OL04": ("T", "E&R", "S", "R"),
    "OL05": ("T&R", "E", "M&S", "R|T"),
    "OL06": ("T&R", "E", "M|S", "R|T"),
    "OL07": ("T", "E&R", "M|S", "R"),
    "OL08": ("T", "E&R", "M|S", "R|T"),
    "OL09": ("T", "E", "M", "R"),
    "OL10": ("T&!E", "E", "M", "R"),
    "OL11": ("T&R", "E", "M", "R|T"),
    "OL12": ("T&R", "E", "S", "R|T"),
}

RULES = {
    "T": (lambda p: p["cohort_training"], "attends cohort training"),
    "T&R": (lambda p: p["cohort_training"] and p["normally_remote"],
            "both attends cohort training and normally works remotely"),
    "T&!E": (lambda p: p["cohort_training"] and not p["company_equipment"],
             "attends cohort training without receiving company equipment"),
    "E": (lambda p: p["company_equipment"], "receives company equipment"),
    "E&R": (lambda p: p["company_equipment"] and p["normally_remote"],
            "both receives company equipment and normally works remotely"),
    "M&S": (lambda p: p["cross_city_move"] and p["support_requested"],
            "both moves to another city and has requested relocation support"),
    "S": (lambda p: p["support_requested"], "has requested relocation support"),
    "M": (lambda p: p["cross_city_move"], "moves to another city"),
    "M|S": (lambda p: p["cross_city_move"] or p["support_requested"],
            "moves to another city or has requested relocation support, including when both apply"),
    "R": (lambda p: p["normally_remote"], "normally works remotely"),
    "R|T": (lambda p: p["normally_remote"] or p["cohort_training"],
            "normally works remotely or attends cohort training, including when both apply"),
}


def policy_text(company):
    lines = [f"Company {company} onboarding letter policy",
             "Include a (appointment) and b (onboarding contact) in every letter."]
    for key, rule in zip("cdef", POLICIES[company]):
        lines.append(f"Include {key} ({TEMPLATES[key][0].lower()}) exactly when the employee {RULES[rule][1]}.")
    lines.append("Never include x (referral award) or y (anniversary benefit).")
    return "\n".join(lines) + "\n"
