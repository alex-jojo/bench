"""Generate and verify public histories on twenty distinct training bookings."""
import json
from random import Random

from multi_select.structured_history import CHAT_FILE, structured_record, write_training

from .core import DEVICES, FIELDS, INSTANCES, VERSION, Room, data_for, grade, questions
from .core import step_reward as claim_training_reward
from .recover import FLAGS, PROFILES, booking_from_order, recover, recover_messages
from .transcript import CHAT_VERSION, HISTORY_VERSION, observation_message, opening_messages, transcript
from .venues import target_for


# A common set of successes uniquely identifies every two-attribute rule.
# Each successful list uses 3–6 distinct devices at every venue.
SUCCESSES = ("00111", "01011", "01101", "01110", "10010",
             "10100", "10101", "11000", "11010", "11101")
# Each failure has one deliberate error. Probe every conditional and never-on
# device when it should be off. On 11011 some venues require all six useful
# devices, so one extra light plus ready gives eight distinct calls.
FAILURES = {
    "00001": "e", "00011": "c", "00101": "x", "01010": "f", "01100": "y",
    "10011": "d", "10110": "x", "11011": "y", "11100": "b", "11110": "a",
}
HISTORY = "public/training/trajectories.jsonl"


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
        rid = f"R{len(records)+1:02d}"
        messages = opening_messages(instance, {"id": rid, "booking": booking, "initial_on": []})
        pending = target.copy()
        steps = []
        for action in actions:
            text = json.dumps(action, separators=(",", ":"))
            messages.append({"role": "assistant", "content": text})
            event = room.step(text)
            if room.status == "open":
                messages.append(observation_message(event))
            reward = claim_training_reward(action, event, pending)
            steps.append({"action": action, "observation": {**event, "reward": reward}})
        success = grade(room, target)["task_success"]
        assert success == (bits in SUCCESSES)
        records.append(transcript(rid, messages, steps, success))
    write_training((data_for(instance) / HISTORY).parent, instance, records)
    export_replays(instance)


def export_replays(instance):
    # Attach retrospective rewards to exported events after rendering the live conversation.
    from .run_pair import SETTINGS, apply_response
    training = data_for(instance) / "public/training"
    destination = training / "replays"
    destination.mkdir(exist_ok=True)
    outcomes = []
    for line in (training / CHAT_FILE).read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        rid = record["id"]
        conversation = record["messages"][:2]
        room = Room()
        rows = []
        for step in record["steps"]:
            request = {**SETTINGS, "model": "scripted-environment-replay", "messages": list(conversation),
                       "seed": 180000 + 100 * int(rid[1:]) + room.calls}
            message = dict(role="assistant", content=record["messages"][2 + 2 * room.calls]["content"], refusal=None, annotations=None,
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
            rows.append(json.dumps(dict(request=request, response=response, event=annotated, points=step["points"])))
        (destination / (rid + ".jsonl")).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
        outcomes.append(dict(id=rid, process_points=record["process_points"], task_success=record["task_success"]))
    summary = dict(venue=instance, version=VERSION, history_format=CHAT_VERSION,
                   source="scripted_environment_replay", episodes=outcomes)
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
    assert summary["history_format"] == CHAT_VERSION
    outcomes = summary["episodes"]
    histories = [json.loads(line) for line in (data_for(instance) / HISTORY).read_text(encoding="utf-8").splitlines()]
    chats = [json.loads(line) for line in (directory.parent / CHAT_FILE).read_bytes().splitlines()]
    assert histories == [structured_record(instance, chat) for chat in chats]
    assert recover_messages(histories) == recover_messages(chats) == rules
    training = {tuple(booking_from_order(h["initial"]["request"]).values()) for h in histories}
    assert len(histories) == len(training) == 20 and len(tests) == 12
    assert training.isdisjoint(tests) and training | tests == set(PROFILES)
    negatives = set()
    for row, history in zip(outcomes, chats, strict=True):
        assert row == {k: history[k] for k in ("id", "process_points", "task_success")}
        assert set(history) == {"id", "messages", "steps", "process_points", "task_success"}
        path = directory / (row["id"] + ".jsonl")
        steps = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        assert 4 <= len(steps) <= 8
        opening = steps[0]["request"]["messages"][1]["content"]
        case = {"id": row["id"], "booking": booking_from_order(opening), "initial_on": []}
        assert tuple(case["booking"][k] for k in FIELDS) not in tests
        conversation = opening_messages(instance, case)
        room = Room()
        target = target_for(case["booking"], instance)
        seen = set()
        points = 0
        for step, recorded in zip(steps, history["steps"], strict=True):
            assert step["request"]["messages"] == conversation
            text = step["response"]["choices"][0]["message"]["content"]
            action = recorded["action"]
            assert text == json.dumps(action, separators=(",", ":"))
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
            points += reward
            assert type(recorded["points"]) is int and recorded["points"] == step["points"] == points
        assert conversation == history["messages"]
        assert history["process_points"] == points
        assert room.status == "ready" and grade(room, target_for(case["booking"], instance))["task_success"] == row["task_success"]
        if not row["task_success"]:
            assert len(room.on ^ target) == 1
        turns += room.calls
    assert negatives == set("cdefxy")
    assert sum(r["outcome"]["task_success"] for r in histories) == 10
    lengths = [len(r["steps"]) for r in histories]
    return {"training_replays": len(outcomes), "successful": 10, "failed": 10, "training_turns": turns,
            "minimum_steps": min(lengths), "maximum_steps": max(lengths), "history_format": HISTORY_VERSION,
            "train_test_profile_overlap": 0, "train_test_booking_overlap": 0,
            "candidate_functions_per_device": 112, "uniquely_identified_device_rules": len(rules),
            "matching_candidates_per_device": {d: 1 for d in rules}}


if __name__ == "__main__":
    for instance in INSTANCES:
        build_history(instance)
        print(instance, json.dumps(verify_history(instance)))
