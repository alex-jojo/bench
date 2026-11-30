"""Select longer valid demonstrations while retaining labels on sparse training profiles."""


def contrast_design(profiles, eligible, target_size):
    # A two-item success ends after three calls. Two failed submissions on that
    # profile instead probe all eight catalog entries using their first-use rewards.
    sparse = [p for p in profiles if target_size(p) < 3]
    alternatives = iter(p for p in eligible if p not in profiles and target_size(p) >= 3)
    replacement = {p: next(alternatives) for p in sparse}
    richer = (p for p in profiles if p not in replacement)
    probes = {p: (p, "abcx") for p in sparse}
    for p in sparse:
        probes[next(richer)] = (p, "defy")
    for p in profiles:
        failed, items = probes.get(p, (p, None))
        yield replacement.get(p, p), failed, items


def record_label(labels, key, value):
    if labels.setdefault(key, value) != value:
        raise ValueError(f"Contradictory public evidence for {key}")
