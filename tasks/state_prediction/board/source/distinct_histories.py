"""Build twenty different goal-directed training questions for each Board rule world."""
import random

from .core import advance_integer
from .dataset import PuzzleDataset
from .instances import PuzzleInstance
from . import short_histories as previous


SUITE = previous.SUITE


def sample_path(edges, rng, start, length, avoid=None):
    visited = {start, avoid}
    state = start
    path = []
    for _ in range(length):
        choices = [(key, after) for key, after in edges[state] if after not in visited]
        if not choices:
            return None
        key, after = rng.choice(choices)
        path.append((state, key, after))
        visited.add(after)
        state = after
    return path


def generate(model, reserved, rng):
    graph = [[advance_integer(state, key, model.rules[glyph]) for key, glyph in enumerate(model.layout)]
             for state in range(512)]
    edges = {state: [(key, after) for key, after in enumerate(following) if after not in reserved]
             for state, following in enumerate(graph) if state not in reserved}
    starts = sorted(edges)
    distances = {}
    schedule = [(reward, length) for reward in (0, 1) for length in range(4, 9) for _ in range(2)]
    rng.shuffle(schedule)
    for _ in range(100):
        rows, used_starts, used_goals = [], set(), set()
        for reward, length in schedule:
            for _ in range(1000):
                start = rng.choice(starts)
                if start in used_starts:
                    continue
                # A legal solution supplies a reachable target even for the ten failed attempts.
                solution = sample_path(edges, rng, start, length)
                if solution is None:
                    continue
                goal = solution[-1][2]
                if start not in distances:
                    distances[start] = previous.distances(start, graph)
                if goal in used_goals or distances[start][goal] < 4:
                    continue
                path = solution if reward else sample_path(edges, rng, start, length, avoid=goal)
                if path is not None:
                    rows.append(previous.record(len(rows) + 1, path, goal, budget=length))
                    used_starts.add(start)
                    used_goals.add(goal)
                    break
            else:
                raise ValueError(f"No distinct reachable question for {model.config['id']}")
        if all(previous.unique_rules(model.layout, [h for h in rows if h["terminal_reward"] == outcome])
               for outcome in (0, 1)):
            return rows
    raise ValueError(f"Ambiguous training evidence for {model.config['id']}")


def main():
    reserved = previous.reserved_states(SUITE)
    for index in range(1, 13):
        instance = f"P{index:02}"
        source = SUITE / instance
        model = PuzzleInstance.from_data(source)
        rows = generate(model, reserved, random.Random(1820 + index))
        pack = PuzzleDataset(source).training()
        pack.update(trajectories=rows, learning_task={"click_budget": 8})
        pack["public_protocol"] = (
            "Buttons with the same glyph share a transition rule. "
            "Check the clicked cell's pre-click value and observe the full board after each click. "
            "Read each question's starting board, target and click budget from its initial_observation. "
            "Submit at the goal or exhaust the recorded budget for an automatic goal check."
        )
        previous.dump(source / "public/training/learner_pack.json", pack)
        (source / "public/training/TRAJECTORIES_20.md").write_bytes(previous.markdown(pack).encode())


if __name__ == "__main__":
    main()
