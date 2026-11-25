"""Author-side simulator for goal-directed training episodes."""
import json

from .public import CASES, PAIRS, comparison, instance_dir, valid_levels


def load_rules(instance="TK01"):
    path = instance_dir(instance) / "private" / "rules.json"
    return json.loads(path.read_text(encoding="utf-8"))


def rule_reference(instance):
    rules = load_rules(instance)
    valves = []
    for valve in PAIRS:
        cases = [f'    "{case}": {json.dumps(rules[valve][case])}' for case in CASES]
        valves.append(f'  "{valve}": {{\n' + ",\n".join(cases) + "\n  }")
    mapping = "{\n" + ",\n".join(valves) + "\n}"
    return (f"For {instance}, use this JSON mapping named effects.\n\n{mapping}\n\n"
            "1. Identify the specified valve.\n"
            "2. Determine comparison_case from the original before state.\n"
            "3. Retrieve exactly one vector: delta = effects[action][comparison_case].\n"
            "4. Use that same vector for all four coordinates in [A, B, C, D] order.\n"
            "5. Apply all four updates simultaneously: next_state[i] = max(0, before[i] + delta[i]).")


def advance(rules, before, valve):
    if not valid_levels(before) or valve not in PAIRS:
        raise ValueError("Expected four nonnegative integer levels and V1, V2 or V3")
    changes = rules[valve][comparison(before, valve)]
    return [max(0, level + change) for level, change in zip(before, changes)]


class GoalEpisode:
    def __init__(self, rules, initial, goal, budget):
        if not valid_levels(initial) or not valid_levels(goal):
            raise ValueError("Invalid initial or goal levels")
        if type(budget) is not int or budget < 1:
            raise ValueError("The action budget must be a positive integer")
        self.rules = rules
        self.levels = initial.copy()
        self.goal = goal.copy()
        self.remaining = budget

    def observation(self):
        matched = self.levels == self.goal
        terminal = matched or self.remaining == 0
        return {"levels": self.levels.copy(), "goal": self.goal.copy(),
                "remaining": self.remaining, "terminal": terminal,
                "reward": int(matched) if terminal else None}

    def open(self, valve):
        if self.observation()["terminal"]:
            raise ValueError("Episode has ended")
        self.levels = advance(self.rules, self.levels, valve)
        self.remaining -= 1
        return self.observation()
