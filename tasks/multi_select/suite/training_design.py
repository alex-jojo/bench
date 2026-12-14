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


def exploratory_orders(targets, allowed, catalog, rng, *, keep=()):
    """Design MR and OL histories without changing the order of the public requests."""
    if len(allowed) != 20 or len(set(allowed)) != 20:
        raise ValueError("Expected twenty distinct training profiles")
    # Randomize the search separately so early record IDs do not predict success.
    profiles = rng.sample(allowed, len(allowed))
    eligible = [n for n in profiles if 3 <= len(targets[n]) <= 7]
    candidates = boolean_rules()
    witnesses = set()
    for key in catalog:
        truth = tuple(key in target for target in targets)
        if truth not in candidates:
            raise ValueError(f"Unsupported rule for {key}")
        for rule in candidates - {truth}:
            witnesses.add(sum(1 << n for n in eligible if truth[n] != rule[n]))
    witnesses = sorted(witnesses, key=int.bit_count)

    # Success-only recovery needs an absence to distinguish a rule from always-on.
    absent = {k: sum(k not in targets[n] for n in profiles) for k in catalog}
    minimum = {k: min(2, count - 1) for k, count in absent.items() if count}
    if any(count < 1 for count in minimum.values()):
        raise ValueError("A single absence cannot cover both a success and an explicit negative")
    # Compare a small sample of feasible splits on training evidence alone.
    designs = []
    for success in combinations(eligible, 10):
        mask = sum(1 << n for n in success)
        if not all(mask & diff for diff in witnesses):
            continue
        failures = [n for n in profiles if n not in success]
        # Two omissions preserve examples of incomplete submissions. The other
        # eight failures retain all required options and try up to four extras.
        for omitted in combinations([n for n in failures if len(targets[n]) >= 4], 2):
            probes = [n for n in failures if n not in omitted]
            if any(len(targets[n]) >= 7 for n in probes):
                continue
            options = {k: [n for n in probes if k not in targets[n]] for k in minimum}
            if any(len(ns) < minimum[k] for k, ns in options.items()):
                continue
            selected = {n: set(targets[n]) for n in profiles}
            for n in omitted:
                # Preserve scarce positive examples.
                choices = sorted(selected[n].difference(keep))
                key = max(choices, key=lambda k: sum(k in ids for ids in selected.values()))
                selected[n].remove(key)
            score = _add_probes(selected, options, probes, minimum, candidates)
            if score is not None:
                designs.append((score, success, selected))
                break
        if len(designs) == 8:
            break
    if not designs:
        raise ValueError("No ten-success design meets the negative coverage requirements")
    _, success, selected = max(designs, key=lambda design: design[0])
    return success, selected


def _add_probes(selected, options, probes, minimum, candidates):
    """Allocate sixteen explicit negatives across the eight exploratory orders."""
    fits = {}
    for key in options:
        positive = [n for n, ids in selected.items() if key in ids]
        fits[key] = [r for r in candidates if all(r[n] for n in positive)]
    used = {k: [] for k in options}
    counts = dict.fromkeys(probes, 0)

    def gain(pair):
        # Exclude the true rule from the denominator. Break ties in favor
        # of different attribute combinations and orders with fewer extras.
        k, n = pair
        eliminated = sum(r[n] for r in fits[k])
        distance = min(((n ^ m).bit_count() for m in used[k]), default=0)
        return eliminated / max(1, len(fits[k]) - 1), distance, -counts[n]

    for _ in range(16):
        moves = [(k, n) for k, ns in options.items() for n in ns
                 if len(selected[n]) < 7 and counts[n] < 4 and k not in selected[n]]
        needed = [k for k in options if len(used[k]) < minimum[k]]
        if needed:
            key = min(needed, key=lambda k: len(options[k]))
            moves = [pair for pair in moves if pair[0] == key]
        elif not all(counts.values()):
            moves = [pair for pair in moves if not counts[pair[1]]]
        if not moves:
            return None
        key, n = max(moves, key=gain)
        selected[n].add(key)
        used[key].append(n)
        counts[n] += 1
        fits[key] = [r for r in fits[key] if not r[n]]
    if not all(counts.values()):
        return None
    # Prefer more rules identified by actions alone, then fewer remaining alternatives.
    return sum(len(rs) == 1 for rs in fits.values()), -sum(len(rs) for rs in fits.values())


def verify_exploration(examples, catalog):
    """Audit the executed sets against targets after replaying all twenty orders."""
    negatives = {k: 0 for k in catalog}
    omissions = probes = 0
    for selected, target in examples:
        if selected == target:
            continue
        extra = selected - target
        if extra:
            assert target <= selected and 1 <= len(extra) <= 4
            probes += 1
            for k in extra:
                negatives[k] += 1
        else:
            assert len(target - selected) == 1
            omissions += 1
    assert len(examples) == 20 and (omissions, probes) == (2, 8)
    assert sum(negatives.values()) == 16
    for k, count in negatives.items():
        absent = sum(k not in target for _, target in examples)
        if absent:
            assert count >= min(2, absent - 1) >= 1, (k, count, absent)
    return negatives


def record_label(labels, key, value):
    if labels.setdefault(key, value) != value:
        raise ValueError(f"Contradictory public evidence for {key}")
