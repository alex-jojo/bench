"""Generate distinct company work orders and scripted, outcome-labeled training histories."""
import argparse
from datetime import date, timedelta
from itertools import combinations
import json
import random

from multi_select.chat_history import transcript
from multi_select.structured_history import structured_record, write_training
from multi_select.training_design import boolean_rules

from .core import CATALOG, COMPANIES, data_for, FIELDS, Letter, grade
from .core import step_reward as training_reward
from .transcript import SYSTEM, first_user, observation_message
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
    messages = [{"role": "system", "content": SYSTEM}, first_user(company, case)]
    steps = []
    for action in actions:
        text = json.dumps(action, separators=(",", ":"))
        messages.append({"role": "assistant", "content": text})
        event = letter.step(text)
        if event["status"] == "open":
            messages.append({"role": "user", "content": observation_message(case["reference"], event)})
        reward = training_reward(action, event, target)
        steps.append({"action": action, "observation": {**event, "reward": reward}})
    return transcript(run_id, messages, steps, grade(letter, target)["task_success"])


def write_rows(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8", newline="\n")


def _extra_sections(targets, remaining, keys=CONDITIONAL):
    """Match each conditional ID to one failure where adding it earns zero."""
    if not keys:
        # The three remaining letters each omit one required section.
        return {} if all(len(targets[n]) >= 4 for n in remaining) else None
    options = {k: [n for n in remaining if k not in targets[n] and len(targets[n]) <= 6]
               for k in keys}
    key = min(keys, key=lambda k: len(options[k]))
    for n in sorted(options[key], key=lambda n: len(targets[n])):
        rest = _extra_sections(targets, [m for m in remaining if m != n], keys.replace(key, ""))
        if rest is not None:
            return {**rest, n: key}
    return None


def _design(targets, allowed):
    """Each alternative to each true rule must disagree on a successful order."""
    candidates = boolean_rules()
    eligible = [n for n in allowed if 3 <= len(targets[n]) <= 7]
    witnesses = set()
    for key in CATALOG:
        truth = tuple(key in target for target in targets)
        if truth not in candidates:
            raise ValueError(f"Unsupported section rule for {key}")
        for rule in candidates - {truth}:
            witnesses.add(sum(1 << n for n in eligible if truth[n] != rule[n]))
    witnesses = sorted(witnesses, key=int.bit_count)
    for success in combinations(eligible, 10):
        mask = sum(1 << n for n in success)
        if not all(mask & diff for diff in witnesses):
            continue
        errors = _extra_sections(targets, [n for n in allowed if n not in success])
        if errors is not None:
            return success, errors
    raise ValueError("No balanced ten-success design identifies all eight rules")


def build_chats(company):
    targets = [set(expected(order("design", f"{n:05b}", n), company)) for n in range(32)]
    allowed = [n for n in range(32) if f"{n:05b}" not in TEST_PROFILES]
    rng = random.Random(15000 + int(company[2:]))
    rng.shuffle(allowed)
    successes, extras = _design(targets, allowed)
    varied = set(rng.sample(allowed, 2))
    records = []
    for i, n in enumerate(allowed, 1):
        rid = f"R{i:02d}"
        case = order(rid, f"{n:05b}", 20 + i)
        sections = targets[n].copy()
        if n in extras:
            sections.add(extras[n])
        elif n not in successes:
            sections.remove(rng.choice(sorted(sections - {"a"})))
        # Live traces start with the appointment and usually follow catalog order.
        sequence = sorted(sections)
        if n in varied:
            j, k = rng.sample(range(1, len(sequence)), 2)
            sequence[j], sequence[k] = sequence[k], sequence[j]
        row = history(case, sequence, rid, company)
        assert 4 <= len(row["steps"]) <= 8 and row["task_success"] == (n in successes)
        records.append(row)
    return records


def build_training(company):
    return [structured_record(company, chat) for chat in build_chats(company)]


def build(company="OL01", *, training_only=False):
    data = data_for(company)
    write_training(data / "public/training", company, build_chats(company))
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
