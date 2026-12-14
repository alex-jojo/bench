"""Check held-out profiles, rule identifiability, execution and scoring."""
from itertools import combinations, product
import json

from multi_select.training_design import record_label
from multi_select.structured_history import CHAT_FILE, structured_record

from .core import BUDGET, CATALOG, COMPANIES, data_for, FIELDS, Letter, grade, messages, read_rows, with_next_action
from .policies import CONDITIONAL, POLICIES, policy_text
from .recover import FACTS, flags_from_order, recover_messages
from .transcript import SYSTEM, first_user, observation_message
from .fixtures import FLAGS, SUBMIT, TEST_PROFILES, add_section, build_chats, expected, order


def verify_policy_text(policy, profiles, targets):
    """Interpret the English clauses independently of the fixture predicates."""
    clauses = {
        "attends cohort training": ("cohort_training", True),
        "does not attend cohort training": ("cohort_training", False),
        "receives company equipment": ("company_equipment", True),
        "receives no company equipment": ("company_equipment", False),
        "moves from another city": ("cross_city_move", True),
        "stays in the same city": ("cross_city_move", False),
        "has requested relocation support": ("support_requested", True),
        "has not requested relocation support": ("support_requested", False),
        "usually works remotely": ("normally_remote", True),
        "usually works on site": ("normally_remote", False),
    }
    _, always, *conditional = policy.splitlines()
    assert always == "Always include a (Appointment)."
    rules = {}
    for key, line in zip("bcdefxy", conditional, strict=True):
        prefix = f"Include {key} ({CATALOG[key]['title']}) exactly when the employee "
        assert line.startswith(prefix) and line.endswith(".")
        condition = line[len(prefix):-1]
        assert condition.endswith(", or both") == (" or " in condition)
        groups = condition.removesuffix(", or both").split(" or ")
        rules[key] = [[clauses[term] for term in group.split(" and ")] for group in groups]
    for profile, target in zip(profiles, targets, strict=True):
        facts = set(zip(FLAGS, profile, strict=True))
        selected = {"a"}
        selected.update(key for key, groups in rules.items() if any(facts.issuperset(group) for group in groups))
        assert selected == set(target), (profile, selected, set(target))


def verify_contrasts(profiles, targets, test_profiles):
    """Check actual decisions, independently of the encoded policy and English text."""
    by_profile = dict(zip(profiles, targets, strict=True))
    assert set.intersection(*(set(target) for target in targets)) == {"a"}
    assert set.union(*(set(target) for target in targets)) == set(CATALOG)
    # Toggle one fact at a time. A natural trigger may suppress its section
    # or leave it unchanged, but can never turn that section on.
    for section, indices in (("c", (0,)), ("d", (1,)), ("e", (2, 3)), ("f", (4,))):
        decreases = 0
        for index in indices:
            for p in profiles:
                if p[index]:
                    continue
                on = p[:index] + (True,) + p[index+1:]
                before, after = section in by_profile[p], section in by_profile[on]
                assert before >= after, (p, section)
                decreases += before and not after
        assert decreases > 0
    for section, expected_count in (("b", 8), ("x", 24), ("y", 24)):
        assert sum(section in target for target in targets) == expected_count

    for p, target in by_profile.items():
        training, equipment, move, support, remote = p
        for relocation in (move, support, move or support, move and support):
            common = {"a", "b"}
            common.update(k for k, present in zip("cdef", (training, equipment, relocation, remote))
                          if present)
            distance = len(common.symmetric_difference(target))
            assert distance >= 3, (p, target, common)
            if p in test_profiles:
                # Even inverting all decisions except the appointment must fail.
                assert distance < 7, (p, target, common)
    for key in CONDITIONAL:
        count = sum(key in by_profile[p] for p in test_profiles)
        assert 2 <= count <= 10, (key, count)


def verify(company="OL01"):
    data = data_for(company)
    cases = read_rows(data / "public/test/questions.jsonl")
    answers = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
    records = read_rows(data / "public/training/trajectories.jsonl")
    training = read_rows(data / "public/training" / CHAT_FILE)
    policy = (data / "private/policy.txt").read_text(encoding="utf-8").strip()
    assert policy == policy_text(company).strip()
    test_profiles = set()
    assert len(cases) == len(answers) == 12 and len(training) == 20
    for i, (case, bits) in enumerate(zip(cases, TEST_PROFILES, strict=True), 1):
        assert case["id"] == f"Q{i:02d}"
        profile = tuple(case["flags"][k] for k in FLAGS)
        assert profile == tuple(x == "1" for x in bits)
        test_profiles.add(profile)
        key = answers[case["id"]]
        assert case == order(case["id"], bits, i)
        assert key == expected(case, company)
        ids = list(key)
        assert set(case["reference"]) == {field for fields in FIELDS.values() for field in fields}
        direct, given = (messages(case, cond, company) for cond in ("direct", "given_rules"))
        assert given[0] == direct[0] and policy not in direct[0]["content"]
        observation = direct[1]["content"]
        scene = observation.split("\n\nCurrent draft:")[0]
        assert given[1]["content"] == with_next_action(scene + "\n\n### Reference material (rules)\n\n" + policy, [], BUDGET)
        assert "add_section" in observation and "write_section" not in observation
        assert all(value not in observation for value in case["reference"].values())
        for mask in range(256):
            selected = [k for j,k in enumerate(FIELDS) if mask & (1 << j)]
            letter = Letter(case)
            for k in selected:
                assert letter.step(add_section(k))["ok"]
            assert letter.render() is None
            assert grade(letter, key)["partial_score"] == 0
            assert letter.step(SUBMIT)["ok"]
            assert letter.draft == selected
            assert all(case["reference"][field] in letter.render() for k in selected for field in FIELDS[k])
            result = grade(letter, key)
            assert result["task_success"] == (set(selected) == set(ids))
            assert result["partial_score"] == (len(selected)/len(ids) if set(selected) <= set(ids) else 0)
        letter = Letter(case)
        for k in [*ids, "a"]:
            assert letter.step(add_section(k))["ok"]
        letter.step(SUBMIT)
        result = grade(letter, key)
        assert not result["task_success"] and result["partial_score"] == 0 and result["duplicate"] == ["a"]
        letter = Letter(case)
        for _ in range(BUDGET):
            assert not letter.step('{} {}')["ok"]
        assert letter.status == "exhausted" and grade(letter,key)["partial_score"] == 0

    examples = {}
    direct = {}
    assert training == build_chats(company)
    assert records == [structured_record(company, chat) for chat in training]
    assert sum(row["task_success"] for row in training) == 10
    assert tuple(FACTS) == FLAGS
    inferred = recover_messages([{"messages": row["messages"], "task_success": row["task_success"]}
                                 for row in training])
    assert recover_messages(records) == inferred
    negatives = set()
    for idx, row in enumerate(training, 1):
        assert set(row) == {"id", "messages", "steps", "process_points", "task_success"}
        assert row["id"] == f"R{idx:02d}"
        facts = flags_from_order(row["messages"][1]["content"])
        profile = tuple(facts[k] for k in FLAGS)
        case = order(row["id"], "".join(str(int(v)) for v in profile), 20 + idx)
        chat = [{"role": "system", "content": SYSTEM}, first_user(company, case)]
        points = 0
        assert profile not in test_profiles and profile not in examples
        letter = Letter(case)
        labels = examples.setdefault(profile, {})
        seen = set()
        assert 4 <= len(row["steps"]) <= 8
        assert row["steps"][-1]["action"] == SUBMIT
        target = expected(case, company)
        for step in row["steps"]:
            action = step["action"]
            text = json.dumps(action, separators=(",", ":"))
            chat.append({"role": "assistant", "content": text})
            live = letter.step(text)
            if live["status"] == "open":
                chat.append({"role": "user", "content": observation_message(case["reference"], live)})
            assert live["ok"] and "reward" not in live
            earned = False
            if action["tool"] == "add_section":
                key = action["arguments"]["section"]
                assert key not in seen and action == add_section(key)
                earned = key in target
                if not earned:
                    negatives.add(key)
                record_label(labels, key, bool(step["observation"]["reward"]))
                seen.add(key)
            assert type(step["observation"]["reward"]) is int
            assert step["observation"] == {**live, "reward": int(earned)}
            points += int(earned)
            assert type(step["points"]) is int and step["points"] == points
        assert row["messages"] == chat and len(chat) == 2*len(row["steps"]) + 1
        assert type(row["process_points"]) is int and row["process_points"] == points
        assert len(seen ^ set(target)) == int(not row["task_success"])
        assert row["task_success"] == grade(letter, target)["task_success"] == (seen == set(target))
        direct[profile] = labels.copy()
        if row["task_success"]:
            for key in FIELDS:
                record_label(labels, key, key in seen)
    assert negatives == set(CONDITIONAL)
    profiles = list(product((False, True), repeat=5))
    candidates = {tuple((mask >> (2*p[i] + p[j])) & 1 for p in profiles)
                  for i,j in combinations(range(5), 2) for mask in range(16)}
    full_targets = [expected(order("audit", "".join(str(int(flag)) for flag in p), 0), company) for p in profiles]
    verify_policy_text(policy, profiles, full_targets)
    verify_contrasts(profiles, full_targets, test_profiles)
    assert len(candidates) == 112
    single_step_unique = []
    conditional = []
    both_rewards = []
    for k in FIELDS:
        matches = [rule for rule in candidates
                   if all(rule[profiles.index(p)] == labels[k] for p, labels in examples.items() if k in labels)]
        assert len(matches) == 1
        assert inferred[k] == matches[0] == tuple(k in target for target in full_targets)
        if len(set(matches[0])) > 1:
            conditional.append(k)
        observed = {profiles.index(p): labels[k] for p, labels in direct.items() if k in labels}
        if len(set(observed.values())) == 2:
            both_rewards.append(k)
        if sum(all(rule[i] == value for i, value in observed.items()) for rule in candidates) == 1:
            single_step_unique.append(k)
        for case in cases:
            profile = tuple(case["flags"][flag] for flag in FLAGS)
            assert matches[0][profiles.index(profile)] == (k in answers[case["id"]])
    assert set(both_rewards) == set(CONDITIONAL)
    return dict(reference_passes=len(cases), terminal_sets_checked=len(cases)*256, training_replays=len(training),
                training_successes=10, training_failures=10,
                training_calls=sum(len(r["steps"]) for r in training),
                process_points=sum(r["process_points"] for r in training),
                unique_from_successful_chats=len(inferred), train_test_profile_overlap=0,
                candidate_rules=len(candidates), uniquely_identified_section_rules=len(FIELDS),
                step_only_unique=len(single_step_unique), conditional_rules=len(conditional),
                conditional_step_only_unique=len(set(conditional) & set(single_step_unique)),
                conditional_with_both_rewards=len(set(conditional) & set(both_rewards)))


def verify_pair(first_company="OL01", second_company="OL02"):
    companies = (first_company, second_company)
    results = {company: verify(company) for company in companies}
    first, second = (data_for(company) for company in companies)
    questions = "public/test/questions.jsonl"
    assert read_rows(first / questions) == read_rows(second / questions)
    a, b = (json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
            for data in (first, second))
    differences = [qid for qid in a if a[qid] != b[qid]]
    (changed,) = [k for k, r, s in zip(CONDITIONAL, POLICIES[first_company], POLICIES[second_company],
                                       strict=True) if r != s]
    assert len(differences) >= 3
    for qid in differences:
        assert a[qid].keys() ^ b[qid].keys() == {changed}
        assert all(a[qid][k] == b[qid][k] for k in a[qid].keys() & b[qid].keys())
    return {**results, "different_answers": differences}


def verify_suite():
    reference = read_rows(data_for("OL01") / "public/test/questions.jsonl")
    signatures = {}
    for company in COMPANIES:
        data = data_for(company)
        assert read_rows(data / "public/test/questions.jsonl") == reference
        keys = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
        signatures[company] = [frozenset(keys[case["id"]]) for case in reference]
    for a, b in combinations(COMPANIES, 2):
        differences = sum(x != y for x, y in zip(signatures[a], signatures[b], strict=True))
        assert differences >= 3, (a, b, differences)
    for answers in zip(*signatures.values(), strict=True):
        assert len(set(answers)) >= 3
    return {f"{a}/{b}": verify_pair(a, b) for a, b in zip(COMPANIES[::2], COMPANIES[1::2])}


if __name__ == "__main__":
    print(json.dumps(verify_suite(), indent=2))
