"""Infer all reachable tool transitions from public historical receipts alone."""

from collections import defaultdict
from itertools import combinations
from .grouped import inventory_order


def inventory(initial):
    return frozenset(inventory_order(initial)["starting_stock"])


def subsets(items):
    ordered = sorted(items)
    return (frozenset(part) for size in range(len(ordered) + 1) for part in combinations(ordered, size))


class PublicLedger:
    """Single-use operations with fixed AND prerequisites and per-output keep/add/remove effects.

    No rulebook, graph catalog, world IDs, work-order goals, scores, rewards or optimal trajectories
    are needed to infer the graph. A repeated operation is ineligible under the public contract.
    """

    def __init__(self, records, advertised):
        self.tools = sorted(advertised)
        positive = defaultdict(list)
        negative = defaultdict(list)
        vocabulary = {"base_worksheet", *advertised.values()}
        for history in records:
            before = inventory(history["initial"])
            done = {tool for tool, output in advertised.items() if output in before}
            work = history["initial"]["resources"]["work_units"]
            for step in history["steps"]:
                name = step["action"]["name"]
                observation = step["observation"]
                status = observation["operation"]["status"]
                receipt = observation["observation"]
                if status == "processing_completed":
                    after = frozenset(receipt["available_outputs"])
                    positive[name].append((before, after))
                    vocabulary.update(before | after)
                    done.add(name)
                    before = after
                elif status == "candidate_void" and name not in done and work > 0:
                    # A failed repeat has a different explanation and supplies no prerequisite evidence.
                    negative[name].append(before)
                work = receipt["work_units"]

        self.tokens = sorted(vocabulary)
        self.masks = {}
        self.effects = {}
        for name in self.tools:
            transitions = positive[name]
            if not transitions:
                raise ValueError(f"No successful public observation of {name}")
            # The base exists unconditionally; adding it as an explicit requirement has no effect.
            common = set.intersection(*(set(before) for before, _ in transitions)) - {"base_worksheet"}
            masks = [mask for mask in subsets(common) if all(not mask <= stock for stock in negative[name])]
            if not masks:
                raise ValueError(f"Contradictory public prerequisites for {name}")
            self.masks[name] = masks
            for token in self.tokens:
                effects = [effect for effect in ("keep", "add", "remove") if all(
                    self.apply_effect(effect, token in before) == (token in after)
                    for before, after in transitions)]
                if not effects:
                    raise ValueError(f"Contradictory public effect of {name} on {token}")
                self.effects[name, token] = effects

    @staticmethod
    def apply_effect(effect, present):
        return present if effect == "keep" else effect == "add"

    def masks_by_tool(self):
        return {name: [sorted(mask) for mask in masks] for name, masks in self.masks.items()}

    def reachable(self):
        """Reject if any two evidence-consistent graphs can diverge, even off an optimal path."""
        start = (frozenset(), frozenset({"base_worksheet"}))
        pending = [start]
        edges = {}
        while pending:
            state = pending.pop()
            if state in edges:
                continue
            done, stock = state
            onward = {}
            for name in self.tools:
                if name in done:
                    continue
                legal = {mask <= stock for mask in self.masks[name]}
                if len(legal) != 1:
                    raise ValueError(f"Public histories leave {name} legality ambiguous from {sorted(stock)}")
                if True not in legal:
                    continue
                after = set()
                for token in self.tokens:
                    outcomes = {self.apply_effect(e, token in stock) for e in self.effects[name, token]}
                    if len(outcomes) != 1:
                        raise ValueError(f"Ambiguous effect of {name} on {token} from {sorted(stock)}")
                    if True in outcomes:
                        after.add(token)
                onward[name] = (done | {name}, frozenset(after))
            edges[state] = onward
            pending.extend(onward.values())
        return edges

    @staticmethod
    def shortest_plans(initial, edges):
        stock = inventory(initial)
        starts = [state for state in edges if state[1] == stock]
        if not starts:
            raise ValueError(f"Cannot reconstruct starting inventory {sorted(stock)}")
        budget = min(initial["remaining_calls"] - 1, initial["resources"]["work_units"])
        answer = None
        for start in starts:
            layer = [(start, ())]
            for depth in range(budget + 1):
                winners = {plan + (initial["submission_tool"],) for state, plan in layer
                           if initial["required_output"] in state[1]}
                if winners:
                    break
                layer = [(after, plan + (tool,)) for state, plan in layer for tool, after in edges[state].items()]
            else:
                raise ValueError(f"Cannot deliver {initial['required_output']} within budget")
            if answer is not None and answer != winners:
                raise ValueError("Indistinguishable starting states disagree on shortest plans")
            answer = winners
        return answer
