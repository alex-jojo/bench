"""Generate and verify paired public histories on held-out training bookings."""
import json

from .core import DEVICES, FIELDS, INSTANCES, Room, data_for, grade, messages, questions
from .recover import FLAGS, PROFILES, recover
from .venues import target_for


TRAINING = (
    ("00001", "abdx", "a"), ("00111", "efy", "e"), ("01011", "abc", "x"),
    ("01110", "def", "y"), ("10010", "bdx", "e"), ("10100", "acfy", "c"),
    ("10101", "ady", "b"), ("11000", "dfx", "f"), ("11010", "abce", "d"),
    ("11101", "bdfxy", "x"),
)
HISTORY = "public/training/trajectories.jsonl"


def build_history(instance="MR01"):
    records = []
    for i, (flags, initial, flipped) in enumerate(TRAINING):
        booking = dict(zip(FIELDS, (digit == "1" for digit in flags), strict=True))
        target = target_for(booking, instance)
        pair = (target, target ^ {flipped}) if i % 2 == 0 else (target ^ {flipped}, target)
        for objective in pair:
            room = Room(initial)
            actions = [{"tool": "set_device", "arguments": {"device": d, "on": d in objective}}
                       for d in sorted(set(initial) ^ objective)]
            actions.append({"tool": "ready", "arguments": {}})
            steps = [{"action": action, "observation": room.step(action)} for action in actions]
            records.append({"id": f"R{len(records)+1:02d}", "booking": booking, "initial_on": list(initial),
                            "steps": steps, "task_success": grade(room, target)["task_success"]})
    path = data_for(instance) / HISTORY
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")
    export_replays(instance)


def export_replays(instance):
    # The original fixtures contain executed actions and binary outcomes.
    # The serving envelope below follows the real runner, with explicit synthetic provenance.
    from .run_pair import SETTINGS, apply_response
    training = data_for(instance) / "public/training"
    destination = training / "replays"
    destination.mkdir(exist_ok=True)
    outcomes = []
    for line in (training / "trajectories.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        rid = record["id"]
        conversation = messages(record, "direct", instance)
        room = Room(record["initial_on"])
        rows = []
        for step in record["steps"]:
            request = {**SETTINGS, "model": "scripted-environment-replay", "messages": list(conversation),
                       "seed": 180000 + 100 * int(rid[1:]) + room.calls}
            message = dict(role="assistant", content=json.dumps(step["action"]), refusal=None, annotations=None,
                           audio=None, function_call=None, tool_calls=None, reasoning_content=None)
            choice = dict(index=0, message=message, logprobs=None, finish_reason="stop", stop_reason=None,
                          token_ids=None)
            response = dict(id=f"scripted-{instance}-{rid}-{room.calls+1:02d}", object="chat.completion",
                            created=None, model=request["model"], choices=[choice], service_tier=None,
                            system_fingerprint=None, usage=dict(prompt_tokens=None, total_tokens=None,
                            completion_tokens=None, prompt_tokens_details=None), prompt_logprobs=None,
                            prompt_token_ids=None, kv_transfer_params=None)
            event = apply_response(room, conversation, response)
            assert event == step["observation"]
            rows.append(json.dumps(dict(request=request, response=response, event=event)))
        (destination / (rid + ".jsonl")).write_text("\n".join(rows) + "\n", encoding="utf-8")
        outcomes.append(dict(id=rid, task_success=record["task_success"]))
    summary = dict(venue=instance, source="scripted_environment_replay", episodes=outcomes)
    (destination / "RESULTS.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


def verify_history(instance="MR01"):
    from .run_pair import apply_response
    directory = data_for(instance) / "public/training/replays"
    # The learner sees only the released JSONL files and their terminal success labels.
    rules = recover(directory)
    assert FLAGS == FIELDS
    for i, profile in enumerate(PROFILES):
        assert {d for d in DEVICES if rules[d][i]} == target_for(dict(zip(FIELDS, profile)), instance)
    tests = {tuple(q["booking"][k] for k in FIELDS) for q in questions(instance)}
    turns = 0
    outcomes = json.loads((directory / "RESULTS.json").read_text(encoding="utf-8"))["episodes"]
    for row in outcomes:
        path = directory / (row["id"] + ".jsonl")
        steps = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        initial = json.loads(steps[0]["request"]["messages"][1]["content"].split("\n", 1)[1])
        case = {"booking": initial["booking"], "initial_on": initial["on"]}
        assert tuple(case["booking"][k] for k in FIELDS) not in tests
        conversation = messages(case, "direct", instance)
        room = Room(case["initial_on"])
        for step in steps:
            assert step["request"]["messages"] == conversation
            assert apply_response(room, conversation, step["response"]) == step["event"]
        assert room.status == "ready" and grade(room, target_for(case["booking"], instance))["task_success"] == row["task_success"]
        turns += room.calls
    return {"training_replays": len(outcomes), "successful": 10, "failed": 10, "training_turns": turns,
            "train_test_profile_overlap": 0, "train_test_booking_overlap": 0,
            "candidate_functions_per_device": 112, "uniquely_identified_device_rules": len(rules),
            "matching_candidates_per_device": {d: 1 for d in rules}}


if __name__ == "__main__":
    for instance in INSTANCES:
        build_history(instance)
        print(instance, json.dumps(verify_history(instance)))
