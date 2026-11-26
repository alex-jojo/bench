"""Generate the TK01 observations and questions from its private rule table."""
import json
import random
from collections import Counter

from .engine import GoalEpisode, advance, load_rules
from .public import DATA, PAIRS, comparison


BRANCHES = [(valve, case) for valve in PAIRS for case in ("HIGH", "EQUAL", "LOW")]
EXAMPLE_ACTIONS = ["V1", "V2", "V3"] * 2
# Four questions per valve and per comparison, including the floor and levels above ten.
TEST_INPUTS = [
    ("V2", [7, 4, 4, 6]),
    ("V1", [3, 7, 6, 4]),
    ("V3", [5, 7, 6, 2]),
    ("V1", [10, 6, 4, 8]),
    ("V3", [6, 4, 3, 8]),
    ("V2", [4, 8, 3, 7]),
    ("V1", [6, 6, 4, 7]),
    ("V3", [5, 3, 7, 7]),
    ("V2", [9, 2, 5, 4]),
    ("V1", [0, 1, 5, 8]),
    ("V2", [2, 6, 5, 9]),
    ("V3", [3, 8, 2, 2]),
]


def record(rules, initial, goal, actions):
    episode = GoalEpisode(rules, initial, goal, len(actions))
    steps = []
    for valve in actions:
        if episode.observation()["terminal"]:
            return None
        before = episode.levels.copy()
        result = episode.open(valve)
        steps.append({"before": before, "valve": valve, "after": result["levels"]})
    return {"initial": initial, "goal": goal, "budget": len(actions),
            "steps": steps, "reward": result["reward"]}


def starting_state(rng, valve, case, gap):
    levels = [rng.randint(2, 10) for _ in range(4)]
    left, right = PAIRS[valve]
    base = rng.randint(2, 8)
    levels[left] = base + (gap if case == "HIGH" else 0)
    levels[right] = base + (gap if case == "LOW" else 0)
    return levels


def candidate(rules, rng, reward, length):
    valve, case = rng.choice(BRANCHES)
    initial = starting_state(rng, valve, case, rng.randint(1, 4))
    plan = [valve] + rng.choices(list(PAIRS), k=length - 1)
    goal = initial
    for action in plan:
        goal = advance(rules, goal, action)
    actions = plan.copy()
    if not reward:
        # Follow a feasible plan with one mistaken valve choice.
        index = rng.randrange(length)
        actions[index] = rng.choice([v for v in PAIRS if v != plan[index]])
    row = record(rules, initial, goal, actions)
    return row if row and row["reward"] == reward else None


def evidence(row):
    return Counter((s["valve"], comparison(s["before"], s["valve"])) for s in row["steps"])


def balanced_pair(rules, rng, reward, counts, used_starts):
    """Fill the last two slots with complementary branch counts."""
    needed = [4 - counts[b] for b in BRANCHES]
    candidates = {}
    for _ in range(12000):
        row = candidate(rules, rng, reward, 6)
        if not row or tuple(row["initial"]) in used_starts:
            continue
        observed = evidence(row)
        signature = tuple(observed[b] for b in BRANCHES)
        missing = tuple(n - k for n, k in zip(needed, signature))
        if min(missing) < 0:
            continue
        other = candidates.get(missing)
        if other and other["initial"] != row["initial"]:
            return other, row
        candidates[signature] = row
    raise ValueError("No complementary pair of histories found")


def histories(rules, rng):
    example = record(rules, [8, 4, 2, 3], [8, 6, 2, 7], EXAMPLE_ACTIONS)
    rows = [example]
    used_starts = {tuple(example["initial"])}
    for reward in (1, 0):
        counts = evidence(example) if reward else Counter()
        # H01 already occupies one of the six successful history slots.
        for _ in range(3 if reward else 4):
            best, best_cost = None, None
            for _ in range(400):
                row = candidate(rules, rng, reward, 6)
                if not row or tuple(row["initial"]) in used_starts:
                    continue
                totals = counts + evidence(row)
                cost = sum(totals[b] ** 2 for b in BRANCHES)
                if best_cost is None or cost < best_cost:
                    best, best_cost = row, cost
                    if max(totals[b] for b in BRANCHES) - min(totals[b] for b in BRANCHES) <= 1:
                        break
            if best is None:
                raise ValueError("No suitable training trajectory found")
            rows.append(best)
            counts.update(evidence(best))
            used_starts.add(tuple(best["initial"]))
        last_two = balanced_pair(rules, rng, reward, counts, used_starts)
        rows.extend(last_two)
        used_starts.update(tuple(row["initial"]) for row in last_two)
    rest = rows[1:]
    rng.shuffle(rest)
    return [dict(id=f"H{i:02}", **row) for i, row in enumerate([example, *rest], 1)]


def questions(rules, rows):
    seen = {tuple(row["goal"]) for row in rows}
    for row in rows:
        for step in row["steps"]:
            seen.update([tuple(step["before"]), tuple(step["after"])])
    cases, gold = [], {}
    for i, (valve, before) in enumerate(TEST_INPUTS, 1):
        case = f"T{i:02}"
        after = advance(rules, before, valve)
        if tuple(before) in seen or tuple(after) in seen:
            raise ValueError(f"{case} reuses a history state, target or earlier test state")
        seen.update((tuple(before), tuple(after)))
        cases.append({"id": case, "before": before.copy(), "action": valve})
        gold[case] = after
    return cases, gold


def build():
    rules, rng = load_rules(), random.Random(421)
    rows = histories(rules, rng)
    cases, gold = questions(rules, rows)
    from .short_histories import generate, held_out
    rows = generate("TK01", rows, held_out())
    return {"public/histories.json": rows, "public/questions.json": cases,
            "private/answers.json": gold}


def main():
    for name, content in build().items():
        path = DATA / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes((json.dumps(content, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
