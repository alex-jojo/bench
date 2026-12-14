"""Use the live MR conversation for demonstrations and keep labels retrospective."""
import json

from .core import ROOT, initial_observation
from .scenarios import room_task


HISTORY_VERSION = "mr_chat_history_v1"
RESULT_HEADING = "Historical result (step_scores in action order)\n"


def opening_messages(instance, case):
    return [{"role": "system", "content": (ROOT / "interactive.txt").read_text(encoding="utf-8").strip()},
            {"role": "user", "content": room_task(case["id"], initial_observation(case, instance))}]


def observation_message(event):
    return {"role": "user", "content": "Observation\n" + json.dumps(event)}


def transcript(ident, messages, steps, success):
    """End at the last assistant call. No further request sees the terminal event."""
    points = 0
    for step in steps:
        points += step["observation"]["reward"]
        step["points"] = points
    return {"id": ident, "messages": messages, "steps": steps,
            "process_points": points, "task_success": success}


def outcome(row):
    """Only the scores and terminal event need to accompany the conversation."""
    scores = [{"reward": s["observation"]["reward"], "points": s["points"]} for s in row["steps"]]
    terminal = {k: v for k, v in row["steps"][-1]["observation"].items() if k != "reward"}
    return {"id": row["id"], "terminal_event": terminal, "step_scores": scores,
            "process_points": row["process_points"], "task_success": row["task_success"]}


def experience(row):
    """Embed a chat in a learner's evidence without repeating the executor instructions."""
    return {"messages": row["messages"][1:], **outcome(row)}


def recorded_messages(rows):
    """The label for a booking is visible only after its final assistant action."""
    for row in rows:
        yield from row["messages"][1:]
        scores = json.dumps(outcome(row), ensure_ascii=False, separators=(",", ":"))
        yield {"role": "user", "content": RESULT_HEADING + scores}


def demonstrations(system, current, rows):
    """Share one system message, replay the 20 completed bookings, then start a fresh one."""
    if len(rows) != 20:
        raise ValueError("Twenty public training trajectories are required")
    return [system, *recorded_messages(rows), current]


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
