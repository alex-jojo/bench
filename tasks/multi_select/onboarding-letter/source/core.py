"""Section selection, immutable document templates and terminal scoring."""
import json
from pathlib import Path
from string import Formatter

from skill_experiments.execution_reference import with_reference


ROOT = Path(__file__).resolve().parent
COMPANIES = tuple(f"OL{i:02d}" for i in range(1, 13))
DATA = ROOT / "data" / "OL01"
BUDGET = 12
OBSERVED_DRAFT_PROMPT = "ol-observed-draft-next-action-v1"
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
CATALOG = {key: {"title": title} for key, (title, _) in TEMPLATES.items()}


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def data_for(company):
    if company not in COMPANIES:
        raise ValueError(f"Unknown company: {company}")
    return DATA.parent / company


def public_order(case):
    """Mail-merge values are used by the renderer only."""
    return {"id": case["id"], "flags": case["flags"].copy()}


def initial_observation(case, company):
    return dict(company=company, work_order=public_order(case), catalog=CATALOG, draft=[], calls_left=BUDGET)


def public_history(row):
    """Expose the reset state and every observed draft for step-level replay."""
    return {**row, "initial": {"draft": [], "status": "open", "calls_left": BUDGET},
            "final_draft": row["steps"][-1]["observation"]["draft"]}


def with_next_action(content, draft, calls_left):
    """Use only the visible draft and budget, never the company's answer key."""
    if calls_left == 1:
        action = "One call remains. Send submit now."
    else:
        action = ("If a required ID is missing, call add_section with one missing ID. "
                  "Skip IDs already in the draft. If the selection is complete, call submit.")
    return f"{content}\n\nCurrent draft: {json.dumps(draft)}\n{action} Return one JSON call."


def messages(case, condition, company="OL01"):
    from multi_select.scenarios import fact_definitions, letter_task
    from skill_experiments.history_rewards import ol_history_guide
    data = data_for(company)
    parts = [(ROOT / "interface.txt").read_text(encoding="utf-8").strip(), fact_definitions(company)]
    if condition not in ("direct", "given_rules"):
        raise ValueError(condition)
    parts.append(ol_history_guide(company))
    parts.append((ROOT / "single_step.txt").read_text(encoding="utf-8").strip())
    state = initial_observation(case, company)
    initial = letter_task(state)
    if condition == "given_rules":
        initial = with_reference(initial, "rules", (data / "private/policy.txt").read_text(encoding="utf-8").strip())
    return [{"role": "system", "content": "\n\n".join(parts)},
            {"role": "user", "content": with_next_action(initial, state["draft"], state["calls_left"])}]


class Letter:
    def __init__(self, case=None):
        # Public histories without a reference sheet can replay the ID-only state.
        self._reference = case.get("reference") if case is not None else None
        self._document = None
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
                if self._reference is not None:
                    self._document = "\n\n".join(TEMPLATES[key][1].format_map(self._reference)
                                                  for key in self.draft)
                self.status = "submitted"
                error = None
            elif action["tool"] == "add_section" and isinstance(args, dict):
                key = args.get("section")
                if set(args) == {"section"} and isinstance(key, str) and key in CATALOG:
                    self.draft.append(key)
                    error = None
                else:
                    error = "Supply exactly one section ID from the catalog."
            else:
                error = "Use add_section with a section ID or submit with empty arguments."
        if self.calls == BUDGET and self.status == "open":
            self.status = "exhausted"
        event = dict(ok=error is None, draft=list(self.draft), status=self.status, calls_left=BUDGET-self.calls)
        if error:
            event["error"] = error
        return event

    def render(self):
        """Return the completed document for sessions with a reference sheet."""
        return self._document


def step_reward(action, event, target):
    if not event["ok"] or action["tool"] != "add_section":
        return 0
    key = action["arguments"]["section"]
    return int(key in target and event["draft"].count(key) == 1)


def grade(letter, expected):
    ids = letter.draft
    target = set(expected)
    duplicates = sorted({key for key in ids if ids.count(key) > 1})
    extra = sorted(set(ids) - target)
    missing = sorted(target - set(ids))
    eligible = letter.status == "submitted" and not (duplicates or extra)
    selection_exact = eligible and not missing
    return dict(selection_exact=selection_exact, task_success=selection_exact,
                partial_score=len(ids) / len(target) if eligible else 0.0,
                missing=missing, extra=extra, duplicate=duplicates)
