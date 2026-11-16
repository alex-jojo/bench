"""Build and validate single-file CODEOWNERS environments."""

import argparse
import itertools
import json
import random
from collections import Counter
from fnmatch import fnmatchcase
from pathlib import Path


TEAMS = ("@example/payments", "@example/quality", "@example/sdk-tooling", "@example/core")
RULES = {
    "CO01": (("af", 0), ("bd", 1), ("ce", 2)),
    "CO02": (("bf", 1), ("cd", 2), ("ae", 0)),
}
PATTERNS = {
    "ad": "**/payments/v2/**",
    "ae": "**/payments/**/models/**",
    "af": "**/payments/**/*.py",
    "bd": "**/tests/**/v2/**",
    "be": "**/tests/**/models/**",
    "bf": "**/tests/**/*.py",
    "cd": "**/v2/generated/**",
    "ce": "**/generated/models/**",
    "cf": "**/generated/**/*.py",
}
PACKAGE = Path(__file__).resolve().parent
ROWS = tuple(itertools.product((0, 1), repeat=6))
FEATURES = "abcdef"
SEED = 27043
TEST_PANEL = ("110111", "100011", "101111", "011111", "100010", "101010",
              "011110", "010110", "010011", "001010", "011010", "001101")


def path_for(bits):
    payments, tests, generated, v2, models, python = bits
    module = "payments" if payments else "orders"
    operation = "refund" if payments else "dispatch"
    if not models:
        operation += "_codec"
    if python:
        filename = ("test_" if tests else "") + operation + ".py"
    else:
        filename = operation + (".test.ts" if tests else ".ts")
    return "/".join(("sdk", "tests" if tests else "src", module, "v2" if v2 else "v1",
                     "generated" if generated else "custom", "models" if models else "codecs", filename))


def bits_from_path(path):
    parts = path.split("/")
    assert len(parts) == 7 and parts[0] == "sdk"
    return tuple(map(int, (parts[2] == "payments", parts[1] == "tests", parts[4] == "generated",
                          parts[3] == "v2", parts[5] == "models", parts[6].endswith(".py"))))


def hit(term, bits):
    return all(bits[FEATURES.index(letter)] for letter in term)


def owner(rules, bits):
    return next((team for term, team in rules if hit(term, bits)), 3)


def owner_file(rules):
    return [("*", 3)] + [(PATTERNS[term], team) for term, team in reversed(rules)]


def matches(pattern, path):
    """Match the small positive CODEOWNERS glob subset emitted by this pilot."""
    if pattern == "*":
        return True

    def match(parts, suffix):
        if not parts:
            return not suffix
        if parts[0] == "**":
            return match(parts[1:], suffix) or (bool(suffix) and match(parts, suffix[1:]))
        return bool(suffix) and fnmatchcase(suffix[0], parts[0]) and match(parts[1:], suffix[1:])

    return match(pattern.split("/"), path.split("/"))


def coverage_ok(selected, rules):
    conflicts = set()
    flipped_dimensions = set()
    for bits in selected:
        flags = [hit(term, bits) for term, _ in rules]
        if any(flags):
            first = flags.index(True)
            conflicts.update((first, later) for later in range(first + 1, 3) if flags[later])
        for dim in range(6):
            other = bits[:dim] + (1 - bits[dim],) + bits[dim + 1:]
            if other in selected and owner(rules, bits) != owner(rules, other):
                flipped_dimensions.add(dim)
    return conflicts == {(0, 1), (0, 2), (1, 2)} and len(flipped_dimensions) >= 2


def select_tests():
    """Freeze identical paths and IDs across the two counterfactual conditions."""
    selected = [tuple(map(int, text)) for text in TEST_PANEL]
    assert len(set(selected)) == 12
    for rules in RULES.values():
        counts = Counter(owner(rules, x) for x in selected)
        assert sorted(counts.values()) == [3, 3, 3, 3]
        assert coverage_ok(set(selected), rules)
    assert sum(owner(RULES["CO01"], x) != owner(RULES["CO02"], x) for x in selected) == 10
    return selected


def suite12_cases():
    design = json.loads((PACKAGE / "suite12_design.json").read_text(encoding="utf-8-sig"))
    repositories = design["repositories"]
    ids = [item["id"] for item in repositories]
    assert len(ids) == 12 and set(ids) == {f"CO{i:02}" for i in range(1, 13)}
    cases = {}
    for item in repositories:
        repo = item["id"]
        priority = item["priority"]
        assert len(priority) == 3 and all(term in PATTERNS for term in priority)
        assert sorted("".join(priority)) == list(FEATURES)
        rules = tuple((term, "abc".index(term[0])) for term in priority)
        test_masks = item["test_masks"]
        assert len(test_masks) == 12 and len(set(test_masks)) == 12
        assert all(type(mask) is int and 0 <= mask < len(ROWS) for mask in test_masks)
        tests = [ROWS[i] for i in test_masks]
        assert sorted(Counter(owner(rules, x) for x in tests).values()) == [3, 3, 3, 3]
        assert coverage_ok(set(tests), rules)
        random.Random(SEED * 2 + int(repo[-2:])).shuffle(tests)
        cases[repo] = (rules, tests)
    truth_tables = {tuple(owner(rules, x) for x in ROWS) for rules, _ in cases.values()}
    assert len(truth_tables) == 12
    return cases


def candidate_masks(mixed=False):
    """For each (bits, team), encode all candidate policies that predict this team."""
    count = 155520 if mixed else 51840
    encoded = [[bytearray(count // 8) for _ in TEAMS] for _ in ROWS]
    terms = []
    for size in (1, 2, 3):
        for group in itertools.combinations(range(6), size):
            variables = sum(1 << dim for dim in group)
            for gate in ([all] if size == 1 else [all, any]):
                hits = tuple(gate(x[dim] for dim in group) for x in ROWS)
                terms.append((variables, hits))
            if mixed and size == 3:
                for pivot in group:
                    left, right = (dim for dim in group if dim != pivot)
                    disjunction = tuple(x[pivot] or (x[left] and x[right]) for x in ROWS)
                    conjunction = tuple(x[pivot] and (x[left] or x[right]) for x in ROWS)
                    terms.extend(((variables, disjunction), (variables, conjunction)))
    mappings = list(itertools.permutations(range(4)))
    index = 0
    for left, first in terms:
        for middle, second in terms:
            if left & middle:
                continue
            for right, third in terms:
                if right != 63 ^ (left | middle):
                    continue
                branch = [0 if p else 1 if q else 2 if r else 3 for p, q, r in zip(first, second, third)]
                for mapping in mappings:
                    byte, bit = divmod(index, 8)
                    flag = 1 << bit
                    for row, which in enumerate(branch):
                        encoded[row][mapping[which]][byte] |= flag
                    index += 1
    assert index == count
    return {x: [int.from_bytes(mask, "little") for mask in masks] for x, masks in zip(ROWS, encoded)}, (1 << count) - 1


def build_history(repo, rules, tests, masks, universe, classify=owner):
    rng = random.Random(SEED + int(repo[-2:]))
    available = sorted(set(ROWS) - set(tests))
    correct_flags = [True, False] * 10
    rng.shuffle(correct_flags)
    history, survivor_counts = [], []
    alive = universe
    for number, correct in enumerate(correct_flags, 1):
        options = [(x, label) for x in available for label in range(4)
                   if (classify(rules, x) == label) == correct]
        rng.shuffle(options)

        def remaining(choice):
            x, label = choice
            predicted = masks[x][label]
            return alive & (predicted if correct else ~predicted)

        x, label = min(options, key=lambda choice: remaining(choice).bit_count())
        alive = remaining((x, label))
        available.remove(x)
        history.append({"id": f"H{number:02}", "path": path_for(x), "submitted": TEAMS[label],
                        "feedback": {"correct": correct}})
        survivor_counts.append(alive.bit_count())
    assert alive.bit_count() == 1, (repo, survivor_counts)
    assert all(alive & masks[x][classify(rules, x)] for x in ROWS)
    return history, survivor_counts


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def audit_suite12(output, repos):
    labels_by_path = {}
    keyword_correct = 0
    for repo in repos:
        keys = json.loads((output / repo / "author" / "answer_key.json").read_text(encoding="utf-8"))
        test_file = output / repo / "public" / "test12.jsonl"
        for line in test_file.read_text(encoding="utf-8").splitlines():
            case = json.loads(line)
            path = case["path"]
            actual = keys[case["id"]]
            labels_by_path.setdefault(path, Counter())[actual] += 1
            payments, tests, generated, *_ = bits_from_path(path)
            guess = next((team for yes, team in ((tests, 1), (payments, 0), (generated, 2)) if yes), 3)
            keyword_correct += TEAMS[guess] == actual
    counts = list(labels_by_path.values())
    write_json(output / "validation.json", {
        "repositories": len(repos), "tests": sum(sum(c.values()) for c in counts),
        "distinct_test_paths": len(counts), "shared_paths_with_different_labels": sum(len(c) >= 2 for c in counts),
        "path_only_oracle_correct": sum(max(c.values()) for c in counts), "keyword_heuristic_correct": keyword_correct,
    })


def build(output, suite12=False):
    if suite12:
        cases = suite12_cases()
    else:
        pilot_tests = select_tests()
        cases = {repo: (rules, pilot_tests) for repo, rules in RULES.items()}
    masks, universe = candidate_masks()
    task = "A ready-for-review pull request changes only the file below. Under this repository's CODEOWNERS policy, which team owns the file?"
    for repo, (rules, tests) in cases.items():
        public = output / repo / "public"
        author = output / repo / "author"
        for directory in (public, author):
            directory.mkdir(parents=True, exist_ok=True)
        patterns = owner_file(rules)
        for x in ROWS:
            path = path_for(x)
            assert bits_from_path(path) == x
            matching_owners = [team for pattern, team in patterns if matches(pattern, path)]
            assert matching_owners[-1] == owner(rules, x)
        history, counts = build_history(repo, rules, tests, masks, universe)
        questions = [{"id": f"Q{i:02}", "task": task, "path": path_for(x), "options": list(TEAMS)}
                     for i, x in enumerate(tests, 1)]
        for filename, rows in (("training20.jsonl", history), ("test12.jsonl", questions)):
            (public / filename).write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        (author / "CODEOWNERS").write_text("".join(f"{pattern:26} {TEAMS[team]}\n" for pattern, team in patterns),
                                          encoding="utf-8")
        answer_key = {q["id"]: TEAMS[owner(rules, x)] for q, x in zip(questions, tests)}
        write_json(author / "answer_key.json", answer_key)
        # Recheck the persisted public records, without using the held-out labels to filter candidates.
        persisted = [json.loads(s) for s in (public / "training20.jsonl").read_text(encoding="utf-8").splitlines()]
        assert len({h["path"] for h in persisted}) == 20
        assert not {h["path"] for h in persisted} & {q["path"] for q in questions}
        assert sum(h["feedback"]["correct"] for h in persisted) == 10
        alive = universe
        for h, expected_count in zip(persisted, counts):
            x = bits_from_path(h["path"])
            label = TEAMS.index(h["submitted"])
            correct = h["feedback"]["correct"]
            assert (owner(rules, x) == label) == correct
            alive &= masks[x][label] if correct else ~masks[x][label]
            assert alive.bit_count() == expected_count
        assert alive.bit_count() == 1
        write_json(author / "validation.json", {
            "candidate_count": universe.bit_count(), "survivors_after_each_history": counts,
            "tests_per_team": dict(Counter(answer_key.values())), "native_glob_subset_paths_checked": len(ROWS),
        })
        print(f"{repo}: 20 histories, 12 tests, 64 possible paths checked; "
              f"{universe.bit_count()} candidate policies reduced to {counts[-1]}.")
    if suite12:
        audit_suite12(output, cases)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite12", action="store_true", help="Build the 12-repository candidate suite.")
    parser.add_argument("--out", type=Path, help="Override the generated data directory.")
    args = parser.parse_args()
    build(args.out or PACKAGE / ("data12" if args.suite12 else "data"), suite12=args.suite12)
