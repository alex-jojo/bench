"""Recover export dependencies and plan upgrades from historical public receipts."""
from itertools import product


def export_behavior(histories):
    """Recover the chain and every allowed release pair from public check receipts."""
    releases = histories[0][0]["available_releases"]
    edges = set()
    accepted = []
    forbidden = set()
    for order, turns in histories:
        for action, receipt in turns:
            if action["name"] != "check_upgrade":
                continue
            proposal = order["installed"] | action["arguments"]["changes"]
            if receipt["feature_checks"]["Export"]:
                accepted.append(proposal)
            else:
                parent, child = receipt["failed_link"]
                edges.add((parent, child))
                forbidden.add((parent, proposal[parent], child, proposal[child]))

    chain = ["Export"]
    parents = dict(edges)
    while chain[-1] in parents:
        child = parents[chain[-1]]
        if child in chain:
            raise ValueError("Cycle in observed export failures")
        chain.append(child)
    if len(edges) != len(releases) - 1 or set(chain) != set(releases):
        raise ValueError("Failed checks do not identify the entire export chain")
    allowed = {(p, s[p], c, s[c]) for p, c in edges for s in accepted}
    universe = {(p, a, c, b) for p, c in edges for a in releases[p] for b in releases[c]}
    if allowed & forbidden or allowed | forbidden != universe:
        raise ValueError("Public export probes leave unresolved or contradictory release pairs")
    names = sorted(releases)
    vectors = product(*(releases[k] for k in names))
    known = {tuple(s[k] for k in names) for s in accepted}
    total = 0
    for versions in vectors:
        s = dict(zip(names, versions))
        works = all((p, s[p], c, s[c]) in allowed for p, c in edges)
        if works != (versions in known):
            raise ValueError("Recovered export table disagrees with the working installations")
        total += 1
    return {"identified_dependency_links": len(edges), "resolved_release_pairs": len(universe),
            "classified_installations": total, "accepted_installations": len(known)}


def release_planner(histories):
    working = []
    for order, turns in histories:
        for action, receipt in turns:
            if receipt.get("feature_checks", {}).get("Export"):
                working.append(order["installed"] | action["arguments"]["changes"])

    def plan(order):
        installed = order["installed"]
        candidates = [state for state in working if all(state[k] == v for k, v in order["required"].items())
                      and all(state[k] == installed[k] for k in order["pinned"])]
        def rank(state):
            changes = sum(v != installed[k] for k, v in state.items())
            return (-state["PDF"] if order["objective"] == "highest_pdf_then_fewest_changes" else 0, changes)
        best = min(candidates, key=rank)
        return [{"name": "submit_upgrade", "arguments": {"work_order_id": order["work_order_id"],
                 "changes": {k: v for k, v in best.items() if v != installed[k]}}}]
    return plan
