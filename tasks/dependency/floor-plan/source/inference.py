"""Infer an office's processing convention and delivery checks from public receipts."""
from collections import deque
from itertools import combinations, product

from .protocol import TARGETS, convention_rules


PRODUCTS = tuple(goal for goal in TARGETS if goal != "complete_model")
MASKS = tuple(frozenset(mask) for n in range(len(PRODUCTS) + 1) for mask in combinations(PRODUCTS, n))


def stock(order):
    return frozenset(order["starting_stock"].removeprefix("The supplied drawing contains ").removesuffix(".").split(", "))


def conventions():
    return [convention_rules(*settings) for settings in product(range(2), range(3), range(2))]


def enabled(rules, name, state):
    rule = rules.get(name)
    return bool(rule and rule["produces"][0] not in state and state.issuperset(rule["requires_all"]))


def routes(rules, start):
    """One shortest legal sequence to each reachable inventory, in deterministic order."""
    paths = {start: ()}
    queue = deque([start])
    while queue:
        before = queue.popleft()
        for name in sorted(rules):
            if enabled(rules, name, before):
                after = before | frozenset(rules[name]["produces"])
                if after not in paths:
                    paths[after] = (*paths[before], name)
                    queue.append(after)
    return paths


def infer(histories):
    candidates = conventions()
    acceptance = {goal: list(MASKS) for goal in TARGETS}
    for order, turns in histories:
        before = stock(order)
        for action, receipt in turns:
            name = action["name"]
            status = receipt["operation"]["status"]
            if name == order["submission_tool"]:
                goal = order["required_output"]
                acceptance[goal] = [mask for mask in acceptance[goal]
                                    if (mask <= before) == (status == "publication_accepted")]
            elif name != "inspect":
                candidates = [rules for rules in candidates if enabled(rules, name, before)
                              == (status == "processing_completed")]
            if status == "processing_completed":
                before = frozenset(receipt["observation"]["available_outputs"])
    if len(candidates) != 1:
        raise ValueError(f"Floor-plan receipts admit {len(candidates)} processing conventions")
    rules, = candidates
    states = routes(rules, frozenset({"source_sheets"}))
    for goal, masks in acceptance.items():
        if not masks or any(len({mask <= state for mask in masks}) != 1 for state in states):
            raise ValueError(f"Ambiguous floor-plan acceptance for {goal}")

    def plan(order):
        mask = acceptance[order["required_output"]][0]
        for after, path in routes(rules, stock(order)).items():
            if mask <= after:
                return [*path, order["submission_tool"]]
        raise ValueError("Unreachable floor-plan delivery")

    return plan, {"compatible_processing_conventions": len(candidates), "candidate_processing_conventions": 12,
                  "identified_delivery_checks": len(acceptance), "reachable_inventories": len(states)}
