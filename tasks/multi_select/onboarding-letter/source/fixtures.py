"""Generate distinct company work orders and scripted, outcome-labeled training histories."""
import argparse
from datetime import date, timedelta
import json
import random

from multi_select.training_design import successful_orders

from .core import CATALOG, COMPANIES, data_for, FIELDS, Letter, grade, public_order
from .core import step_reward as training_reward
from .policies import CONDITIONAL, POLICIES, applies, policy_text


FLAGS = ("cohort_training", "company_equipment", "cross_city_move", "support_requested", "normally_remote")
# Keep the work orders and the train/test split identical across editions.
TEST_PROFILES = (
    "00000", "10000", "01000", "11000", "10001", "00001",
    "00100", "00010", "00110", "10110", "01101", "11111",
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
    keys = ["a"]
    keys.extend(key for key, rule in zip(CONDITIONAL, POLICIES[company], strict=True)
                if applies(rule, case["flags"]))
    return {key: section(case, key) for key in keys}


def add_section(key):
    return {"tool": "add_section", "arguments": {"section": key}}


SUBMIT = {"tool": "submit", "arguments": {}}


def history(case, sections, run_id, company="OL01"):
    target = expected(case, company)
    letter = Letter(case)
    actions = [add_section(key) for key in sections] + [SUBMIT]
    steps = []
    for action in actions:
        event = letter.step(action)
        steps.append(dict(action=action, observation={**event, "reward": training_reward(action, event, target)}))
    passed = grade(letter, target)["task_success"]
    return dict(id=run_id, source="scripted", work_order=public_order(case), steps=steps, task_success=passed)


def write_rows(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8", newline="\n")


def build_training(company):
    cases = [order(f"T{n:02d}", f"{n:05b}", 20 + n) for n in range(32)]
    targets = [list(expected(case, company)) for case in cases]
    held_out = {int(bits, 2) for bits in TEST_PROFILES}
    allowed = [n for n in range(32) if n not in held_out]
    rng = random.Random(15000 + int(company[2:]))
    rng.shuffle(allowed)
    mistakes = {}
    for i, n in enumerate(allowed):
        target = targets[n]
        extras = sorted(CATALOG.keys() - set(target))
        if len(target) == 2:
            # Two-section letters are too short for a successful training episode.
            sections = target + rng.sample(extras, 4)
        elif len(target) == 7 or (len(target) >= 4 and i % 2):
            # Seven additions already fill the training budget before submission.
            omitted = rng.choice(target)
            sections = [key for key in target if key != omitted]
        else:
            count = rng.randint(1, min(4, 7 - len(target)))
            sections = target + rng.sample(extras, count)
        mistakes[n] = sections
    # A successful draft also labels its absent sections. Only the combined
    # evidence must distinguish the policy from all competing two-flag rules.
    successes = successful_orders(targets, mistakes, CATALOG, rng)
    records = []
    for i, n in enumerate(allowed, 1):
        sections = list(targets[n] if n in successes else mistakes[n])
        rng.shuffle(sections)
        row = history(cases[n], sections, f"R{i:02d}", company)
        assert 4 <= len(row["steps"]) <= 8 and row["task_success"] == (n in successes)
        records.append(row)
    return records


def build(company="OL01", *, training_only=False):
    data = data_for(company)
    records = build_training(company)
    write_rows(data / "public/training/trajectories.jsonl", records)
    if training_only:
        return
    (data / "private").mkdir(parents=True, exist_ok=True)
    (data / "private/policy.txt").write_text(policy_text(company), encoding="utf-8", newline="\n")
    tests, answers = [], {}
    for i, bits in enumerate(TEST_PROFILES, 1):
        case = order(f"Q{i:02d}", bits, i)
        tests.append(case)
        answers[case["id"]] = expected(case, company)
    write_rows(data / "public/test/questions.jsonl", tests)
    (data / "private/answers.json").write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--training-only", action="store_true",
                        help="Regenerate the 240 public training trajectories and leave test fixtures untouched.")
    args = parser.parse_args()
    for company in COMPANIES:
        build(company, training_only=args.training_only)
