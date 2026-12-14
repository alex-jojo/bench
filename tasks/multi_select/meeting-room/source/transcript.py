"""Use the live MR conversation for demonstrations and keep labels retrospective."""
import json

from multi_select.chat_history import (RESULT_HEADING, demonstrations, experience, outcome,
                                       recorded_messages, transcript)
from .core import ROOT, initial_observation
from .scenarios import room_task


HISTORY_VERSION = "mr_structured_history_v1"
CHAT_VERSION = "mr_chat_history_v1"


def opening_messages(instance, case):
    return [{"role": "system", "content": (ROOT / "interactive.txt").read_text(encoding="utf-8").strip()},
            {"role": "user", "content": room_task(case["id"], initial_observation(case, instance))}]


def observation_message(event):
    return {"role": "user", "content": "Observation\n" + json.dumps(event)}


def replay_events(record):
    """Index public evidence for action-based clients, without looking up a policy."""
    messages = record["messages"]
    actions = messages[1::2]
    observations = [json.loads(m["content"].removeprefix("Observation\n")) for m in messages[2::2]]
    observations.append(record["terminal_event"])
    steps = [{"action": json.loads(action["content"]), "observation": {**event, "reward": score["reward"]}}
             for action, event, score in zip(actions, observations, record["step_scores"], strict=True)]
    return {"booking": messages[0]["content"], "initial_on": [], "steps": steps,
            "task_success": record["task_success"]}
