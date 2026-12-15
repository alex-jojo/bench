"""Cross-check the twelve fixtures, submissions and all reachable terminal configurations."""
import json

from multi_select.scenarios import OPTION_GUIDANCE

from .scenarios import fact_definitions
from .core import BUDGET, DEVICES, FIELDS, INSTANCES, ROOT, Room, data_for, grade, messages, questions
from .history import verify_history
from .venues import POLICIES, policy_text, target_for


def ready(room):
    return room.step({"tool": "ready", "arguments": {}})


def enable(room, device):
    return room.step({"tool": "enable_device", "arguments": {"device": device}})


def verify(instance="MR01"):
    cases = questions(instance)
    data = data_for(instance)
    answers = json.loads((data / "private/answers.json").read_text())
    policy = (data / "private/policy.txt").read_text(encoding="utf-8")
    assert policy == policy_text(instance)
    protocol = (ROOT / "single_step.txt").read_text(encoding="utf-8").strip()
    interface = (ROOT / "interface.txt").read_text(encoding="utf-8").strip()
    assert [c["id"] for c in cases] == list(answers) == [f"Q{i:02d}" for i in range(1, 13)]
    assert len({tuple(c["booking"].values()) for c in cases}) == 12
    for case in cases:
        assert set(case) == {"id", "booking", "initial_on"}
        assert tuple(case["booking"]) == FIELDS and all(type(v) is bool for v in case["booking"].values())
        assert case["initial_on"] == []
        target = target_for(case["booking"], instance)
        assert sorted(target) == answers[case["id"]]
        direct, given = (messages(case, c, instance) for c in ("direct", "given_rules"))
        assert direct[0]["content"] == "\n\n".join((interface, fact_definitions(instance),
                                                   "### Policy", OPTION_GUIDANCE, protocol))
        assert given[0] == direct[0]
        observation = direct[1]["content"]
        assert given[1]["content"] == observation + "\n\n### Reference material (rules)\n\n" + policy.strip()
        for key, device in DEVICES.items():
            assert f"| {key} | {device} |" in observation
        assert "All devices are off" in observation and "enable_device" in observation
        for mask in range(256):
            state = {d for i, d in enumerate(DEVICES) if mask & (1 << i)}
            room = Room()
            for d in sorted(state):
                assert enable(room, d)["ok"]
            assert room.on == state and grade(room, target)["partial_score"] == 0
            assert ready(room)["ok"]
            result = grade(room, target)
            assert result["task_success"] == (state == target)
            assert result["partial_score"] == (len(state) / len(target) if state <= target else 0)
        room = Room()
        for _ in range(BUDGET):
            assert not room.step('{"tool":"ready","arguments":{}} {}')["ok"]
        assert room.status == "exhausted" and grade(room, target)["partial_score"] == 0
        room = Room()
        for d in sorted(target):
            assert enable(room, d)["ok"]
        while room.calls < BUDGET - 1:
            assert enable(room, "a")["ok"]
        assert ready(room)["status"] == "ready" and grade(room, target)["task_success"]
    return {"instance": instance, "cases": 12, "verified_terminal_configurations": 3072, "reference_passes": 12,
            "all_off_starts": len(cases),
            "distinct_booking_profiles": len({tuple(c["booking"].values()) for c in cases}),
            "only_prompt_difference": "complete venue policy"}


def verify_suite():
    # These oracle examples are independent of the rule evaluator and the fixture builder.
    witnesses = (("Q07", "abe", "ab"), ("Q02", "abc", "ab"), ("Q03", "abc", "abcf"),
                 ("Q07", "abe", "abde"), ("Q04", "abcdf", "abdf"), ("Q04", "abcdf", "abcd"))
    if not __debug__:
        raise RuntimeError("Verification requires Python assertions. Run without -O.")
    venues = []
    signatures = set()
    pairs = []
    assert tuple(POLICIES) == INSTANCES
    public = {v: questions(v) for v in INSTANCES}
    keys = {v: json.loads((data_for(v) / "private/answers.json").read_text()) for v in INSTANCES}
    for instance in INSTANCES:
        venues.append({**verify(instance), **verify_history(instance)})
        assert public[instance] == public["MR01"]
        signatures.add(tuple(tuple(v) for v in keys[instance].values()))
    assert len(signatures) == len(INSTANCES)
    for a, b, (qid, first, second) in zip(INSTANCES[::2], INSTANCES[1::2], witnesses, strict=True):
        assert public[a] == public[b]
        (device,) = [d for d, ra, rb in zip("cdef", POLICIES[a], POLICIES[b]) if ra != rb]
        diff = [k for k in keys[a] if keys[a][k] != keys[b][k]]
        assert qid in diff and keys[a][qid] == list(first) and keys[b][qid] == list(second)
        assert all(set(keys[a][k]) ^ set(keys[b][k]) == {device} for k in diff)
        pairs.append({"venues": [a, b], "device": device, "different_answers": diff,
                      "witness": {"case": qid, a: first, b: second}})
    lengths = {len(json.loads(line)["steps"]) for instance in INSTANCES
               for line in (data_for(instance) / "public/training/trajectories.jsonl").read_bytes().splitlines()}
    assert lengths == set(range(4, 9))
    return {"training_replays": sum(v["training_replays"] for v in venues),
            "training_turns": sum(v["training_turns"] for v in venues),
            "training_step_counts": sorted(lengths),
            "reference_passes": sum(v["reference_passes"] for v in venues),
            "terminal_configurations_checked": sum(v["verified_terminal_configurations"] for v in venues),
            "uniquely_identified_device_rules": sum(v["uniquely_identified_device_rules"] for v in venues),
            "distinct_test_answer_patterns": len(signatures), "pairs": pairs, "venues": venues}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
