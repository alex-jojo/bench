"""Plan from opening work orders, submitted actions and public receipts only."""
from collections import defaultdict
import re

from report_refresh_env.verify_grouped_histories import PublicLedger


def stock(order):
    text = order["starting_stock"]
    if "_ready" in text or any(name.startswith("install_") for name in order["tools"]):
        return set(re.findall(r"\b[a-z]+_ready\b", text))
    # The workshop opening spells out the product label, which is also public
    # in each tool description ("... to produce its <label>.").
    return {entry["produces"] for entry in order["tools"].values() if "produces" in entry
            and entry["description"].split(" to produce its ")[-1].rstrip(".") + " is already present" in text}


def processing_planner(histories):
    before_processing = defaultdict(list)
    before_submission = defaultdict(list)
    for opening, turns in histories:
        present = stock(opening)
        # Supplied outputs also certify their prerequisites under the closed-stock contract.
        for name, entry in opening["tools"].items():
            if entry.get("produces") in present:
                before_processing[name].append(present - {entry["produces"]})
        for action, receipt in turns:
            status = receipt["operation"]["status"]
            if status == "processing_completed":
                before_processing[action["name"]].append(present)
                present = set(receipt["observation"]["available_outputs"])
            elif status == "publication_accepted":
                before_submission[opening["required_output"]].append(present)

    def plan(order):
        producers = {entry["produces"]: name for name, entry in order["tools"].items() if "produces" in entry}
        required = set(order["required_output"].split(" AND "))
        if not required <= producers.keys():
            required = set.intersection(*before_submission[order["required_output"]])
        present = stock(order)
        result = []
        visiting = set()

        def produce(output):
            if output in present:
                return
            name = producers[output]
            if name in visiting or not before_processing[name]:
                raise ValueError(f"Insufficient public evidence for {name}")
            visiting.add(name)
            for dependency in sorted(set.intersection(*before_processing[name])):
                produce(dependency)
            visiting.remove(name)
            present.add(output)
            result.append(name)

        for output in sorted(required):
            produce(output)
        return result + [order["submission_tool"]]
    return plan


def ledger_planner(histories):
    opening = histories[0][0]
    outputs = {name: entry["produces"] for name, entry in opening["tools"].items() if "produces" in entry}
    samples = [{"initial": order, "steps": [{"action": act, "observation": obs} for act, obs in turns]}
               for order, turns in histories]
    learner = PublicLedger(samples, outputs)
    states = learner.reachable()
    return lambda order: min(learner.shortest_plans(order, states))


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
