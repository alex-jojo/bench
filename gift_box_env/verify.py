"""Reconstruct the rule from public histories and audit frozen cases without inference."""
from collections import Counter, defaultdict
from itertools import combinations

from .core import BUDGET, Box, FIELDS, SHELF, grade, observation, profile_for, required_items
from .dataset import histories, questions, read_json


def profile_number(initial):
    profile = initial["order"]
    assert set(profile) == set(FIELDS) and all(type(v) is bool for v in profile.values())
    assert initial == observation(profile)
    return sum(1 << i for i, field in enumerate(FIELDS) if profile[field])


def candidate_rules():
    rules = set()
    for i, j in combinations(range(5), 2):
        for table in range(16):
            rules.add(tuple(bool(table & (1 << (2 * ((n >> i) & 1) + ((n >> j) & 1))))
                            for n in range(32)))
    return rules


def recover(records):
    groups = defaultdict(list)
    for record in records:
        assert set(record) == {"id", "task_id", "source", "initial", "steps", "outcome"}
        assert record["source"] == "synthetic_script_environment_replay"
        assert set(record["outcome"]) == {"task_success"} and type(record["outcome"]["task_success"]) is bool
        n = profile_number(record["initial"])
        session = Box()
        for row in record["steps"]:
            live = session.step(row["action"])
            assert "reward" not in live
            recorded = row["observation"].copy()
            assert type(recorded.pop("reward")) is int
            assert recorded == live
        assert session.status == "sealed"
        groups[n].append((record["outcome"]["task_success"], session.items))
    assert len(groups) == 10 and len(records) == len({r["id"] for r in records}) == 20
    observed, added = {}, Counter()
    for n, pair in groups.items():
        assert sorted(ok for ok, _ in pair) == [False, True]
        target = next(items for ok, items in pair if ok)
        bad = next(items for ok, items in pair if not ok)
        assert len(set(target)) == len(target)
        excess, missing = Counter(bad) - Counter(target), Counter(target) - Counter(bad)
        assert sum(excess.values()) + sum(missing.values()) == 1
        added.update(excess)
        observed[n] = set(target)
    assert added["x"] >= 1 and added["y"] >= 1
    candidates = candidate_rules()
    assert len(candidates) == 112
    recovered = {}
    for item in SHELF:
        fits = [rule for rule in candidates if all(rule[n] == (item in contents) for n, contents in observed.items())]
        assert len(fits) == 1, (item, len(fits))
        recovered[item] = fits[0]
    return observed, recovered


def sealed(items):
    box = Box()
    for item in items:
        box.step({"tool": "pack", "arguments": {"item": item}})
    box.step({"tool": "seal", "arguments": {}})
    return box


def verify(root):
    records = histories(root)
    training, learned = recover(records)
    # Load author data only after public-only recovery is complete.
    policy = read_json(root / "private/policy.json")
    answers = read_json(root / "private/answers.json")
    assert set(policy) == set(SHELF)
    for n in range(32):
        predicted = {k for k, rule in learned.items() if rule[n]}
        assert predicted == set(required_items(profile_for(n), policy))
    for record in records:
        expected = required_items(record["initial"]["order"], policy)
        remaining = set(expected)
        for step in record["steps"]:
            event, action = step["observation"], step["action"]
            item = action["arguments"].get("item")
            earned = event["ok"] and action["tool"] == "pack" and item in remaining
            assert type(event["reward"]) is int and event["reward"] == int(earned)
            if earned:
                remaining.remove(item)
        replayed = sealed(record["steps"][-1]["observation"]["box"])
        assert grade(replayed, expected)["task_success"] == record["outcome"]["task_success"]

    cases = questions(root)
    assert len(cases) == len(answers) == 12 and {q["id"] for q in cases} == set(answers)
    held_out = {}
    for case in cases:
        n = profile_number(case["initial"])
        assert n not in training and n not in held_out
        expected = set(answers[case["id"]])
        assert set(k for k, rule in learned.items() if rule[n]) == expected
        assert len(answers[case["id"]]) == len(expected)
        held_out[n] = expected
        assert grade(sealed(reversed(answers[case["id"]])), expected)["task_success"]
        for bitmask in range(256):
            items = [item for i, item in enumerate(SHELF) if bitmask & (1 << i)]
            assert grade(sealed(items), expected)["task_success"] == (set(items) == expected)
        assert not grade(sealed([*expected, "a"]), expected)["task_success"]
    for item, truth in learned.items():
        matches = [rule for rule in candidate_rules()
                   if all(rule[n] == (item in expected) for n, expected in held_out.items())]
        assert matches == [truth], ("held-out counterexample missing", item)
    isolated_flips = set()
    for n, m in combinations(held_out, 2):
        if (n ^ m).bit_count() == 1 and len(held_out[n] ^ held_out[m]) == 1:
            isolated_flips.update(held_out[n] ^ held_out[m])
    assert isolated_flips == set("cdef")

    budget = Box()
    for _ in range(BUDGET - 1):
        assert not budget.step("invalid")["ok"]
    assert budget.step('{"tool":"seal","arguments":{}}')["status"] == "sealed"
    budget = Box()
    for _ in range(BUDGET):
        budget.step("invalid")
    assert budget.status == "exhausted" and not grade(budget, [])["task_success"]
    from .design import STORES, policy_for
    (store,) = [store for store in STORES if policy_for(store) == policy]
    return {"instance": store, "passed": True, "training_replays": 20, "successful": 10,
            "failed": 10, "held_out_reference_replays": 12, "train_test_profile_overlap": 0,
            "candidate_functions_per_item": 112, "uniquely_recovered_item_rules": len(learned),
            "single_attribute_single_item_test_flips": sorted(isolated_flips),
            "distinct_item_sets_graded": 256 * len(cases), "model_calls": 0}


def pair_delta(index, order):
    """Independent business specification: exclusive contents of the left and right boxes."""
    wrapped, courier = order["gift_wrap"], order["courier"]
    triggers = (
        (order["birthday"] and not order["member"], "c", ""),
        (order["member"] != order["first_order"], "d", ""),
        (order["birthday"] and order["first_order"], "c", ""),
        (wrapped and courier, "e", ""),
        (wrapped and not courier, "", "f"),
        (wrapped and courier, "e", "f"),
    )
    active, left, right = triggers[index]
    return (set(left), set(right)) if active else (set(), set())


def verify_suite(root):
    from .design import ANCHORS, PAIR_TESTS, STORES
    anchor_signatures, shared_inputs = set(), {}
    votes = defaultdict(Counter)
    checked = []
    pair_counts = {}
    for index, pair in enumerate(PAIR_TESTS):
        pair_rows, policies = [], []
        for store in pair:
            folder = root / store
            checked.append(verify(folder))
            assert checked[-1]["instance"] == store
            qs = {q["id"]: q["initial"] for q in questions(folder)}
            answers = read_json(folder / "private/answers.json")
            for q in ANCHORS:
                assert qs[q] == shared_inputs.setdefault(q, qs[q])
            signature = tuple(tuple(sorted(answers[q])) for q in ANCHORS)
            anchor_signatures.add(signature)
            for q, initial in qs.items():
                votes[profile_number(initial)][tuple(sorted(answers[q]))] += 1
            pair_rows.append((qs, answers))
            policies.append(read_json(folder / "private/policy.json"))
        (left, left_answers), (right, right_answers) = pair_rows
        assert left == right
        for n in range(32):
            order = profile_for(n)
            lbox, rbox = (set(required_items(order, policy)) for policy in policies)
            assert (lbox - rbox, rbox - lbox) == pair_delta(index, order)
        differences = [q for q in left if set(left_answers[q]) != set(right_answers[q])]
        assert len(differences) >= 2
        pair_counts["/".join(pair)] = differences
    assert len(anchor_signatures) == len(STORES) == 12
    return {"passed": True, "stores": len(checked), "training_replays": sum(r["training_replays"] for r in checked),
            "held_out_replays": sum(r["held_out_reference_replays"] for r in checked),
            "unique_public_test_profiles": len(votes), "common_cases": list(ANCHORS),
            "distinct_store_signatures_on_common_cases": len(anchor_signatures),
            "pair_disagreements": pair_counts,
            "best_store_blind_correct": sum(max(counts.values()) for counts in votes.values()),
            "distinct_item_sets_graded": sum(r["distinct_item_sets_graded"] for r in checked),
            "item_rules_recovered": sum(r["uniquely_recovered_item_rules"] for r in checked),
            "model_calls": 0}
