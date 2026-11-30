"""Public letter-writing interface, immutable document templates and terminal scoring."""
import json
from pathlib import Path
from string import Formatter

from skill_experiments.execution_reference import with_reference


ROOT = Path(__file__).resolve().parent
COMPANIES = tuple(f"OL{i:02d}" for i in range(1, 13))
DATA = ROOT / "data" / "OL01"
BUDGET = 12
TEMPLATES = {
    "a": ("Appointment", "You will start as {position} on {start_date}."),
    "b": ("Onboarding contact", "Your onboarding contact is {contact_name} ({contact_email})."),
    "c": ("Training schedule", "Attend session {training_session} on {training_date}."),
    "d": ("Equipment handover", "Your equipment handover is by {handover_method} on {handover_date}."),
    "e": ("Relocation support", "Contact {relocation_contact} by {relocation_deadline} to arrange support."),
    "f": ("Remote access", "Your remote access appointment is {access_slot}."),
    "x": ("Referral award", "Reference {referral_code} for the referral award."),
    "y": ("Anniversary benefit", "Your anniversary benefit is {benefit_name}."),
}
FIELDS = {key: [name for _, name, _, _ in Formatter().parse(template) if name]
          for key, (_, template) in TEMPLATES.items()}
CATALOG = {key: {"title": title, "fields": FIELDS[key]} for key, (title, _) in TEMPLATES.items()}


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def data_for(company):
    if company not in COMPANIES:
        raise ValueError(f"Unknown company: {company}")
    return DATA.parent / company


def initial_observation(case, company):
    return dict(company=company, work_order=case, catalog=CATALOG, draft=[], calls_left=BUDGET)


def messages(case, condition, company="OL01"):
    from multi_select.scenarios import fact_definitions, letter_task
    data = data_for(company)
    parts = [(ROOT / "interface.txt").read_text(encoding="utf-8").strip(), fact_definitions(company)]
    if condition not in ("direct", "given_rules"):
        raise ValueError(condition)
    parts.append((ROOT / "single_step.txt").read_text(encoding="utf-8").strip())
    initial = letter_task(initial_observation(case, company))
    if condition == "given_rules":
        initial = with_reference(initial, "rules", (data / "private/policy.txt").read_text(encoding="utf-8").strip())
    return [{"role": "system", "content": "\n\n".join(parts)},
            {"role": "user", "content": initial}]


class Letter:
    def __init__(self):
        self.draft = []
        self.calls = 0
        self.status = "open"

    def step(self, action):
        if self.status != "open":
            raise RuntimeError("The letter session has ended.")
        self.calls += 1
        if isinstance(action, str):
            try:
                action = json.loads(action)
            except ValueError:
                action = None
        error = "Send one JSON call with tool and arguments."
        if isinstance(action, dict) and set(action) == {"tool", "arguments"}:
            args = action["arguments"]
            if action["tool"] == "submit" and args == {}:
                self.status = "submitted"
                error = None
            elif action["tool"] == "write_section" and isinstance(args, dict):
                key, fields = args.get("section"), args.get("fields")
                error = "Supply one catalog ID and a fields object with its listed string fields."
                if (set(args) == {"section", "fields"} and isinstance(key, str) and key in FIELDS
                        and isinstance(fields, dict) and set(fields) == set(FIELDS[key])
                        and all(isinstance(value, str) for value in fields.values())):
                    self.draft.append({"section": key, "fields": fields.copy()})
                    error = None
        if self.calls == BUDGET and self.status == "open":
            self.status = "exhausted"
        event = dict(ok=error is None, draft=list(self.draft), status=self.status, calls_left=BUDGET-self.calls)
        if error:
            event["error"] = error
        return event

    def render(self):
        if self.status != "submitted":
            return None
        return "\n\n".join(TEMPLATES[row["section"]][1].format(**row["fields"]) for row in self.draft)


def step_reward(action, event, target):
    if not event["ok"] or action["tool"] != "write_section":
        return 0
    key = action["arguments"]["section"]
    draft = event["draft"]
    first_write = all(row["section"] != key for row in draft[:-1])
    return int(first_write and key in target and draft[-1]["fields"] == target[key])


def grade(letter, expected):
    ids = [row["section"] for row in letter.draft]
    duplicates = sorted({key for key in ids if ids.count(key) > 1})
    extra = sorted(set(ids) - expected.keys())
    missing = sorted(expected.keys() - set(ids))
    wrong = sorted({row["section"] for row in letter.draft
                    if row["section"] in expected and row["fields"] != expected[row["section"]]})
    eligible = letter.status == "submitted" and not (duplicates or extra)
    selection_exact = eligible and not missing
    correct = len(expected) - len(missing) - len(wrong)
    return dict(selection_exact=selection_exact, task_success=selection_exact and not wrong,
                partial_score=correct / len(expected) if eligible else 0.0,
                missing=missing, extra=extra, duplicate=duplicates, wrong_fields_in=wrong)
