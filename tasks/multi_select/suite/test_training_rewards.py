"""Historical step credit and live feedback use separate interfaces."""
import unittest
from collections import Counter

from gift_box_env.build import training_reward as packing_reward
from gift_box_env.core import Box
from meeting_room_env.core import Room
from meeting_room_env.history import claim_training_reward
from onboarding_letter_env.core import Letter
from onboarding_letter_env.fixtures import training_reward as writing_reward

from . import INSTANCES, histories


class TrainingRewardTests(unittest.TestCase):
    def test_exploratory_first_use_rewards(self):
        for instance in INSTANCES:
            if not instance.startswith(("MR", "OL")):
                continue
            with self.subTest(instance=instance):
                field, options = ("device", "cdefxy") if instance.startswith("MR") else ("section", "bcdefxy")
                negatives = Counter()
                for row in histories(instance):
                    seen = set()
                    for step in row["steps"][:-1]:
                        key = step["action"]["arguments"][field]
                        self.assertTrue(step["observation"]["ok"])
                        self.assertNotIn(key, seen)
                        seen.add(key)
                        if step["observation"]["reward"] == 0:
                            self.assertFalse(row["outcome"]["task_success"])
                            negatives[key] += 1
                self.assertEqual(set(negatives), set(options))
                self.assertEqual(sum(negatives.values()), 16)
                # Only two training profiles leave amplification off at these venues.
                singleton = {"e"} if instance in {"MR01", "MR07", "MR08"} else set()
                self.assertEqual({k for k, count in negatives.items() if count == 1}, singleton)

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

    def test_first_addition_of_a_required_section(self):
        target = {"a", "b"}
        self.check_steps(Letter(), lambda a, e: writing_reward(a, e, target), [
            ("write_section", {"section": "a", "fields": {}}, 0),
            ("add_section", {"section": "a", "fields": {}}, 0),
            ("add_section", {"section": "unknown"}, 0),
            ("add_section", {"section": "a"}, 1),
            ("add_section", {"section": "a"}, 0),
            ("add_section", {"section": "b"}, 1),
            ("add_section", {"section": "x"}, 0),
            ("submit", {}, 0),
        ])
