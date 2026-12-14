"""Generate and verify public histories on twenty distinct training bookings."""
import json
from random import Random

from .core import DEVICES, FIELDS, INSTANCES, ROOT, VERSION, Room, data_for, grade, initial_observation, questions
from .core import step_reward as claim_training_reward
from .recover import FLAGS, PROFILES, recover
from .venues import target_for


# A common set of successes uniquely identifies every two-attribute rule.
# Each successful list uses 3–6 distinct devices at every venue.
SUCCESSES = ("00111", "01011", "01101", "01110", "10010",
             "10100", "10101", "11000", "11010", "11101")
# Each failure has one deliberate error. Probe every conditional and never-on
# device when it should be off. Also include omissions of required devices.
FAILURES = {
    "00001": "e", "00011": "c", "00101": "x", "01010": "f", "01100": "y",
    "10011": "d", "10110": "x", "11011": "a", "11100": "b", "11110": "y",
}
HISTORY = "public/training/trajectories.jsonl"


def replay_messages(record, instance):
    """Render the structured public opening for a scripted training replay."""
    system = "\n\n".join((ROOT / name).read_text(encoding="utf-8").strip()
                         for name in ("interface.txt", "single_step.txt"))
    return [{"role": "system", "content": system},
            {"role": "user", "content": json.dumps(initial_observation(record, instance))}]


def build_history(instance="MR01"):
    records = []
    rng = Random(17000 + int(instance[2:]))
    profiles = [*SUCCESSES, *FAILURES]
    rng.shuffle(profiles)
    for bits in profiles:
        booking = dict(zip(FIELDS, (digit == "1" for digit in bits), strict=True))
        target = target_for(booking, instance)
        selected = target.copy()
        if bits in FAILURES:
            selected.symmetric_difference_update({FAILURES[bits]})
        device_ids = sorted(selected)
        rng.shuffle(device_ids)
        actions = [{"tool": "enable_device", "arguments": {"device": d}} for d in device_ids]
        actions.append({"tool": "ready", "arguments": {}})
        assert 4 <= len(actions) <= 8
        room = Room()
        pending = target.copy()
        steps = []
        for action in actions:
            event = room.step(action)
            reward = claim_training_reward(action, event, pending)
            steps.append({"action": action, "observation": {**event, "reward": reward}})
        success = grade(room, target)["task_success"]
        assert success == (bits in SUCCESSES)
        records.append({"id": f"R{len(records)+1:02d}", "booking": booking, "initial_on": [],
                        "steps": steps, "task_success": success})
    path = data_for(instance) / HISTORY
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8", newline="\n")
    export_replays(instance)


def export_replays(instance):
    # Attach retrospective rewards to exported events after rendering the live conversation.
    from .run_pair import SETTINGS, apply_response
    training = data_for(instance) / "public/training"
    destination = training / "replays"
    destination.mkdir(exist_ok=True)
    outcomes = []
    for line in (training / "trajectories.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        rid = record["id"]
        conversation = replay_messages(record, instance)
        room = Room()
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
            annotated = {**event, "reward": step["observation"]["reward"]}
            assert annotated == step["observation"]
            rows.append(json.dumps(dict(request=request, response=response, event=annotated)))
        (destination / (rid + ".jsonl")).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
        outcomes.append(dict(id=rid, task_success=record["task_success"]))
    summary = dict(venue=instance, version=VERSION, source="scripted_environment_replay", episodes=outcomes)
    (destination / "RESULTS.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")


def verify_history(instance="MR01"):
    from .run_pair import apply_response
    directory = data_for(instance) / "public/training/replays"
    # Recovery uses only public files, including the terminal success labels.
    rules = recover(directory)
    assert FLAGS == FIELDS
    for i, profile in enumerate(PROFILES):
        assert {d for d in DEVICES if rules[d][i]} == target_for(dict(zip(FIELDS, profile)), instance)
    tests = {tuple(q["booking"][k] for k in FIELDS) for q in questions(instance)}
    turns = 0
    summary = json.loads((directory / "RESULTS.json").read_text(encoding="utf-8"))
    assert summary["version"] == VERSION and summary["venue"] == instance
    outcomes = summary["episodes"]
    histories = [json.loads(line) for line in (data_for(instance) / HISTORY).read_text(encoding="utf-8").splitlines()]
    training = {tuple(h["booking"][k] for k in FIELDS) for h in histories}
    assert len(histories) == len(training) == 20 and len(tests) == 12
    assert training.isdisjoint(tests) and training | tests == set(PROFILES)
    negatives = set()
    for row, history in zip(outcomes, histories, strict=True):
        assert row == {"id": history["id"], "task_success": history["task_success"]}
        path = directory / (row["id"] + ".jsonl")
        steps = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        assert 4 <= len(steps) <= 8
        opening = steps[0]["request"]["messages"][1]["content"]
        initial = json.loads(opening)
        assert initial["on"] == [] and initial["devices"] == DEVICES
        case = {"booking": initial["booking"], "initial_on": initial["on"]}
        assert case == {key: history[key] for key in case}
        assert tuple(case["booking"][k] for k in FIELDS) not in tests
        conversation = replay_messages(history, instance)
        room = Room()
        target = target_for(case["booking"], instance)
        seen = set()
        for step, recorded in zip(steps, history["steps"], strict=True):
            assert step["request"]["messages"] == conversation
            action = json.loads(step["response"]["choices"][0]["message"]["content"])
            assert action == recorded["action"]
            if action["tool"] == "enable_device":
                device = action["arguments"]["device"]
                assert device not in seen
                seen.add(device)
                reward = int(device in target)
                if not reward:
                    negatives.add(device)
            else:
                assert action == {"tool": "ready", "arguments": {}}
                reward = 0
            live = apply_response(room, conversation, step["response"])
            assert live["ok"] and "reward" not in live and live["on"] == sorted(seen)
            assert type(recorded["observation"]["reward"]) is int and type(step["event"]["reward"]) is int
            assert recorded["observation"] == step["event"] == {**live, "reward": reward}
        assert room.status == "ready" and grade(room, target_for(case["booking"], instance))["task_success"] == row["task_success"]
        if not row["task_success"]:
            assert len(room.on ^ target) == 1
        turns += room.calls
    assert negatives == set("cdefxy")
    assert sum(r["task_success"] for r in histories) == 10
    return {"training_replays": len(outcomes), "successful": 10, "failed": 10, "training_turns": turns,
            "train_test_profile_overlap": 0, "train_test_booking_overlap": 0,
            "candidate_functions_per_device": 112, "uniquely_identified_device_rules": len(rules),
            "matching_candidates_per_device": {d: 1 for d in rules}}


if __name__ == "__main__":
    for instance in INSTANCES:
        build_history(instance)
        print(instance, json.dumps(verify_history(instance)))
