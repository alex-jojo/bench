"""Build the held-out one-press prediction questions for all twelve instances."""
import json
import random
from itertools import permutations

from .build_histories import (
    BITS, KEYS, MAPS, REPLACEMENTS, ROOT, original_histories, read_rules, track_list, transitions,
)
from .counterfactual import native_test_maps


def training_maps(instances, *, original=False):
    seen = set()
    for instance in instances:
        file = ROOT / "data" / instance / "public" / "histories.json"
        if original and instance in REPLACEMENTS:
            graph, branches = transitions(instances[instance])
            histories = original_histories(instance, graph, branches)
        else:
            histories = json.loads(file.read_bytes())
        for history in histories:
            maps = [history["initial"], history["goal"]]
            for step in history["steps"]:
                maps.extend((step["before"], step["after"]))
            for tracks in maps:
                canonical = {"".join(sorted(track)) for track in tracks}
                seen.add(sum(BITS[track] for track in canonical))
    return seen


def question_slots(instance, graph, branches, fresh, index, rng):
    # Give each key one observable change for each of its three branches.
    pools = {}
    for state in sorted(fresh):
        for key, case in branches[state]:
            changed = graph[state][key] != state
            pools.setdefault((key, case, changed), []).append(state)
    slots = [(key, case, True) for key in range(3) for case in range(3)]

    # The fourth question for each key includes two redundant edits per instance.
    # Rotate which keys receive them, using only edits possible under the rules.
    orders = list(permutations(range(3)))
    rng.shuffle(orders)
    for direct, indirect, extra in orders:
        extras = [(direct, 0, False), (indirect, 1, False), (extra, index % 2, True)]
        if all(pools.get(slot) for slot in extras):
            slots.extend(extras)
            break
    else:
        raise ValueError(f"Cannot cover the extra cases for {instance}")

    options = {}
    for i, condition in enumerate(slots):
        candidates = pools[condition].copy()
        rng.shuffle(candidates)
        options[instance, i, condition[0]] = candidates
    return options


def assign_distinct_maps(options):
    # Reassign a previous slot when necessary so scarce disconnected maps can
    # satisfy all instances without any two questions sharing a starting map.
    owner = {}

    def place(slot, visited):
        for state in options[slot]:
            if state in visited:
                continue
            visited.add(state)
            if state not in owner or place(owner[state], visited):
                owner[state] = slot
                return True
        return False

    for slot in sorted(options, key=lambda s: len(options[s])):
        if not place(slot, set()):
            raise ValueError(f"No distinct held-out map for {slot}")
    return {slot: state for state, slot in owner.items()}


def original_questions(rules, graphs, fresh):
    """Reproduce the published IDs, actions and starting maps before endpoint isolation."""
    rng = random.Random(30197)
    options = {}
    for index, instance in enumerate(rules):
        graph, branches = graphs[instance]
        options.update(question_slots(instance, graph, branches, fresh, index, rng))
    assigned = assign_distinct_maps(options)

    questions = {}
    for instance in rules:
        cases = [(key, state) for (name, _, key), state in assigned.items() if name == instance]
        rng.shuffle(cases)
        for number, (key, state) in enumerate(cases, 1):
            questions[instance, f"T{number:02}", key] = state
    return questions


def build():
    rules = read_rules()
    graphs = {instance: transitions(table) for instance, table in rules.items()}
    original_seen = training_maps(rules, original=True)
    questions = original_questions(rules, graphs, set(MAPS) - original_seen)
    fresh = set(MAPS) - training_maps(rules)
    diagnostic = native_test_maps()

    # Lock the 83 clean questions before matching the remaining 61 distinct starts.
    retained = set()
    replace = []
    for slot, state in questions.items():
        instance, _, key = slot
        after = graphs[instance][0][state][key]
        if after in original_seen:
            replace.append(slot)
        elif state in fresh and after in fresh:
            retained.add(state)
        else:
            raise ValueError(f"Training overlaps a previously clean question: {slot}")

    options = {}
    for slot in replace:
        instance, _, key = slot
        graph, branches = graphs[instance]
        old = questions[slot]
        eligible = fresh - retained - diagnostic[instance]
        options[slot] = [
            state for state in sorted(eligible)
            if state != old and branches[state][key] == branches[old][key]
            and graph[state][key] in fresh and graph[state][key] != state
        ]
    questions.update(assign_distinct_maps(options))

    for instance in rules:
        graph, _ = graphs[instance]
        cases, answers = [], {}
        for (name, identifier, key), state in questions.items():
            if name == instance:
                cases.append({"id": identifier, "instance_id": instance,
                              "before": track_list(state), "action": KEYS[key]})
                answers[identifier] = track_list(graph[state][key])
        directory = ROOT / "data" / instance
        for path, content in (("public/questions.json", cases), ("private/answers.json", answers)):
            target = directory / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((json.dumps(content, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    build()
