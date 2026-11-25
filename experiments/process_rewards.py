"""Replay and score held-out GB, MR and OL tool trajectories on the grader."""
import argparse
import json
from functools import partial
from pathlib import Path

from gift_box_env import core as gift
from meeting_room_env import core as room
from onboarding_letter_env import core as letter
from skill_experiments.model import save


def response_action(response):
    choice = response["choices"][0]
    text = choice["message"].get("content") or ""
    return text.rsplit("</think>", 1)[-1].strip(), choice["finish_reason"] == "stop"


def recorded_action(row):
    if "response" in row:
        final, usable = response_action(row["response"])
        return final if usable else None
    if "raw_response" in row:
        # The original GB completion runner required exactly one thinking delimiter.
        choice = row["raw_response"]["choices"][0]
        text = choice["text"]
        if choice["finish_reason"] == "stop" and text.count("</think>") == 1:
            return text.split("</think>", 1)[1].strip()
        return None
    return row["action"] if row.get("usable", True) else None


class ProcessScore:
    """Private per-episode credit. Model messages use the original event."""

    def __init__(self, family, case, target):
        self.points = 0
        self.reward_for = None
        if target is None:
            return
        self.maximum = len(target)
        if family == "GB":
            self.reward_for = partial(gift.step_reward, expected=target)
        elif family == "MR":
            pending = set(case["initial_on"]) ^ set(target)
            self.maximum = len(pending)
            self.reward_for = partial(room.step_reward, target=target, pending=pending)
        elif family == "OL":
            self.reward_for = partial(letter.step_reward, target=target)
        else:
            raise ValueError(f"Unsupported process reward family: {family}")

    @classmethod
    def for_case(cls, instance, case, data):
        key = data / "private/answers.json"
        target = json.loads(key.read_bytes())[case["id"]] if key.is_file() else None
        return cls(instance[:2], case, target)

    def annotate(self, row):
        if self.reward_for is None:
            return row
        event = row["event"]
        action = recorded_action(row)
        if event["ok"] and isinstance(action, str):
            action = json.loads(action)
        reward = self.reward_for(action, event)
        self.points += reward
        scores = {"reward": reward, "points": self.points}
        for key, value in scores.items():
            if key in row and (type(row[key]) is not int or row[key] != value):
                raise ValueError(f"Recorded {key} differs from the replay")
        return {**row, **scores}

    def summary(self):
        if self.reward_for is None:
            return {"process_scoring": "pending_answer_key"}
        return {"process_points": self.points, "max_process_points": self.maximum,
                "process_rate": self.points / self.maximum if self.maximum else None}


def save_jsonl(path, rows):
    save(path, "".join(json.dumps(row) + "\n" for row in rows))


def score_archive(instance, case, data, path):
    scorer = ProcessScore.for_case(instance, case, data)
    if scorer.reward_for is None:
        return scorer.summary()
    family = instance[:2]
    if family == "MR":
        session = room.Room(case["initial_on"])
    elif family == "GB":
        session = gift.Box()
    else:
        session = letter.Letter()
    lines = path.suffix == ".jsonl"
    raw = path.read_bytes()
    rows = [json.loads(line) for line in raw.splitlines()] if lines else json.loads(raw)
    annotated = []
    for turn, row in enumerate(rows, 1):
        event = session.step(recorded_action(row))
        # Older GB episodes reported the generic parse error for a rejected batch.
        if family == "GB" and event.get("error") == gift.BATCH_ERROR and row["event"].get("error") == gift.INVALID_ACTION:
            event["error"] = gift.INVALID_ACTION
        if event != row["event"]:
            raise ValueError(f"Recorded observation differs at turn {turn}")
        annotated.append(scorer.annotate(row))
    if session.status == "open":
        raise ValueError("The trajectory ends before the episode is complete")
    if rows != annotated:
        if lines:
            save_jsonl(path, annotated)
        else:
            save(path, annotated)
    return scorer.summary()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance", choices=[f"{f}{i:02d}" for f in ("GB", "MR", "OL") for i in range(1, 13)])
    parser.add_argument("case", choices=[f"Q{i:02d}" for i in range(1, 13)])
    parser.add_argument("trajectory", type=Path, help="A completed episode.json or paired-run case JSONL")
    args = parser.parse_args()
    names = {"GB": "gift_box_env", "MR": "meeting_room_env", "OL": "onboarding_letter_env"}
    data = Path(__file__).resolve().parents[1] / names[args.instance[:2]] / "data" / args.instance
    cases = (json.loads(line) for line in (data / "public/test/questions.jsonl").read_bytes().splitlines())
    case = next(row for row in cases if row["id"] == args.case)
    result = score_archive(args.instance, case, data, args.trajectory)
    if "process_points" not in result:
        parser.error(f"Missing private answer key in {data}")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
