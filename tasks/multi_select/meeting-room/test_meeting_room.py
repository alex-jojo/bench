"""Offline protocol and fixture regression tests."""
import json
import unittest

from meeting_room_env.core import INSTANCES, Room, grade, initial_observation, questions, step_reward
from meeting_room_env.prompts import histories, opening
from meeting_room_env.transcript import RESULT_HEADING, experience, outcome
from meeting_room_env.selection import required_ids, score
from meeting_room_env.verify import verify_suite


def enable(device):
    return {"tool": "enable_device", "arguments": {"device": device}}


READY = {"tool": "ready", "arguments": {}}


class MeetingRoomTests(unittest.TestCase):
    def test_suite(self):
        summary = verify_suite()
        self.assertEqual(summary["training_replays"], 240)
        self.assertEqual(summary["reference_passes"], 144)
        self.assertEqual(summary["terminal_configurations_checked"], 36864)
        self.assertEqual(summary["uniquely_identified_device_rules"], 96)

    def test_fresh_room_and_rejected_input(self):
        room = Room()
        self.assertEqual(room.on, set())
        self.assertFalse(room.step('{"tool":"enable_device","arguments":{"device":"a"}}}')["ok"])
        self.assertFalse(room.step(enable("z"))["ok"])
        self.assertEqual(room.calls, 2)
        self.assertEqual(room.on, set())
        with self.assertRaises(ValueError):
            initial_observation({"initial_on": ["a"]}, "MR01")

    def test_observation_and_credit(self):
        room = Room()
        pending = {"a", "b"}
        for action, expected in [(enable("a"), 1), (enable("a"), 0), (enable("x"), 0),
                                 (enable("b"), 1), (READY, 0)]:
            event = room.step(action)
            self.assertNotIn("reward", event)
            self.assertEqual(step_reward(action, event, pending), expected)
        result = grade(room, {"a", "b"})
        self.assertFalse(result["task_success"])
        self.assertEqual(result["partial_score"], 0)
        self.assertEqual(result["extra"], ["x"])
        with self.assertRaises(RuntimeError):
            room.step(READY)

    def test_confirmation_required(self):
        room = Room()
        for _ in range(11):
            room.step(enable("a"))
        room.step(enable("b"))
        self.assertEqual(room.status, "exhausted")
        self.assertFalse(grade(room, {"a", "b"})["task_success"])

    def test_prompt_conditions(self):
        for protocol in ("interactive", "selection"):
            for instance in INSTANCES:
                self.assertEqual(len(histories(instance)), 20)
                for case in questions(instance):
                    args = (instance, case["id"])
                    direct = opening(*args, protocol=protocol)
                    given = opening(*args, "given_rules", protocol=protocol)
                    self.assertEqual(direct[0], given[0])
                    self.assertNotIn("Complete operating policy", str(direct))
                    self.assertTrue(given[1]["content"].startswith(
                        direct[1]["content"] + "\n\n### Reference material (rules)\n\nComplete operating policy for " + instance))
                    self.assertEqual("enable_device" in direct[1]["content"], protocol == "interactive")
            messages = opening("MR01", "Q01", "direct20", protocol=protocol)
            rows = histories("MR01")
            if protocol == "interactive":
                offset = 1
                for row in rows:
                    self.assertEqual(row["messages"][0], messages[0])
                    end = offset + len(row["messages"]) - 1
                    self.assertEqual(messages[offset:end], row["messages"][1:])
                    self.assertEqual(json.loads(messages[end]["content"].removeprefix(RESULT_HEADING)), outcome(row))
                    offset = end + 1
                self.assertEqual(messages[offset:], opening("MR01", "Q01")[1:])
            else:
                evidence = messages[1]["content"].split("### Reference material (experiences)\n\n")[1]
                self.assertEqual(list(map(json.loads, evidence.splitlines())), [experience(r) for r in rows])
            skill = opening("MR01", "Q01", "skill", protocol=protocol, skill="Example")
            self.assertTrue(skill[1]["content"].endswith("### Reference material (skill)\n\nExample"))
            with self.assertRaises(ValueError):
                opening("MR01", "Q01", "skill", protocol=protocol)

    def test_selection(self):
        for instance in INSTANCES:
            for case in questions(instance):
                args = instance, case["id"]
                answer = sorted(required_ids(*args), reverse=True)
                self.assertTrue(score(*args, json.dumps({"selected": answer}))["exact"])
        for text in ('{"selected":["a","b","b"]}', '{"selected":["A","b"]}', '{}',
                     '{"selected":[],"selected":["a","b"]}', '[]', 'not json'):
            self.assertIsNotNone(score("MR01", "Q01", text)["format_error"])


if __name__ == "__main__":
    unittest.main()
