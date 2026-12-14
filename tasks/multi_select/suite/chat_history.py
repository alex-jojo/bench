"""Public multi-select conversations with post-episode score annotations."""
import json

RESULT_HEADING = "Historical result (step_scores in action order)\n"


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
    """The label for an episode is visible only after its final assistant action."""
    for row in rows:
        yield from row["messages"][1:]
        scores = json.dumps(outcome(row), ensure_ascii=False, separators=(",", ":"))
        yield {"role": "user", "content": RESULT_HEADING + scores}


def demonstrations(system, current, rows):
    """Share one system message, replay the 20 completed episodes, then start a fresh one."""
    if len(rows) != 20:
        raise ValueError("Twenty public training trajectories are required")
    return [system, *recorded_messages(rows), current]
