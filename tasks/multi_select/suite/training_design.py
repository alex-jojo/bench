"""Choose ten successful orders whose public evidence distinguishes the catalog rules."""
from itertools import combinations


def boolean_rules():
    """Truth tables indexed by the five-bit profile number."""
    return {tuple(bool(table & (1 << (2 * ((n >> i) & 1) + ((n >> j) & 1))))
                  for n in range(32))
            for i, j in combinations(range(5), 2) for table in range(16)}


def successful_orders(targets, failure_labels, catalog, rng):
    """Each eligible profile will appear once. A success adds a full catalog label."""
    eligible = list(failure_labels)
    rich = [p for p in eligible if len(targets[p]) >= 3]
    if len(eligible) != 20 or len(rich) < 10:
        raise ValueError("Need twenty distinct orders, including ten with at least three actions")
    rng.shuffle(rich)
    witnesses = []
    candidates = boolean_rules()
    for item in catalog:
        truth = tuple(item in target for target in targets)
        if truth not in candidates:
            raise ValueError(f"Rule for {item} exceeds the two-attribute contract")
        for candidate in candidates - {truth}:
            differs = {p for p in eligible if candidate[p] != truth[p]}
            if any(item in failure_labels[p] for p in differs):
                continue  # Either outcome already labels this item on that order.
            witnesses.append(differs)

    # Each remaining alternative needs a successful order on which it disagrees.
    selected = set()
    for _ in range(10):
        best = max(rich, key=lambda p: sum(p in choices for choices in witnesses))
        selected.add(best)
        rich.remove(best)
        witnesses = [choices for choices in witnesses if best not in choices]
    if witnesses:
        raise ValueError(f"Ten successful orders left {len(witnesses)} alternative rules")
    return selected


def record_label(labels, key, value):
    if labels.setdefault(key, value) != value:
        raise ValueError(f"Contradictory public evidence for {key}")
