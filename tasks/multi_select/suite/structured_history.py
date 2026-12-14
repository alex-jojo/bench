"""Compact MR and OL training records and their separate live replay archives."""
import json

from meeting_room_env.core import BUDGET as ROOM_BUDGET
from onboarding_letter_env.core import BUDGET as LETTER_BUDGET

CHAT_FILE = "chat_history_v1.jsonl"
TRAINING_FILE = "trajectories.jsonl"


def structured_record(instance, chat, *, source="synthetic_script_environment_replay"):
    """Keep the original English request, without duplicating shared instructions or catalogs."""
    opening = chat["messages"][1]["content"]
    paragraphs = opening.split("\n\n", 3)
    if len(paragraphs) < 3:
        raise ValueError(f"Missing work order in {instance}/{chat['id']}")
    if instance.startswith("MR") and paragraphs[1] == "From the organizer":
        request = paragraphs[2].removeprefix('"').removesuffix('"')
        state = {"on": [], "calls_left": ROOM_BUDGET}
    elif instance.startswith("OL"):
        # The expanded work order has one paragraph. The compact live view quotes the employee.
        if paragraphs[1] == "From the new employee":
            request = paragraphs[2].removeprefix('"').removesuffix('"').replace("\n", " ")
        elif paragraphs[1].startswith("Please prepare the welcome letter"):
            request = paragraphs[1]
        else:
            raise ValueError("Unrecognized onboarding request")
        state = {"draft": [], "calls_left": LETTER_BUDGET}
    else:
        raise ValueError("Expected a meeting booking or onboarding request")
    return {"id": chat["id"], "source": source,
            "initial": {"request": request, **state, "status": "open"},
            "steps": chat["steps"],
            "outcome": {"task_success": chat["task_success"], "process_points": chat["process_points"]}}


def write_training(directory, instance, chats):
    """Use one simulator run for both public views. Only trajectories.jsonl feeds learning."""
    chats = list(chats)
    records = [structured_record(instance, chat) for chat in chats]
    directory.mkdir(parents=True, exist_ok=True)
    for filename, rows in ((CHAT_FILE, chats), (TRAINING_FILE, records)):
        (directory / filename).write_text("".join(json.dumps(r) + "\n" for r in rows),
                                          encoding="utf-8", newline="\n")
