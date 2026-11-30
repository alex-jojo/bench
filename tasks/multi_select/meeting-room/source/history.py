"""Generate and verify public histories on twenty distinct training bookings."""
import json
from random import Random

from .core import DEVICES, FIELDS, INSTANCES, ROOT, Room, data_for, grade, initial_observation, questions
from .core import step_reward as claim_training_reward
from .recover import FLAGS, PROFILES, recover
from .venues import target_for


TRAINING = (
    ("00001", "abdx", "a"), ("00111", "efy", "e"), ("01011", "abc", "x"),
    ("01110", "def", "y"), ("10010", "bdx", "e"), ("10100", "acfy", "c"),
    ("10101", "ady", "b"), ("11000", "dfx", "f"), ("11010", "abce", "d"),
    ("11101", "bdfxy", "x"),
)
HISTORY = "public/training/trajectories.jsonl"
LEGACY_PREFIX = "Prepare this room for the booked meeting.\n"


def replay_messages(record, instance, prefix=""):
    """Reconstruct the original structured training interface for replay."""
    system = "\n\n".join((ROOT / name).read_text(encoding="utf-8").strip()
                         for name in ("interface.txt", "single_step.txt"))
    return [{"role": "system", "content": system},
            {"role": "user", "content": prefix + json.dumps(initial_observation(record, instance))}]


def build_history(instance="MR01"):
    records = []
    successful = {flags for flags, _, _ in TRAINING}
    held_out = {"".join(str(int(q["booking"][k])) for k in FIELDS) for q in questions(instance)}
    available = sorted({f"{n:05b}" for n in range(32)} - held_out - successful)
    rng = Random(17000 + int(instance[2:]))
    failed = rng.sample(available, 10)
    for i, (flags, initial, flipped) in enumerate(TRAINING):
        pair = [(flags, True), (failed[i], False)]
        for bits, success in (reversed(pair) if i % 2 else pair):
            booking = dict(zip(FIELDS, (digit == "1" for digit in bits), strict=True))
            target = target_for(booking, instance)
            objective = target if success else target ^ {flipped}
            switches = set(initial)
            # Keep all calls meaningful: each setting changes a different switch.
            for device in sorted(DEVICES):
                if len(switches ^ objective) >= 3:
                    break
                if (device in switches) == (device in objective):
                    switches.symmetric_difference_update({device})
            if len(switches ^ objective) == 8:
                switches.symmetric_difference_update({flipped})
            room = Room(switches)
            actions = [{"tool": "set_device", "arguments": {"device": d, "on": d in objective}}
                       for d in sorted(switches ^ objective)]
            actions.append({"tool": "ready", "arguments": {}})
            pending = switches ^ target
            steps = []
            for action in actions:
                event = room.step(action)
                reward = claim_training_reward(action, event, target, pending)
                steps.append({"action": action, "observation": {**event, "reward": reward}})
            records.append({"id": f"R{len(records)+1:02d}", "booking": booking, "initial_on": sorted(switches),
                            "steps": steps, "task_success": grade(room, target)["task_success"]})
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
            annotated = {**event, "reward": step["observation"]["reward"]}
            assert annotated == step["observation"]
            rows.append(json.dumps(dict(request=request, response=response, event=annotated)))
        (destination / (rid + ".jsonl")).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
        outcomes.append(dict(id=rid, task_success=record["task_success"]))
    summary = dict(venue=instance, source="scripted_environment_replay", episodes=outcomes)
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
    outcomes = json.loads((directory / "RESULTS.json").read_text(encoding="utf-8"))["episodes"]
    histories = [json.loads(line) for line in (data_for(instance) / HISTORY).read_text(encoding="utf-8").splitlines()]
    for row, history in zip(outcomes, histories, strict=True):
        assert row == {"id": history["id"], "task_success": history["task_success"]}
        path = directory / (row["id"] + ".jsonl")
        steps = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        assert 4 <= len(steps) <= 8
        opening = steps[0]["request"]["messages"][1]["content"]
        # Older frozen replays introduced the same JSON observation with this sentence.
        initial = json.loads(opening.removeprefix(LEGACY_PREFIX))
        case = {"booking": initial["booking"], "initial_on": initial["on"]}
        assert case == {key: history[key] for key in case}
        assert tuple(case["booking"][k] for k in FIELDS) not in tests
        conversation = replay_messages(history, instance, LEGACY_PREFIX if opening.startswith(LEGACY_PREFIX) else "")
        room = Room(case["initial_on"])
        target = target_for(case["booking"], instance)
        corrected = set()
        for step, recorded in zip(steps, history["steps"], strict=True):
            assert step["request"]["messages"] == conversation
            action = json.loads(step["response"]["choices"][0]["message"]["content"])
            assert action == recorded["action"]
            before = room.on.copy()
            live = apply_response(room, conversation, step["response"])
            assert "reward" not in live
            improved = ((before ^ target) - (room.on ^ target)) & (set(case["initial_on"]) ^ target)
            reward = int(bool(improved - corrected))
            corrected.update(improved)
            assert type(recorded["observation"]["reward"]) is int and type(step["event"]["reward"]) is int
            assert recorded["observation"] == step["event"] == {**live, "reward": reward}
        assert room.status == "ready" and grade(room, target_for(case["booking"], instance))["task_success"] == row["task_success"]
        if not row["task_success"]:
            assert len(room.on ^ target) == 1
        turns += room.calls
    return {"training_replays": len(outcomes), "successful": 10, "failed": 10, "training_turns": turns,
            "train_test_profile_overlap": 0, "train_test_booking_overlap": 0,
            "candidate_functions_per_device": 112, "uniquely_identified_device_rules": len(rules),
            "matching_candidates_per_device": {d: 1 for d in rules}}


if __name__ == "__main__":
    for instance in INSTANCES:
        build_history(instance)
        print(instance, json.dumps(verify_history(instance)))
