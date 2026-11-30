"""Check held-out profiles, rule identifiability, execution and scoring."""
from itertools import combinations, product
import json

from multi_select.training_design import record_label

from .core import BUDGET, COMPANIES, data_for, FIELDS, Letter, grade, messages, read_rows
from .policies import POLICIES, policy_text
from .fixtures import FLAGS, SUBMIT, test_specs, expected, order, section, write


def verify(company="OL01"):
    data = data_for(company)
    cases = read_rows(data / "public/test/questions.jsonl")
    answers = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
    training = read_rows(data / "public/training/trajectories.jsonl")
    policy = (data / "private/policy.txt").read_text(encoding="utf-8").strip()
    assert policy == policy_text(company).strip()
    test_profiles = set()
    assert len(cases) == len(answers) == 12 and len(training) == 20
    for i, (case, (bits, ids)) in enumerate(zip(cases, test_specs(company)), 1):
        assert case["id"] == f"Q{i:02d}"
        profile = tuple(case["flags"][k] for k in FLAGS)
        assert profile == tuple(x == "1" for x in bits)
        test_profiles.add(profile)
        key = answers[case["id"]]
        assert list(key) == list(ids) and key == expected(case, company)
        assert set(case["reference"]) == {field for fields in FIELDS.values() for field in fields}
        direct, given = (messages(case, cond, company) for cond in ("direct", "given_rules"))
        assert given[0] == direct[0] and policy not in direct[0]["content"]
        observation = direct[1]["content"]
        assert given[1]["content"] == observation + "\n\n### Reference material (rules)\n\n" + policy
        assert all(f"{field} = {value}" in observation for field, value in case["reference"].items())
        for mask in range(256):
            selected = [k for j,k in enumerate(FIELDS) if mask & (1 << j)]
            letter = Letter()
            for k in selected:
                assert letter.step(write(k, section(case, k)))["ok"]
            assert grade(letter, key)["partial_score"] == 0
            assert letter.step(SUBMIT)["ok"]
            result = grade(letter, key)
            assert result["task_success"] == (set(selected) == set(ids))
            assert result["partial_score"] == (len(selected)/len(ids) if set(selected) <= set(ids) else 0)
        for duplicate in (True, False):
            letter = Letter()
            for k in ids:
                fields = section(case, k)
                if k == "a" and not duplicate:
                    fields["start_date"] = "Incorrect"
                letter.step(write(k, fields))
            if duplicate:
                letter.step(write("a", section(case, "a")))
            letter.step(SUBMIT)
            result = grade(letter, key)
            assert not result["task_success"] and result["selection_exact"] == (not duplicate)
            assert result["partial_score"] == (0 if duplicate else (len(ids)-1)/len(ids))
        letter = Letter()
        for _ in range(BUDGET):
            assert not letter.step('{} {}')["ok"]
        assert letter.status == "exhausted" and grade(letter,key)["partial_score"] == 0

    examples = {}
    assert sum(row["task_success"] for row in training) == 10
    for row in training:
        case = row["work_order"]
        profile = tuple(case["flags"][k] for k in FLAGS)
        assert profile not in test_profiles
        letter = Letter()
        labels = examples.setdefault(profile, {})
        seen = set()
        assert 4 <= len(row["steps"]) <= 8
        remaining = expected(case, company).copy()
        for step in row["steps"]:
            action = step["action"]
            live = letter.step(action)
            assert "reward" not in live
            earned = False
            if live["ok"] and action["tool"] == "write_section":
                args = action["arguments"]
                key = args["section"]
                earned = remaining.pop(key, None) == args["fields"]
                if key not in seen and args["fields"] == section(case, key):
                    value = bool(step["observation"]["reward"])
                    record_label(labels, key, value)
                seen.add(key)
            assert type(step["observation"]["reward"]) is int
            assert step["observation"] == {**live, "reward": int(earned)}
        assert row["task_success"] == grade(letter, expected(case, company))["task_success"]
        if row["task_success"]:
            for key in FIELDS:
                record_label(labels, key, key in seen)
    profiles = list(product((False, True), repeat=5))
    candidates = {tuple((mask >> (2*p[i] + p[j])) & 1 for p in profiles)
                  for i,j in combinations(range(5), 2) for mask in range(16)}
    full_targets = [expected(order("audit", "".join(str(int(flag)) for flag in p), 0), company) for p in profiles]
    for k in FIELDS:
        matches = [rule for rule in candidates
                   if all(rule[profiles.index(p)] == labels[k] for p, labels in examples.items() if k in labels)]
        assert len(matches) == 1
        assert matches[0] == tuple(k in target for target in full_targets)
        for case in cases:
            profile = tuple(case["flags"][flag] for flag in FLAGS)
            assert matches[0][profiles.index(profile)] == (k in answers[case["id"]])
    return dict(reference_passes=len(cases), terminal_sets_checked=len(cases)*256, training_replays=len(training),
                training_successes=10, training_failures=10, train_test_profile_overlap=0,
                candidate_rules=len(candidates), uniquely_identified_section_rules=len(FIELDS))


def verify_pair(first_company="OL01", second_company="OL02"):
    companies = (first_company, second_company)
    results = {company: verify(company) for company in companies}
    first, second = (data_for(company) for company in companies)
    questions = "public/test/questions.jsonl"
    assert read_rows(first / questions) == read_rows(second / questions)
    a, b = (json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
            for data in (first, second))
    differences = [qid for qid in a if a[qid] != b[qid]]
    (changed,) = [k for k, r, s in zip("cdef", POLICIES[first_company], POLICIES[second_company]) if r != s]
    assert len(differences) >= 2
    for qid in differences:
        assert a[qid].keys() ^ b[qid].keys() == {changed}
        assert all(a[qid][k] == b[qid][k] for k in a[qid].keys() & b[qid].keys())
    return {**results, "different_answers": differences}


def verify_suite():
    reference = read_rows(data_for("OL01") / "public/test/questions.jsonl")
    signatures = set()
    for company in COMPANIES:
        data = data_for(company)
        assert read_rows(data / "public/test/questions.jsonl") == reference
        keys = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
        signatures.add(tuple(tuple(keys[case["id"]]) for case in reference))
    assert len(signatures) == len(COMPANIES)
    return {f"{a}/{b}": verify_pair(a, b) for a, b in zip(COMPANIES[::2], COMPANIES[1::2])}


if __name__ == "__main__":
    print(json.dumps(verify_suite(), indent=2))
