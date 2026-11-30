"""Build and render matched test questions using the original twelve rule tables."""
import argparse
import json
from collections import defaultdict
from itertools import combinations, permutations

from .build_histories import BITS, KEYS, MAPS, ROOT, branch, read_rules, track_list, transitions


OUT = ROOT / "counterfactual"
PAIRS = dict(zip(KEYS, ("AB", "CD", "BE")))
WORLD = tuple(f"R{i:02}" for i in range(1, 13))
# Index into the four public-layout-preserving renamings for each instance.
ALIGNMENTS = (0, 3, 1, 2, 1, 1, 0, 1, 1, 0, 0, 1)
BRANCHES = ("direct", "indirect", "disconnected")


def edge(name, aliases):
    return "".join(sorted(aliases[c] for c in name))


def encode(tracks):
    return sum(BITS[t] for t in tracks)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def alignment(instance, table):
    # Align the public layouts: two inspected tracks share an endpoint and
    # the third is disjoint. Preserve the original transitions under renaming.
    maps = []
    for labels in permutations("ABCDE"):
        aliases = dict(zip("ABCDE", labels))
        by_pair = {edge(row[0], aliases): row for row in table}
        if set(by_pair) == set(PAIRS.values()):
            maps.append((aliases, by_pair))
    return maps[ALIGNMENTS[int(instance[1:]) - 1]]


def native_test_maps():
    """Published diagnostic inputs expressed in each instance's original station names."""
    public = read(OUT / "public/questions.json")
    cases = read(OUT / "private/cases.json")
    reserved = {}
    for instance, table in read_rules().items():
        aliases, _ = alignment(instance, table)
        inverse = {v: k for k, v in aliases.items()}
        reserved[instance] = {
            encode(edge(t, inverse) for t in public[row["stimulus"]]["before"])
            for row in cases[instance]
        }
    return reserved


def aligned_rules(instance, table):
    aliases, by_pair = alignment(instance, table)
    rules = [[pair, *(edit[0] + edge(edit[1:], aliases) for edit in by_pair[pair][1:])]
             for pair in PAIRS.values()]
    return aliases, rules


def relabel_histories(instance, native_pairs, histories):
    """Map public training evidence using only the public button assignments."""
    layout = [[native_pairs[key]] for key in KEYS]
    aliases, _ = alignment(instance, layout)
    key_for_pair = {pair: key for key, pair in PAIRS.items()}
    keys = {key: key_for_pair[edge(pair, aliases)] for key, pair in native_pairs.items()}
    for h in histories:
        del h["instance_id"]
        for step in h["steps"]:
            step["key"] = keys[step["key"]]
        for item in [h, *h["steps"]]:
            for field in ("initial", "goal", "before", "after"):
                if field in item:
                    item[field] = sorted(edge(t, aliases) for t in item[field])
    return histories


def world_data(instance, table):
    aliases, rules = aligned_rules(instance, table)
    folder = ROOT / "data" / instance / "public"
    histories = relabel_histories(instance, read(folder / "inspection_pairs.json"), read(folder / "histories.json"))
    previous = {encode(q["before"]) for q in read(folder / "questions.json")}
    return aliases, rules, histories, previous


def build():
    from .build_questions import training_maps

    original = read_rules()
    worlds = {inst: world_data(inst, rules) for inst, rules in original.items()}
    native_seen = training_maps(original)
    display_seen = set(native_seen)
    for _, _, histories, _ in worlds.values():
        for h in histories:
            for item in [h, *h["steps"]]:
                display_seen.update(encode(item[k]) for k in ("initial", "goal", "before", "after") if k in item)

    # Collect groups with identical public input and different correct maps.
    stimuli = defaultdict(dict)
    for inst, (aliases, rules, _, previous) in worlds.items():
        inverse = {v: k for k, v in aliases.items()}
        graph, _ = transitions(rules)
        for s in sorted(set(MAPS) - display_seen):
            native = encode([edge(t, inverse) for t in track_list(s)])
            if native in native_seen or native in previous:
                continue
            for k, pair in enumerate(PAIRS.values()):
                after = graph[s][k]
                if after != s and after != s ^ BITS[pair]:
                    stimuli[s, k][inst] = after

    # Select whole counterfactual groups, allowing at most one group per map.
    # The objective counts distinct public prompts for the fixed 144 items.
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import coo_matrix
    import numpy as np

    candidates = []
    for (s, k), outcomes in stimuli.items():
        for size in range(4, min(len(outcomes), 9) + 1):
            for group in combinations(outcomes, size):
                if len({outcomes[w] for w in group}) == size:
                    candidates.append((s, k, group))
    maps = sorted({s for s, _, _ in candidates})
    map_index = {s: i for i, s in enumerate(maps)}
    key_rows = sorted({(w, k) for _, k, group in candidates for w in group})
    key_start = 12 + len(maps)
    case_start = key_start + len(key_rows)
    rows, cols = [], []
    for j, (s, k, group) in enumerate(candidates):
        rows.append(12 + map_index[s])
        cols.append(j)
        for w in group:
            rows.append(WORLD.index(w))
            cols.append(j)
            rows.append(key_start + key_rows.index((w, k)))
            cols.append(j)
        rows.append(case_start + branch(s, PAIRS[KEYS[k]]))
        cols.append(j)
    matrix = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(case_start + 3, len(candidates)))
    lower = [12]*12 + [0]*len(maps) + [1]*len(key_rows) + [1]*3
    upper = [12]*12 + [1]*len(maps) + [12]*len(key_rows) + [144]*3
    limits = LinearConstraint(matrix, lower, upper)
    solution = milp(np.ones(len(candidates)), integrality=np.ones(len(candidates)),
                    bounds=Bounds(0, 1), constraints=limits, options={"time_limit": 40})
    if solution.x is None:
        raise ValueError(f"No feasible matched design: {solution.message}")
    cases, public = defaultdict(list), {}
    for (s, k, group), selected in zip(candidates, solution.x):
        if selected < 0.5:
            continue
        label = f"S{len(public)+1:02}"
        public[label] = dict(inspection_pairs=PAIRS, before=track_list(s), action=KEYS[k])
        for inst in group:
            cases[inst].append(dict(stimulus=label, after=track_list(stimuli[s,k][inst])))
    for path, data in (("public/questions.json", public), ("private/cases.json", cases)):
        dest = OUT / path
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def questions(instance):
    """Return the assigned public stimuli; keep assignment and scoring metadata off the wire."""
    stimuli = read(OUT / "public/questions.json")
    return {row["stimulus"]: stimuli[row["stimulus"]]
            for row in read(OUT / "private/cases.json")[instance]}


def answers(instance):
    return {row["stimulus"]: row["after"] for row in read(OUT / "private/cases.json")[instance]}


def messages(instance, stimulus, condition):
    from skill_experiments.family_inputs import FamilyInputs
    adapter = FamilyInputs("state_prediction", instance)
    if condition == "histories":
        return adapter.history_messages(stimulus)
    if condition in ("direct", "given_rules"):
        return adapter.prediction_cases(given_rules=condition == "given_rules")[stimulus]
    raise ValueError(condition)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("build")
    render = sub.add_parser("show")
    render.add_argument("instance", choices=WORLD)
    render.add_argument("stimulus")
    render.add_argument("condition", choices=("direct", "histories", "given_rules"))
    args = parser.parse_args()
    if args.action == "build":
        build()
    else:
        if args.stimulus not in {c["stimulus"] for c in read(OUT / "private/cases.json")[args.instance]}:
            parser.error("Stimulus is not assigned to this instance")
        print(json.dumps(messages(args.instance, args.stimulus, args.condition)))
