"""Build the 4–8 click Board suite while holding the v4 questions and keys fixed."""
import itertools
import json
import random
import shutil
from collections import defaultdict, deque
from pathlib import Path

from .core import BUTTONS, SCOPES, advance_integer, targets
from .dataset import CLICK_VALUE_GUIDE, PuzzleDataset
from .instances import PuzzleInstance
from .puzzle_prompts import TEST_INSTRUCTION

DATA = Path(__file__).resolve().parents[4] / "storage/datasets"
SOURCE = DATA / "puzzle12_repaired_v4"
SUITE = DATA / "puzzle12_short_v5"
MODES = ("flip", "keep", "zero", "one")


def number(board):
    return int(board[::-1], 2)


def board(value):
    return format(value, "09b")[::-1]


def dump(path, obj):
    path.write_bytes((json.dumps(obj, indent=2) + "\n").encode())


def reserved_states(source=SOURCE):
    reserved = set()
    for folder in sorted(source.glob("P??")):
        data = PuzzleDataset(folder)
        reserved.update(number(q["before"]) for q in data.questions())
        reserved.update(number(a["next_state"]) for a in data.answers().values())
    return reserved


def behavior(rule, buttons):
    """Canonical behavior on this layout, including inert stencil/table aliases."""
    mode, scope, table, boundary = rule
    neighbors = tuple(tuple(sorted(targets(i, scope, boundary))) for i in buttons)
    if table == 10 or not any(neighbors):
        return (mode,)
    return mode, neighbors, table


def unique_rules(layout, rows):
    """Eliminate every engine rule inconsistent with public steps, independently per glyph."""
    observations = defaultdict(set)
    for row in rows:
        for step in row["steps"]:
            i = BUTTONS.index(step["action"]["button"])
            observations[layout[i]].add((number(step["before"]["colors"]), i, number(step["after"]["colors"])))
    result = {}
    for glyph in sorted(set(layout)):
        buttons = [i for i, g in enumerate(layout) if g == glyph]
        obs = sorted(observations[glyph])
        survivors = {}
        for rule in itertools.product(MODES, SCOPES, range(16), ("clip", "wrap")):
            signature = behavior(rule, buttons)
            if signature in survivors:
                continue
            if all(advance_integer(old, i, rule) == new for old, i, new in obs):
                survivors[signature] = rule
                if len(survivors) > 1:
                    return None
        if not survivors:
            return None
        result[glyph] = next(iter(survivors.values()))
    return result


def distances(start, edges):
    distance = {start: 0}
    pending = deque([start])
    while pending:
        old = pending.popleft()
        for new in edges[old]:
            if new not in distance:
                distance[new] = distance[old] + 1
                pending.append(new)
    return distance


def walk(rng, edges, remaining, start, goal, success, limit):
    state, visited, path = start, {start}, []
    for step in range(1, limit + 1):
        options = [(key, new) for key, new in edges[state] if new not in visited
                   and (new != goal or (success and step >= 4))
                   and (not success or remaining.get(new, 9) <= limit - step)]
        if not options:
            return None
        key, new = rng.choice(options)
        path.append((state, key, new))
        if new == goal:
            break
        visited.add(new)
        state = new
    return path


def record(index, path, goal, *, budget=None):
    end = path[-1][-1]
    reward = int(end == goal)
    if budget is None:
        budget = 8 if reward else len(path)
    steps = []
    for i, (old, key, new) in enumerate(path, 1):
        after = {"colors": board(new), "remaining_clicks": budget - i, "terminal": i == budget}
        if i == budget:
            after["terminal_reward"] = reward
        steps.append({"before": {"colors": board(old), "remaining_clicks": budget + 1 - i, "terminal": False},
                      "action": {"name": "click", "button": BUTTONS[key]}, "after": after})
    exhausted = len(path) == budget
    return {"id": f"H{index:02}", "initial_observation": dict(steps[0]["before"], goal_colors=board(goal)),
            "steps": steps, "end_action": {"name": "automatic_goal_check" if exhausted else "submit"},
            "end_reason": "click_budget_exhausted" if exhausted else "submitted_goal_match",
            "terminal_observation": dict(after, terminal=True, terminal_reward=reward),
            "terminal_reward": reward}


def generate(model, reserved, rng):
    edges, reverse, full = {}, defaultdict(list), {}
    for old in range(512):
        full[old] = [advance_integer(old, i, model.rules[g]) for i, g in enumerate(model.layout)]
        if old in reserved:
            continue
        edges[old] = [(i, new) for i, new in enumerate(full[old]) if new not in reserved]
        for _, new in edges[old]:
            reverse[new].append(old)
    for attempt in range(200):
        goal = number(model.config["learning_goal"]) if attempt == 0 else rng.choice(sorted(edges))
        remaining = distances(goal, reverse)
        starts = sorted(s for s, d in remaining.items() if d == 4)
        if not starts:
            continue
        start = 0 if 0 in starts and attempt == 0 else rng.choice(starts)
        paths, seen = [], set()
        for _ in range(1500):
            limit = 4 + len(paths) % 5
            path = walk(rng, edges, remaining, start, goal, len(paths) < 10, limit)
            if path and tuple(path) not in seen:
                paths.append(path)
                seen.add(tuple(path))
            if len(paths) == 20:
                break
        if len(paths) == 20:
            rows = [record(i, path, goal) for i, path in enumerate(paths, 1)]
            if unique_rules(model.layout, rows):
                return rows, board(start), board(goal), distances(start, full)[goal]
    raise ValueError(f"No identifiable pack for {model.config['id']}")


def markdown(pack):
    lines = [f"# {pack['instance_id']} training histories", "", pack["public_protocol"], ""]
    layout = " ".join(f"{t['button']}[{t['glyph']}]" for t in pack["tiles"])
    lines.extend([f"Layout in row order: {layout}", ""])
    for row in pack["trajectories"]:
        start = row["initial_observation"]
        lines.extend([f"## {row['id']}", "", f"Start {start['colors']}. Goal {start['goal_colors']}. Budget {start['remaining_clicks']}.", ""])
        for step in row["steps"]:
            lines.append(f"- {step['before']['colors']} click {step['action']['button']} gives {step['after']['colors']}.")
        lines.extend(["", f"Terminal reward {row['terminal_reward']}.", ""])
    return "\n".join(lines)


def main():
    reserved = reserved_states()
    for folder in sorted(SOURCE.glob("P??")):
        model = PuzzleInstance.from_data(folder)
        rows, start, goal, distance = generate(model, reserved, random.Random(730 + int(folder.name[1:])))
        out = SUITE / folder.name
        shutil.copytree(folder, out, dirs_exist_ok=True)
        config = dict(model.config, initial_board=start, learning_goal=goal, click_budget=8, shortest_goal_distance=distance)
        dump(out / "private/author_config.json", config)
        pack = PuzzleDataset(folder).training()
        pack.update(learning_task={"initial_colors": start, "goal_colors": goal, "click_budget": 8},
                    trajectories=rows, public_protocol=CLICK_VALUE_GUIDE + " Observe the full board after each click. "
                    "Submit at the goal or exhaust the recorded budget for an automatic goal check.")
        dump(out / "public/training/learner_pack.json", pack)
        (out / "public/training/TRAJECTORIES_20.md").write_bytes(markdown(pack).encode())
        (out / "public/test/instruction.md").write_bytes((TEST_INSTRUCTION + "\n").encode())
        questions = out / "public/test/QUESTIONS_12.md"
        questions.write_bytes(questions.read_bytes().replace(
            b"The same action can have different effects in different states.", CLICK_VALUE_GUIDE.encode()))


if __name__ == "__main__":
    main()
