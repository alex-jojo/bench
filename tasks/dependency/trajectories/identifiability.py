"""Check equivalence of every evidence-consistent AND rule on reachable inventories."""
from collections import defaultdict, deque
from itertools import combinations, product

from .public_plans import stock


def compatible_masks(accepted, rejected):
    if not accepted:
        raise ValueError("No positive observation for an AND rule")
    common = sorted(set.intersection(*accepted))
    return [set(mask) for size in range(len(common) + 1) for mask in combinations(common, size)
            if all(not set(mask) <= before for before in rejected)]


def identifiable(histories):
    positive, negative = defaultdict(list), defaultdict(list)
    submitted, refused = defaultdict(list), defaultdict(list)
    catalog = histories[0][0]["tools"]
    products = {name: entry["produces"] for name, entry in catalog.items() if "produces" in entry}
    for order, turns in histories:
        present = stock(order)
        # A supplied part was manufactured legally, so all its prerequisites are present.
        for name, out in products.items():
            if out in present:
                positive[name].append(present - {out})
        for action, receipt in turns:
            name = action["name"]
            status = receipt["operation"]["status"]
            if status == "processing_completed":
                positive[name].append(present)
                present = set(receipt["observation"]["available_outputs"])
            elif status == "candidate_void" and name in products and products[name] not in present:
                negative[name].append(present)
            elif name == order["submission_tool"]:
                if status == "publication_accepted":
                    submitted[order["required_output"]].append(present)
                elif status == "publication_rejected":
                    refused[order["required_output"]].append(present)

    processing = {name: compatible_masks(positive[name], negative[name]) for name in products}
    acceptance = {goal: compatible_masks(samples, refused[goal]) for goal, samples in submitted.items()
                  if goal not in products.values()}
    pending = deque([frozenset()])
    reachable = set()
    while pending:
        ready = pending.popleft()
        if ready in reachable:
            continue
        reachable.add(ready)
        for name, masks in (processing | acceptance).items():
            output = products.get(name)
            if output in ready:
                continue
            decisions = {mask <= ready for mask in masks}
            if len(decisions) != 1:
                raise ValueError(f"Ambiguous {name} at {sorted(ready)}")
            if output and True in decisions:
                pending.append(ready | {output})
    return {"reachable_inventories": len(reachable), "processing_rules": len(products),
            "product_acceptance_rules": len(acceptance)}


def component_closures(histories):
    """Recover the necessary outputs from progress, and sufficient inputs from legal installs."""
    outputs = {name: tool["produces"] for name, tool in histories[0][0]["tools"].items() if "produces" in tool}
    sufficient = defaultdict(list)
    necessary = {out: set() for out in outputs.values()}
    for order, turns in histories:
        present = stock(order)
        target = order["required_output"]
        score = 0
        for action, receipt in turns:
            if receipt["operation"]["status"] == "processing_completed":
                out = outputs[action["name"]]
                sufficient[out].append(present)
                present = set(receipt["observation"]["available_outputs"])
                if target in necessary and target != out and receipt["process_score"] > score:
                    necessary[target].add(out)
            score = receipt["process_score"]
    for target, ancestors in necessary.items():
        pending = list(ancestors)
        while pending:
            extra = necessary[pending.pop()] - ancestors
            ancestors.update(extra)
            pending.extend(extra)
        if not sufficient[target] or set.intersection(*sufficient[target]) != ancestors:
            raise ValueError(f"Public observations do not determine the prerequisites of {target}")
    return {"uniquely_recovered_ancestor_sets": len(necessary)}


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
