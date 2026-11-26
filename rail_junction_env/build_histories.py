"""Build English training histories from the approved Rail Junction rule table."""
import json
import random
import re
from collections import Counter, defaultdict, deque
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RULEBOOK = ROOT.parent / "Rail_Junction_12_Instance_Rules.md"
TRACKS = tuple("".join(pair) for pair in combinations("ABCDE", 2))
BITS = {track: 1 << index for index, track in enumerate(TRACKS)}
MAPS = range(1 << len(TRACKS))
LENGTHS = range(4, 9)
KEYS = ("K1", "K2", "K3")


def read_rules():
    rules = {}
    for line in RULEBOOK.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| R\d{2} \|", line):
            instance = line.split("|")[1].strip()
            fields = re.findall(r"`([+-]?[A-E]{2})`", line)
            if len(fields) != 12:
                raise ValueError(f"Malformed rule row for {instance}")
            rules[instance] = [fields[i:i + 4] for i in (0, 4, 8)]
    if list(rules) != [f"R{i:02}" for i in range(1, 13)]:
        raise ValueError("Expected R01 through R12 in the rule table")
    return rules


def branch(state, pair):
    if state & BITS[pair]:
        return 0
    component = {pair[0]}
    while True:
        previous_size = len(component)
        for track, bit in BITS.items():
            if state & bit and component.intersection(track):
                component.update(track)
        if len(component) == previous_size:
            return 1 if pair[1] in component else 2


def transitions(rules):
    graph, branches = [], []
    for state in MAPS:
        successors, evidence = [], []
        for key, (pair, *edits) in enumerate(rules):
            case = branch(state, pair)
            edit = edits[case]
            bit = BITS[edit[1:]]
            successors.append(state | bit if edit[0] == "+" else state & ~bit)
            evidence.append((key, case))
        graph.append(successors)
        branches.append(evidence)
    return graph, branches


def shortest_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        for following in graph[state]:
            if following not in distances:
                distances[following] = distances[state] + 1
                queue.append(following)
    return distances


def simple_walks(graph, states, keys):
    if len(keys) in LENGTHS:
        yield states, keys
    if len(keys) < max(LENGTHS):
        for key, following in enumerate(graph[states[-1]]):
            if following not in states:
                yield from simple_walks(graph, states + (following,), keys + (key,))


def candidates(graph, branches):
    pools = defaultdict(list)
    for start in MAPS:
        distances = shortest_distances(graph, start)
        if max(distances.values()) < min(LENGTHS):
            continue
        for states, keys in simple_walks(graph, (start,), ()):
            length = len(keys)
            evidence = frozenset(branches[s][k] for s, k in zip(states, keys))
            if distances[states[-1]] >= min(LENGTHS):
                pools[1, length].append((states, keys, states[-1], evidence))
            # A different press on this prefix could have reached the goal in budget.
            # Prefer late divergences, and exclude every map on the failed walk.
            for state in reversed(states[:-1]):
                goals = [s for s in graph[state] if s not in states and distances[s] >= min(LENGTHS)]
                if goals:
                    pools[0, length].append((states, keys, goals[0], evidence))
                    break
    return pools


def track_list(state):
    return [track for track, bit in BITS.items() if state & bit]


def select_histories(instance, pools, rng):
    selected, used_starts = [], set()
    exposure = {0: Counter(), 1: Counter()}
    # Pick long walks first because fewer maps admit a long sequence of distinct states.
    for requested_length in reversed(LENGTHS):
        for reward in (0, 1, 0, 1):
            for length in range(requested_length, min(LENGTHS) - 1, -1):
                available = [row for row in pools[reward, length] if row[0][0] not in used_starts]
                if available:
                    break
            else:
                raise ValueError(f"No unused starting map for {instance} reward {reward}")
            rng.shuffle(available)
            counts = exposure[reward]
            def score(row):
                return sum(1 / (1 + counts[b]) for b in sorted(row[3]))
            states, keys, goal, evidence = max(available, key=score)
            counts.update(evidence)
            used_starts.add(states[0])
            steps = [{"before": track_list(s), "key": KEYS[k], "after": track_list(t)}
                     for s, k, t in zip(states, keys, states[1:])]
            budget = rng.randint(length, min(8, length + 2)) if reward else length
            selected.append({"instance_id": instance, "initial": track_list(states[0]),
                             "goal": track_list(goal), "budget": budget, "steps": steps,
                             "reward": reward})
    if any(len(counts) != 9 for counts in exposure.values()):
        raise ValueError(f"Incomplete branch coverage for {instance}")
    rng.shuffle(selected)
    return [{"id": f"H{i:02}", **row} for i, row in enumerate(selected, 1)]


# Three five-press replacements make every question branch available on unseen endpoints.
# Keep the IDs, budgets and terminal rewards from the original seeded design.
REPLACEMENTS = {
    "R04": ("H08", "AE BC BE CD DE", "AB BC BD BE CD DE", "K3 K3 K2 K2 K2"),
    "R05": ("H17", "AC BC BE CD DE", "AB AD BE CD DE", "K2 K2 K3 K1 K3"),
    "R06": ("H02", "AB BC CD", "AC BC BE CE", "K3 K1 K3 K2 K1"),
}


def original_histories(instance, graph, branches):
    seed = 7420 + int(instance[1:])
    return select_histories(instance, candidates(graph, branches), random.Random(seed))


def build():
    packs = {}
    for instance, rules in read_rules().items():
        graph, branches = transitions(rules)
        histories = original_histories(instance, graph, branches)
        if instance in REPLACEMENTS:
            identifier, initial, goal, keys = REPLACEMENTS[instance]
            row = next(h for h in histories if h["id"] == identifier)
            state = sum(BITS[track] for track in initial.split())
            steps = []
            for key in keys.split():
                following = graph[state][KEYS.index(key)]
                steps.append({"before": track_list(state), "key": key, "after": track_list(following)})
                state = following
            row.update(initial=initial.split(), goal=goal.split(), steps=steps)
        packs[instance] = {"histories.json": histories,
                           "inspection_pairs.json": dict(zip(KEYS, (rule[0] for rule in rules)))}
    for instance, files in packs.items():
        directory = ROOT / "data" / instance / "public"
        directory.mkdir(parents=True, exist_ok=True)
        for filename, data in files.items():
            (directory / filename).write_bytes((json.dumps(data, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    build()
