"""Deterministically build the twelve English instance packs."""
import argparse
import itertools
import json
import random
from collections import Counter
from pathlib import Path

from .engine import EFFECTS, SLOT_ORDERS, advance, apply_effect, load_rules
from .public import BRANCHES, DATA, INSTANCES, KEYS, branch, inspection_colors, load_public


CARDS = ("R4", "R8", "B7", "B2", "G3", "G6")
STATES = tuple(itertools.permutations(CARDS))
BRANCH_KEYS = tuple(itertools.product(KEYS, BRANCHES))
MIN_PRESSES = 4


def color_order(state):
    return "".join(card[0] for card in state)


def question_key(initial, goal):
    """Card numbers are arbitrary. Identify the target by its starting positions."""
    return color_order(initial), tuple(initial.index(card) for card in goal)


def walk_record(states, keys, goal, budget):
    steps = [{"before": before, "key": key, "after": after}
             for before, key, after in zip(states, keys, states[1:])]
    return {"initial": states[0], "goal": goal, "budget": budget, "steps": steps,
            "reward": int(states[-1] == goal)}


def example_history(rules):
    states = [("R4", "G3", "B7", "R8", "G6", "B2")]
    keys = ("K2", "K1", "K2", "K3")
    for key in keys:
        states.append(advance(rules, states[-1], key))
    return walk_record(states, keys, states[-1], 6)


def build_graph(rules):
    graph, witnesses = {}, {}
    effects = EFFECTS if rules.instance == "Q01" else SLOT_ORDERS
    for state in STATES:
        graph[state] = {}
        for key in KEYS:
            case = branch(state, key, rules.instance)
            options = [apply_effect(state, key, effect, rules.instance) for effect in effects]
            after = advance(rules, state, key)
            graph[state][key] = after
            if options.count(after) == 1 and after != state:
                witnesses[state, key] = (key, case)
    return graph, witnesses


def short_goals(graph, initial):
    """All goals reachable in fewer than MIN_PRESSES, including unrecorded paths."""
    visited = {initial}
    frontier = {initial}
    for _ in range(MIN_PRESSES - 1):
        frontier = {s for state in frontier for s in graph[state].values()} - visited
        visited.update(frontier)
    return visited


def candidate_history(graph, allowed, anchor, length, success, rng, instance, first=None, prefix=None):
    states, keys = prefix if prefix is not None else ([anchor], [])
    offset = len(keys)
    focal_case = branch(anchor, first, instance) if first else None
    for i in range(offset, length):
        choices = [(key, s) for key, s in graph[states[-1]].items() if s in allowed and s not in states]
        if i == offset and first:
            choices = [(key, s) for key, s in choices if key == first]
        elif first and branch(states[-1], first, instance) != focal_case:
            # Each entire member of a contrast supports one unconditional explanation for its focal key.
            choices = [(key, s) for key, s in choices if key != first]
        if not choices:
            return None
        key, state = rng.choice(choices)
        keys.append(key)
        states.append(state)
    too_close = short_goals(graph, states[0])
    if success:
        if states[-1] in too_close:
            return None
        return walk_record(states, keys, states[-1], rng.randint(length, min(8, length + 3)))
    # A different press on a visited prefix gives a reachable goal within the same budget.
    goals = [s for state in states[:-1] for s in graph[state].values()
             if s in allowed and s not in states and s not in too_close]
    if goals:
        return walk_record(states, keys, rng.choice(goals), length)
    return None


def distinct_failure_goal(graph, allowed, history, used):
    initial = history["initial"]
    excluded = short_goals(graph, initial) | {s["after"] for s in history["steps"]}
    reached = frontier = {initial}
    for _ in range(history["budget"]):
        frontier = {s for state in frontier for s in graph[state].values() if s in allowed} - reached
        reached = reached | frontier
        for goal in sorted(frontier - excluded):
            if question_key(initial, goal) not in used:
                return goal
    raise ValueError("No distinct reachable goal for a failed training question")


def history_witnesses(history, witnesses):
    return {witnesses[s["before"], s["key"]] for s in history["steps"]
            if (s["before"], s["key"]) in witnesses}


def prefix_to_anchor(anchor, depth, incoming, allowed, focal_key, rng):
    states, keys = [anchor], []
    for _ in range(depth):
        choices = [(k, before) for k, before in incoming[states[-1]]
                   if k != focal_key and before in allowed and before not in states]
        if not choices:
            return None
        key, before = rng.choice(choices)
        keys.append(key)
        states.append(before)
    return states[::-1], keys[::-1]


def contrast_pair(graph, incoming, witnesses, allowed, key, first_case, next_case, success_side, rng, instance):
    candidates = []
    for state in STATES:
        other = state[:2] + (state[3], state[2]) + state[4:]
        if (state in allowed and other in allowed and witnesses.get((state, key)) == (key, first_case)
                and witnesses.get((other, key)) == (key, next_case)):
            candidates.append((state, other))
    rng.shuffle(candidates)
    # Some diagnostic states have only short outgoing paths. A genuine prefix
    # allows the same controlled comparison later in a longer episode.
    for depth in range(MIN_PRESSES):
        for states in candidates:
            pair = []
            for side, state in enumerate(states):
                success = side == success_side
                for _ in range(20):
                    prefix = prefix_to_anchor(state, depth, incoming, allowed, key, rng)
                    if prefix is None:
                        continue
                    length = rng.randint(MIN_PRESSES, 7)
                    h = candidate_history(graph, allowed, state, length, success, rng, instance, key, prefix)
                    if h:
                        pair.append(h)
                        break
                else:
                    break
            if len(pair) == 2:
                return pair, depth + 1
    raise ValueError(f"No usable matched histories for {key} {first_case}/{next_case}")


def make_histories(graph, witnesses, reserved, example, rng, instance):
    starts = [s for s in STATES if color_order(s) not in reserved]
    allowed = set(starts)
    incoming = {s: [] for s in starts}
    for state in starts:
        for key, after in graph[state].items():
            if after in allowed:
                incoming[after].append((key, state))
    histories = [example] if example else []
    pairs = []
    for key in KEYS:
        for a, b in zip(BRANCHES, BRANCHES[1:]):
            pair, step = contrast_pair(graph, incoming, witnesses, allowed, key, a, b, rng.randrange(2), rng, instance)
            histories.extend(pair)
            pairs.append((pair, step))
    schedules = {1: (4, 6, 7, 5), 0: (4, 8, 5, 6)}
    for reward, lengths in schedules.items():
        coverage = Counter()
        for h in histories:
            if h["reward"] == reward:
                coverage.update(history_witnesses(h, witnesses))
        needed = 10 - sum(h["reward"] == reward for h in histories)
        for length in lengths[:needed]:
            best_score, chosen = -1, None
            for _ in range(220):
                h = candidate_history(graph, allowed, rng.choice(starts), length, reward, rng, instance)
                if h is None:
                    continue
                evidence = history_witnesses(h, witnesses)
                score = sum(10 if not coverage[b] else 1 / (1 + coverage[b]) for b in sorted(evidence))
                if score > best_score:
                    best_score, chosen = score, h
            if chosen is None:
                raise ValueError(f"No history of length {length} with reward {reward}")
            coverage.update(history_witnesses(chosen, witnesses))
            histories.append(chosen)
        if set(coverage) != set(BRANCH_KEYS):
            raise ValueError("Incomplete training evidence for one outcome group")
    if example:
        rest = histories[1:]
        rng.shuffle(rest)
        histories = [example, *rest]
    else:
        rng.shuffle(histories)
    # Preserve matched presses and their evidence when a failed question only renames cards.
    used = set()
    for h in sorted(histories, key=lambda row: -row["reward"]):
        initial = h["initial"]
        key = question_key(initial, h["goal"])
        if key in used:
            if h["reward"]:
                raise ValueError("Repeated successful training question")
            h["goal"] = distinct_failure_goal(graph, allowed, h, used)
            key = question_key(initial, h["goal"])
        used.add(key)
    return histories, pairs


def card_names(rng, test_cards):
    pools = {}
    for color in ("R", "B", "G"):
        pool = [f"{color}{i}" for i in range(1, 100)
                if f"{color}{i}" not in CARDS and f"{color}{i}" not in test_cards]
        rng.shuffle(pool)
        pools[color] = pool
    while all(len(cards) >= 2 for cards in pools.values()):
        yield {card: pools[card[0]].pop() for card in CARDS}


def renamed(state, names):
    return [names[card] for card in state]


def build_instance(instance, rules, rng, questions=None):
    example = example_history(rules) if instance == "Q01" else None
    if questions is None:
        questions = load_public(instance, "questions.json")
    reserved = {color_order(q["before"]) for q in questions}
    test_cards = {card for q in questions for card in q["before"]}
    graph, witnesses = build_graph(rules)
    for _ in range(100):
        try:
            raw, pairs = make_histories(graph, witnesses, reserved, example, rng, instance)
            break
        except ValueError as error:
            last_error = error
    else:
        raise RuntimeError(f"Could not fill {instance}: {last_error}")
    cards = card_names(rng, test_cards)
    histories = []
    shared_names = {}
    contrasts = []
    for pair, step in pairs:
        names = next(cards)
        indices = [next(i for i, h in enumerate(raw, 1) if h is member) for member in pair]
        shared_names.update(dict.fromkeys(indices, names))
        contrasts.append({"key": pair[0]["steps"][step-1]["key"], "step": step,
                          "histories": [f"H{i:02}" for i in indices]})
    for i, h in enumerate(raw, 1):
        names = shared_names.get(i)
        if names is None:
            names = {c: c for c in CARDS} if h is example else next(cards)
        steps = [{"before": renamed(s["before"], names), "key": s["key"], "after": renamed(s["after"], names)}
                 for s in h["steps"]]
        histories.append({"id": f"H{i:02}", "instance_id": instance, "initial": renamed(h["initial"], names),
                          "goal": renamed(h["goal"], names), "budget": h["budget"], "steps": steps,
                          "reward": h["reward"]})
    return {"public/histories.json": histories, "private/contrasts.json": contrasts}


def check_history_split(histories_by_instance, questions_by_instance):
    """Reject exact test queues everywhere and renamed test layouts within their instance."""
    exact = {}
    layouts = {}
    for instance, questions in questions_by_instance.items():
        layouts[instance] = {}
        for q in questions:
            reference = f"{instance}/{q['id']}"
            exact[tuple(q["before"])] = reference
            layouts[instance][color_order(q["before"])] = reference

    for instance, histories in histories_by_instance.items():
        for h in histories:
            states = [("initial", h["initial"]), ("goal", h["goal"])]
            for index, step in enumerate(h["steps"], 1):
                states.extend((f"step {index} {field}", step[field]) for field in ("before", "after"))
            for location, state in states:
                test = exact.get(tuple(state)) or layouts[instance].get(color_order(state))
                if test is not None:
                    raise ValueError(f"Test queue {test} overlaps training history {instance}/{h['id']} at {location}")


def build(out):
    questions = {instance: load_public(instance, "questions.json") for instance in INSTANCES}
    packs = {}
    for i, instance in enumerate(INSTANCES):
        rng = random.Random(810472 + i)
        rules = load_rules(instance)
        files = build_instance(instance, rules, rng, questions[instance])
        if out.resolve() != DATA.resolve():
            files["private/rules.json"] = rules
            files["public/inspection_colors.json"] = dict(inspection_colors(instance))
            files["public/questions.json"] = questions[instance]
            files["private/answers.json"] = {q["id"]: advance(rules, q["before"], q["action"])
                                             for q in questions[instance]}
        packs[instance] = files

    check_history_split({inst: files["public/histories.json"] for inst, files in packs.items()}, questions)
    for instance, files in packs.items():
        for filename, data in files.items():
            path = out / instance / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((json.dumps(data, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DATA)
    build(parser.parse_args().out)
