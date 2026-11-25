"""Author-side transition rules and interactive goal episodes."""
import json

from itertools import combinations

from .public import KEYS, branch, inspection_colors, instance_path, valid_queue


EFFECTS = ("swap", "left_to_front", "left_to_back", "right_to_front", "right_to_back")

def slot_permutations():
    original = tuple(range(6))
    permutations = {}
    for i, j in combinations(original, 2):
        order = list(original)
        order[i], order[j] = order[j], order[i]
        permutations[f"swap_{i+1}_{j+1}"] = tuple(order)
    for i in original:
        rest = original[:i] + original[i+1:]
        if i != 0:
            permutations[f"slot_{i+1}_to_front"] = (i,) + rest
        if i != 5:
            permutations[f"slot_{i+1}_to_back"] = rest + (i,)
    return permutations


SLOT_ORDERS = slot_permutations()


class RuleTable(dict):
    """Keep the inspection mapping attached when passing a rule table to a simulator."""

    def __init__(self, instance, effects):
        super().__init__(effects)
        self.instance = instance


def load_rules(instance):
    effects = json.loads((instance_path(instance) / "private/rules.json").read_text(encoding="utf-8"))
    return RuleTable(instance, effects)


def given_rules_context(instance):
    if instance == "Q01":
        entries = {"swap": {"operation": "swap", "cards": ["leftmost_match", "rightmost_match"]}}
        for side, card in (("left", "leftmost_match"), ("right", "rightmost_match")):
            for end in ("front", "back"):
                entries[f"{side}_to_{end}"] = {"operation": "move", "card": card, "to": end}
        guide = (
            "Read the operation in rules[action][branch]. Match only the inspected color in before. "
            "For swap, exchange the two listed cards "
            "in place. For move, remove the specified card and insert it at the specified end, "
            "keeping the other five cards in order."
        )
    else:
        entries = {name: [i + 1 for i in order] for name, order in SLOT_ORDERS.items()}
        guide = (
            "Read one order = rules[action][branch]. Its six numbers are source positions in before, "
            "numbered 1 through 6 from front to back. To form next_state, copy the cards "
            "from before in exactly that order: [before[p - 1] for p in order] in Python."
        )
    return {
        "inspection_colors": dict(inspection_colors(instance)),
        "branch_guide": (
            "Find the two cards of inspection_colors[action] in before. Choose the branch once: "
            "BOTH_LEFT if both are in positions 1 through 3, BOTH_RIGHT if both are in "
            "positions 4 through 6, or SPLIT if one is in each half."
        ),
        "rules": {key: {case: entries[name] for case, name in row.items()}
                  for key, row in load_rules(instance).items()},
        "effect_guide": guide,
    }


def apply_effect(queue, key, effect, instance="Q01"):
    """Return a new tuple. Both positions are selected on the original queue."""
    if effect in SLOT_ORDERS:
        return tuple(queue[i] for i in SLOT_ORDERS[effect])
    color = inspection_colors(instance)[key]
    left, right = (i for i, card in enumerate(queue) if card[0] == color)
    cards = list(queue)
    if effect == "swap":
        cards[left], cards[right] = cards[right], cards[left]
    elif effect in EFFECTS:
        source, destination = effect.split("_to_")
        card = cards.pop(left if source == "left" else right)
        cards.insert(0 if destination == "front" else len(cards), card)
    else:
        raise ValueError(f"Unknown effect: {effect}")
    return tuple(cards)


def advance(rules, queue, key):
    instance = getattr(rules, "instance", "Q01")
    case = branch(queue, key, instance)
    return apply_effect(queue, key, rules[key][case], instance)


class GoalEpisode:
    def __init__(self, rules, initial, goal, budget):
        if not valid_queue(initial) or not valid_queue(goal) or set(initial) != set(goal):
            raise ValueError("Expected an initial queue and goal with the same six cards")
        if type(budget) is not int or budget < 1:
            raise ValueError("Expected a positive action budget")
        self.rules = rules
        self.queue = tuple(initial)
        self.goal = tuple(goal)
        self.remaining = budget

    def observation(self):
        reached = self.queue == self.goal
        terminal = reached or self.remaining == 0
        return {"queue": list(self.queue), "goal": list(self.goal), "remaining": self.remaining,
                "terminal": terminal, "reward": int(reached) if terminal else None}

    def press(self, key):
        if self.observation()["terminal"]:
            raise ValueError("Goal episode has ended")
        if not isinstance(key, str) or key not in KEYS:
            raise ValueError("Expected K1, K2 or K3")
        self.queue = advance(self.rules, self.queue, key)
        self.remaining -= 1
        return self.observation()
