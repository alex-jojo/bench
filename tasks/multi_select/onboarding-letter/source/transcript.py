"""The expanded OL interface shared by live calls and scripted demonstrations."""
import json

from multi_select.scenarios import table
from .core import BUDGET, FIELDS, ROOT, TEMPLATES


HISTORY_VERSION = "ol_structured_history_v1"
CHAT_VERSION = "ol_chat_history_v1"
SYSTEM = (ROOT.parents[3] / "experiments/four_systems/ol_v1_id_only.txt").read_text(encoding="utf-8").strip()


def _fields(reference, key):
    return {name: reference[name] for name in FIELDS[key]}


# Preserve the original work-order language.
def onboarding_details(flags):
    move = "They're moving from another city" if flags["cross_city_move"] else "They're staying in the same city"
    support = "have requested relocation support" if flags["support_requested"] else "haven't requested relocation support"
    remote = "usually work remotely" if flags["normally_remote"] else "usually work on site"
    equipment = "we'll issue company equipment" if flags["company_equipment"] else "we won't issue company equipment"
    training = "They'll attend cohort training." if flags["cohort_training"] else "They won't be attending cohort training."
    return f"{move} and {support}. They'll {remote} and {equipment}. {training}"


def first_user(company, q):
    reference = q["reference"]
    templates = []
    for key, (title, _) in TEMPLATES.items():
        values = " · ".join(f"{field} = {value}" for field, value in _fields(reference, key).items())
        templates.append((key, title, values))
    return dict(role="user", content="\n\n".join((
        f"# People Operations · Welcome letter request {q['id']}",
        f"Please prepare the welcome letter for our new {reference['position']}, who starts on "
        f"{reference['start_date']}. " + onboarding_details(q["flags"]),
        f"The draft is empty. Use company {company}'s policy to decide which sections belong in "
        "the letter. The mail-merge sheet has an entry for every available template. For each section you "
        "use, the system copies its field names and values automatically.",
        table(("Section ID", "Template", "Mail-merge fields and values"), templates),
        "Use add_section to append each required section once. When the letter is complete, file it with "
        "submit. You have 12 calls, including submission.",
    )))


def observation_message(reference, event):
    """Expand a draft only on the model-facing side of the interface."""
    draft = [dict(section=k, fields=_fields(reference, k)) for k in event["draft"]]
    return "Observation\n" + json.dumps({**event, "draft": draft})


def replay_events(record):
    """Reconstruct evaluator events from the submitted chat and retrospective labels."""
    messages = record["messages"]
    draft_events = [json.loads(m["content"].removeprefix("Observation\n")) for m in messages[2::2]]
    steps = []
    for msg, event, score in zip(messages[1::2], [*draft_events, record["terminal_event"]],
                                 record["step_scores"], strict=True):
        draft = [v["section"] if isinstance(v, dict) else v for v in event["draft"]]
        steps.append({"action": json.loads(msg["content"]),
                      "observation": {**event, "draft": draft, "reward": score["reward"]},
                      "points": score["points"]})
    return {"work_order": {"text": messages[0]["content"]},
            "initial": {"draft": [], "status": "open", "calls_left": BUDGET},
            "steps": steps, "final_draft": steps[-1]["observation"]["draft"],
            "task_success": record["task_success"]}
