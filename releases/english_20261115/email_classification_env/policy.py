"""Ordered Boolean DNF policies; instance rules are supplied as data."""
LABELS = ("P0", "P1", "P2", "P3")

def classify(x, policy):
    if set(x) != set("abcdef") or any(type(v) is not int or v not in (0, 1) for v in x.values()):
        raise ValueError("expected six integer bits a..f")
    for rule in policy["rules"]:
        if any(all(x[v] for v in term) for term in rule["any_of"]):
            return rule["label"]
    return policy["default"]
