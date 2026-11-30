"""Public meeting-room execution protocol and offline terminal scoring."""
import json
from pathlib import Path

from skill_experiments.execution_reference import with_reference


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "MR01"
FIELDS = ("presentation", "remote_attendees", "training", "large_meeting", "breakout_groups")
DEVICES = dict(zip("abcdefxy", ("Main lighting", "Door occupancy sign", "Projector",
    "Video conferencing terminal", "Lectern amplification", "Shared whiteboard link",
    "Background music", "Decorative lights")))
BUDGET = 12
INSTANCES = tuple(f"MR{i:02d}" for i in range(1, 13))


def data_for(instance):
    if instance not in INSTANCES:
        raise ValueError(f"Unknown venue: {instance}")
    return DATA.parent / instance


def questions(instance="MR01"):
    path = data_for(instance) / "public/test/questions.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def initial_observation(case, instance):
    return {"venue": instance, "booking": case["booking"], "devices": DEVICES,
            "on": case["initial_on"], "calls_left": BUDGET}


def messages(case, condition, instance="MR01", *, single_step=True):
    from multi_select.scenarios import fact_definitions, room_task
    data = data_for(instance)
    system = (ROOT / "interface.txt").read_text(encoding="utf-8").strip()
    system += "\n\n" + fact_definitions(instance)
    if condition not in ("direct", "given_rules"):
        raise ValueError(condition)
    if single_step:
        system += "\n\n" + (ROOT / "single_step.txt").read_text(encoding="utf-8").strip()
    initial = room_task(case["id"], initial_observation(case, instance))
    if condition == "given_rules":
        initial = with_reference(initial, "rules", (data / "private/policy.txt").read_text(encoding="utf-8").strip())
    return [{"role": "system", "content": system},
            {"role": "user", "content": initial}]


class Room:
    def __init__(self, initial_on):
        if len(set(initial_on)) != len(initial_on) or set(initial_on) - DEVICES.keys():
            raise ValueError("Invalid initial device list.")
        self.on = set(initial_on)
        self.calls = 0
        self.status = "open"

    def step(self, action):
        if self.status != "open":
            raise RuntimeError("This session has ended.")
        self.calls += 1
        if isinstance(action, str):
            try:
                action = json.loads(action)
            except ValueError:
                action = None
        tool, args = None, None
        if isinstance(action, dict) and set(action) == {"tool", "arguments"}:
            tool, args = action["tool"], action["arguments"]
        valid = False
        if tool == "set_device" and isinstance(args, dict) and set(args) == {"device", "on"}:
            device = args["device"]
            if isinstance(device, str) and device in DEVICES and type(args["on"]) is bool:
                if args["on"]:
                    self.on.add(device)
                else:
                    self.on.discard(device)
                valid = True
        elif tool == "ready" and args == {}:
            self.status = "ready"
            valid = True
        if self.calls == BUDGET and self.status == "open":
            self.status = "exhausted"
        event = {"ok": valid, "on": sorted(self.on), "calls_left": BUDGET - self.calls,
                 "status": self.status}
        if not valid:
            event["error"] = "Invalid call. No device changed. Send exactly one valid JSON object."
        return event


def step_reward(action, event, target, pending):
    if not event["ok"] or action["tool"] != "set_device":
        return 0
    args = action["arguments"]
    device = args["device"]
    if device in pending and args["on"] == (device in target):
        pending.remove(device)
        return 1
    return 0


def grade(room, target):
    expected = set(target)
    extra = sorted(room.on - expected)
    missing = sorted(expected - room.on)
    eligible = room.status == "ready" and not extra
    return {"task_success": bool(eligible and not missing),
            "partial_score": len(room.on & expected) / len(expected) if eligible else 0.0,
            "missing": missing, "extra": extra}
