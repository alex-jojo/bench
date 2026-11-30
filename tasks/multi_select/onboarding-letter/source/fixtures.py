"""Generate distinct company work orders and scripted, outcome-labeled training histories."""
from datetime import date, timedelta
from itertools import cycle
import json
import random

from multi_select.training_design import successful_orders

from .core import COMPANIES, data_for, FIELDS, Letter, grade
from .core import step_reward as training_reward
from .policies import POLICIES, RULES, policy_text


FLAGS = ("cohort_training", "company_equipment", "cross_city_move", "support_requested", "normally_remote")
# Profiles are in FLAGS order. Test section IDs are independent, hand-written oracle checks.
TESTS = (
    ("00000", "ab"), ("10000", "abc"), ("01000", "abd"), ("11000", "abcd"),
    ("10001", "abcf"), ("00001", "abf"), ("00100", "ab"), ("00010", "ab"),
    ("00110", "abe"), ("10110", "abce"), ("01101", "abdf"), ("11111", "abcdef"),
)


def order(case_id, profile, number):
    rng = random.Random(15000 + number)
    start = date(2027, 1, 4) + timedelta(weeks=number)
    contact = rng.choice(("Alex Reed", "Robin Hale", "Sam Dale", "Casey Moss"))
    ref = dict(position=rng.choice(("Design Assistant", "Office Coordinator", "Project Analyst")),
               start_date=start.isoformat(), contact_name=contact,
               contact_email=contact.lower().replace(" ", ".") + "@example.org",
               training_session=f"TR-{rng.randrange(1000, 9999)}",
               training_date=(start + timedelta(days=rng.choice((1, 2, 3)))).isoformat(),
               handover_method=rng.choice(("courier delivery", "desk pickup")),
               handover_date=(start + timedelta(days=rng.choice((-3, -2, 0)))).isoformat(),
               relocation_contact=rng.choice(("Pat North", "Jo Vale", "Chris Lane")),
               relocation_deadline=(start + timedelta(days=7)).isoformat(),
               access_slot=f"{start.isoformat()} {rng.choice(('09:30', '11:00', '14:00'))} UTC",
               referral_code=f"REF-{rng.randrange(1000, 9999)}",
               benefit_name=rng.choice(("book voucher", "museum pass")))
    return dict(id=case_id, flags=dict(zip(FLAGS, (x == "1" for x in profile))), reference=ref)


def section(case, key):
    return {field: case["reference"][field] for field in FIELDS[key]}


def expected(case, company="OL01"):
    keys = ["a", "b"]
    keys.extend(key for key, rule in zip("cdef", POLICIES[company]) if RULES[rule][0](case["flags"]))
    return {key: section(case, key) for key in keys}


def write(key, fields):
    return {"tool": "write_section", "arguments": {"section": key, "fields": fields}}


SUBMIT = {"tool": "submit", "arguments": {}}


def draft(case, target, failure):
    rows = list(target.items())
    if failure in ("probe_x", "probe_y"):
        # Seven distinct writes expose first-write rewards on a two-section order.
        skip = failure[-1]
        rows = [(key, section(case, key)) for key in FIELDS if key != skip]
    elif failure == "omit" and len(rows) <= 3:
        rows.append(("y", section(case, "y")))
    elif failure == "omit":
        rows.pop()
    elif failure == "extra":
        rows.append(("x", section(case, "x")))
    elif failure == "duplicate":
        rows.append(rows[0])
    elif failure == "value":
        key, fields = rows[-1]
        fields = fields.copy()
        field = next(iter(fields))
        fields[field] = order("other", "00000", 80)["reference"][field]
        if fields[field] == target[key][field]:
            fields[field] = "Unassigned"
        rows[-1] = key, fields
    return rows


def history(case, failure, run_id, company="OL01"):
    target = expected(case, company)
    rows = draft(case, target, failure)
    letter = Letter()
    actions = [write(key, fields) for key, fields in rows] + [SUBMIT]
    steps = []
    for action in actions:
        event = letter.step(action)
        steps.append(dict(action=action, observation={**event, "reward": training_reward(action, event, target)}))
    passed = grade(letter, target)["task_success"]
    assert 4 <= len(steps) <= 8 and passed == (failure is None)
    return dict(id=run_id, source="scripted", work_order=case, steps=steps, task_success=passed)


def write_rows(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8", newline="\n")


def test_specs(company):
    # Independent test-key fixtures for every optional-section predicate.
    active_on = {
        "T": {2,4,5,10,12}, "T&R": {5,12}, "T&!E": {2,5,10},
        "E": {3,4,11,12}, "E&R": {11,12}, "M&S": {9,10,12},
        "S": {8,9,10,12}, "M": {7,9,10,11,12}, "M|S": {7,8,9,10,11,12},
        "R": {5,6,11,12}, "R|T": {2,4,5,6,10,11,12},
    }
    rules = list(zip("cdef", POLICIES[company]))
    return [(bits, "ab" + "".join(k for k, rule in rules if i in active_on[rule]))
            for i, (bits, _) in enumerate(TESTS, 1)]


def build_training(company):
    cases = [order(f"T{n:02d}", f"{n:05b}", 20 + n) for n in range(32)]
    targets = [expected(case, company) for case in cases]
    held_out = {int(bits, 2) for bits, _ in TESTS}
    allowed = [n for n in range(32) if n not in held_out]
    rng = random.Random(15000 + int(company[2:]))
    rng.shuffle(allowed)
    faults, observed = {}, {}
    sparse_probes = cycle(("probe_x", "probe_y"))
    for i, n in enumerate(allowed):
        fault = ("omit", "extra", "duplicate", "value")[i % 4]
        if len(targets[n]) == 2:
            fault = next(sparse_probes)
        faults[n] = fault
        # A malformed field value cannot label a section's applicability.
        observed[n] = {k for k, fields in draft(cases[n], targets[n], fault)
                       if fields == section(cases[n], k)}
    successes = successful_orders(targets, observed, FIELDS, rng)
    return [history(cases[n], None if n in successes else faults[n], f"R{i:02d}", company)
            for i, n in enumerate(allowed, 1)]


def build(company="OL01"):
    data = data_for(company)
    (data / "private").mkdir(parents=True, exist_ok=True)
    (data / "private/policy.txt").write_text(policy_text(company), encoding="utf-8")
    tests, answers = [], {}
    for i, (bits, ids) in enumerate(test_specs(company), 1):
        case = order(f"Q{i:02d}", bits, i)
        assert "".join(expected(case, company)) == ids
        tests.append(case)
        answers[case["id"]] = expected(case, company)
    write_rows(data / "public/test/questions.jsonl", tests)
    (data / "private/answers.json").write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8")
    records = build_training(company)
    write_rows(data / "public/training/trajectories.jsonl", records)


if __name__ == "__main__":
    for company in COMPANIES:
        build(company)
