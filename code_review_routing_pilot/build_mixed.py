"""Build the mixed-rule CODEOWNERS suite from its twelve-repository design."""

import argparse
import hashlib
import json
import random
from collections import Counter
from pathlib import Path

from build import (FEATURES, PACKAGE, ROWS, SEED, TEAMS, audit_suite12, bits_from_path,
                   build_history, candidate_masks, hit, matches, path_for, write_json)


TASK = ("A ready-for-review pull request changes only the file below. Under this repository's "
        "CODEOWNERS policy, which team owns the file?")


def rule_hits(terms, bits):
    return any(hit(term, bits) for term in terms)


def mixed_owner(rules, bits):
    return next((team for terms, team in rules if rule_hits(terms, bits)), 3)


def term_pattern(term):
    """Translate a conjunction into a root-anchored glob in this SDK layout."""
    positions = (("b", "tests"), ("a", "payments"), ("d", "v2"),
                 ("c", "generated"), ("e", "models"))
    dirs = [name if factor in term else "*" for factor, name in positions]
    filename = "*.py" if "f" in term else "*"
    return "/".join(["", "sdk", *dirs, filename])


def native_rules(rules):
    lines = [("*", 3)]
    for terms, team in reversed(rules):
        lines.extend((term_pattern(term), team) for term in terms)
    return lines


def load_rules(item):
    result = []
    assigned = set()
    for entry in item["priority"]:
        terms = entry["when"]
        assert isinstance(terms, list) and terms
        assert all(isinstance(term, str) and term and len(set(term)) == len(term)
                   and set(term).issubset(FEATURES) for term in terms)
        variables = set("".join(terms))
        assert 1 <= len(variables) <= 3 and not assigned & variables
        assigned.update(variables)
        name = entry["team"].removeprefix("@example/")
        result.append((tuple(terms), TEAMS.index("@example/" + name)))
    assert assigned == set(FEATURES)
    assert sorted(team for _, team in result) == [0, 1, 2]
    return tuple(result)


def coverage(rules, tests):
    conflicts = set()
    flips = set()
    expected_arms = {(rank, term) for rank, (terms, _) in enumerate(rules, 1) if len(terms) > 1 for term in terms}
    witnessed_arms = set()
    test_set = set(tests)
    for x in tests:
        hits = [rank for rank, (terms, _) in enumerate(rules) if rule_hits(terms, x)]
        if hits:
            conflicts.update((hits[0] + 1, lower + 1) for lower in hits[1:])
            terms = rules[hits[0]][0]
            passing = [term for term in terms if hit(term, x)]
            if len(terms) > 1 and len(passing) == 1:
                witnessed_arms.add((hits[0] + 1, passing[0]))
        for dim in range(6):
            other = x[:dim] + (1 - x[dim],) + x[dim + 1:]
            if other in test_set and mixed_owner(rules, x) != mixed_owner(rules, other):
                flips.add(FEATURES[dim])
    assert conflicts == {(1, 2), (1, 3), (2, 3)} and len(flips) >= 2, (conflicts, flips)
    assert witnessed_arms == expected_arms, expected_arms - witnessed_arms
    return sorted(conflicts), sorted(flips), sorted(witnessed_arms)


def write_rows(path, rows):
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


def write_repository(output, item, masks, universe):
    repo = item["id"]
    rules = load_rules(item)
    patterns = native_rules(rules)
    table = tuple(mixed_owner(rules, x) for x in ROWS)
    for x, actual in zip(ROWS, table):
        path = path_for(x)
        assert bits_from_path(path) == x
        native = [team for pattern, team in patterns if matches(pattern.removeprefix("/"), path)]
        assert native[-1] == actual, (repo, x)
    indices = item["test_masks"]
    assert len(indices) == len(set(indices)) == 12 and all(type(i) is int and 0 <= i < 64 for i in indices)
    tests = [ROWS[i] for i in indices]
    counts = Counter(TEAMS[mixed_owner(rules, x)] for x in tests)
    assert sorted(counts.values()) == [3, 3, 3, 3], (repo, counts)
    conflicts, flips, witnessed_arms = coverage(rules, tests)
    random.Random(SEED * 2 + int(repo[-2:])).shuffle(tests)
    histories, survivors = build_history(repo, rules, tests, masks, universe, classify=mixed_owner)
    cases = [{"id": f"Q{i:02}", "task": TASK, "path": path_for(x), "options": list(TEAMS)}
             for i, x in enumerate(tests, 1)]
    answers = {row["id"]: TEAMS[mixed_owner(rules, x)] for row, x in zip(cases, tests)}
    root = output / repo
    public, author = root / "public", root / "author"
    public.mkdir(parents=True, exist_ok=True)
    author.mkdir(parents=True, exist_ok=True)
    write_rows(public / "test12.jsonl", cases)
    write_rows(public / "training20.jsonl", histories)
    write_json(author / "answer_key.json", answers)
    (author / "CODEOWNERS").write_text("".join(f"{pattern:35} {TEAMS[team]}\n" for pattern, team in patterns),
                                      encoding="utf-8")
    # Certify using only the publicly released observations, submissions and verdicts.
    history_file = (public / "training20.jsonl").read_text(encoding="utf-8").splitlines()
    released = [json.loads(line) for line in history_file]
    assert len(released) == len({h["path"] for h in released}) == 20
    assert {h["path"] for h in released}.isdisjoint(q["path"] for q in cases)
    assert sum(h["feedback"]["correct"] for h in released) == 10
    alive = universe
    for h, expected in zip(released, survivors):
        x = bits_from_path(h["path"])
        label = TEAMS.index(h["submitted"])
        correct = h["feedback"]["correct"]
        assert (mixed_owner(rules, x) == label) == correct
        alive &= masks[x][label] if correct else ~masks[x][label]
        assert alive.bit_count() == expected
    assert alive.bit_count() == 1 and all(alive & masks[x][team] for x, team in zip(ROWS, table))
    write_json(author / "validation.json", {
        "candidate_count": universe.bit_count(), "survivors_after_each_history": survivors,
        "native_glob_subset_paths_checked": len(ROWS), "tests_per_team": dict(counts),
        "priority_conflicts_covered": conflicts, "single_fact_flip_dimensions": flips,
        "or_arms_seen_as_sole_trigger_in_winning_rule": witnessed_arms,
    })
    return table


def build(design_file, output):
    design = json.loads(design_file.read_text(encoding="utf-8-sig"))
    items = design["repositories"]
    ids = [item["id"] for item in items]
    assert len(ids) == 12 and set(ids) == {f"CO{i:02}" for i in range(1, 13)}
    masks, universe = candidate_masks(mixed=True)
    truth_tables = {write_repository(output, item, masks, universe) for item in items}
    assert len(truth_tables) == len(items)
    audit_suite12(output, ids)
    files = [output / "validation.json"]
    for repo in ids:
        files.extend(output / repo / name for name in ("author/CODEOWNERS", "author/answer_key.json",
                     "author/validation.json", "public/test12.jsonl", "public/training20.jsonl"))
    checksums = {p.relative_to(output).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    write_json(output / "sha256.json", checksums)
    print(f"{len(items)} repositories, {len(items) * 64} paths verified, "
          f"{universe.bit_count()} candidates reduced to one per repository.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design", type=Path, default=PACKAGE / "mixed_design.json")
    parser.add_argument("--out", type=Path, default=PACKAGE / "data12_mixed")
    args = parser.parse_args()
    build(args.design, args.out)
