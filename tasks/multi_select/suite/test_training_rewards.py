"""Historical step credit and live feedback use separate interfaces."""
import unittest

from gift_box_env.build import training_reward as packing_reward
from gift_box_env.core import Box
from meeting_room_env.core import Room
from meeting_room_env.history import claim_training_reward
from onboarding_letter_env.core import Letter
from onboarding_letter_env.fixtures import training_reward as writing_reward


class TrainingRewardTests(unittest.TestCase):
    def check_steps(self, session, scorer, script):
        for tool, args, expected in script:
            with self.subTest(tool=tool, args=args):
                action = {"tool": tool, "arguments": args}
                live = session.step(action)
                self.assertNotIn("reward", live)
                value = scorer(action, live)
                self.assertIs(type(value), int)
                self.assertEqual(value, expected)
                self.assertNotIn("reward", live)

    def test_first_required_unit(self):
        self.check_steps(Box(), lambda a, e: packing_reward(a, e, {"a"}), [
            ("pack", {"item": "unknown"}, 0), ("pack", {"item": "x"}, 0),
            ("pack", {"item": "a"}, 1), ("pack", {"item": "a"}, 0), ("seal", {}, 0),
        ])

    def test_enable_only_from_empty_room(self):
        pending = {"a", "b"}
        session = Room()
        self.assertEqual(session.on, set())
        self.check_steps(session, lambda a, e: claim_training_reward(a, e, pending), [
            ("enable_device", {"device": "a", "on": True}, 0),
            ("enable_device", {"device": ["a"]}, 0),
            ("enable_device", {"device": "unknown"}, 0),
            ("enable_device", {"device": "x"}, 0),
            ("enable_device", {"device": "a"}, 1),
            ("enable_device", {"device": "a"}, 0),
            ("set_device", {"device": "a", "on": False}, 0),
            ("enable_device", {"device": "b"}, 1),
            ("ready", {}, 0),
        ])
        self.assertEqual(session.on, {"a", "b", "x"})
        self.assertEqual(pending, set())
        from meeting_room_env.core import grade
        self.assertFalse(grade(session, {"a", "b"})["task_success"])
        with self.assertRaises(RuntimeError):
            session.step({"tool": "ready", "arguments": {}})

    def test_first_append_with_matching_fields(self):
        appointment = {"position": "Clerk", "start_date": "2027-01-04"}
        contact = {"contact_name": "Pat", "contact_email": "pat@example.org"}
        target = {"a": appointment, "b": contact}
        self.check_steps(Letter(), lambda a, e: writing_reward(a, e, target), [
            ("write_section", {"section": "a", "fields": {}}, 0),
            ("write_section", {"section": "a", "fields": appointment}, 1),
            ("write_section", {"section": "a", "fields": appointment}, 0),
            ("write_section", {"section": "b", "fields": {**contact, "contact_name": "Taylor"}}, 0),
            ("write_section", {"section": "b", "fields": contact}, 0),
            ("write_section", {"section": "x", "fields": {"referral_code": "REF-1"}}, 0),
            ("submit", {}, 0),
        ])
