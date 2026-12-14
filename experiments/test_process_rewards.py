"""Check hidden test scoring through the interactive runners and offline replay."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

from experiments.four_systems.experiment import Env
from experiments.process_rewards import ProcessScore, score_archive
from gift_box_env.dataset import DEFAULT_DATA


def call(tool, **arguments):
    return json.dumps({"tool": tool, "arguments": arguments})


class ProcessRewardTests(unittest.TestCase):
    def check_hidden(self, messages):
        for item in messages:
            if item["role"] == "user" and item["content"].startswith("Observation\n"):
                self.assertTrue({"points", "reward"}.isdisjoint(json.loads(item["content"].split("\n", 1)[1])))

    def test_interactive_gift_rewards(self):
        actions = [call("pack", item="a"), call("pack", item="a"), call("pack", item="b"), call("seal")]
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            env = Env("GB01")
            case = env.tests[0]
            index = 0

            def generate(messages, *args):
                nonlocal index
                self.check_hidden(messages)
                if index:
                    stored = json.loads((path / "episode.json").read_bytes())
                    self.assertIn("reward", stored[-1])
                text = actions[index]
                index += 1
                return SimpleNamespace(final=text, closed=True, finish="stop")

            model = SimpleNamespace(generate=generate, settings=SimpleNamespace(test_tokens=100))
            env.base = folder
            path = folder / "direct/cases/Q01"
            result = env.play("direct", case, "", model)
            self.assertFalse(result["exact"])
            self.assertEqual(result["process_points"], 2)
            rows = json.loads((path / "episode.json").read_bytes())
            self.assertEqual([r["reward"] for r in rows], [1, 0, 1, 0])
            self.assertEqual([r["points"] for r in rows], [1, 1, 2, 2])
            for r in rows:
                del r["reward"], r["points"]
            (path / "episode.json").write_text(json.dumps(rows))
            legacy = {k:v for k,v in result.items() if k not in ("process_points","max_process_points","process_rate")}
            (path / "RESULT.json").write_text(json.dumps(legacy))
            self.assertEqual(env.play("direct", case, "", None), result)
            self.assertEqual(json.loads((path / "episode.json").read_bytes())[-1]["points"], 2)



    def test_offline_incomplete_and_corrupt_logs_stay_intact(self):
        from gift_box_env.core import Box
        box = Box()
        row = {"action":call("pack", item="a")}
        row["event"] = box.step(row["action"])
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "episode.json"
            for rows in ([row], [{**row, "event":{}}], [{**row, "reward": True}]):
                raw = json.dumps(rows).encode()
                path.write_bytes(raw)
                with self.assertRaises(ValueError):
                    score_archive("GB01", {"id":"Q01"}, DEFAULT_DATA, path)
                self.assertEqual(path.read_bytes(), raw)
            self.assertEqual(score_archive("GB01", {"id":"Q01"}, Path(tmp), path),
                             {"process_scoring":"pending_answer_key"})

    def test_room_process_credit_uses_required_devices(self):
        with self.assertRaisesRegex(ValueError, "MR v2"):
            ProcessScore("MR", {"initial_on": ["a"]}, ["a", "b"])
        case = Env("MR01").tests[0]
        session, _ = Env("MR01").start(case)
        scorer = ProcessScore("MR", case, ["a", "b"])
        for action, credit in [(call("enable_device", device="b"), 1),
                               (call("enable_device", device="b"), 0),
                               (call("enable_device", device="a"), 1), (call("ready"), 0)]:
            event = session.step(action)
            self.assertNotIn("reward", event)
            self.assertEqual(scorer.annotate({"event": event, "action": action})["reward"], credit)
        self.assertEqual(scorer.summary(), {"process_points": 2, "max_process_points": 2, "process_rate": 1})

    def test_gift_completion_archive(self):
        from gift_box_env.core import Box
        box = Box()
        pack = call("pack", item="a")
        seal = call("seal")
        rows = []
        for text, finish, action in [(pack, "stop", None), ("</think>"+pack, "length", None),
                                     ("</think>"+pack, "stop", pack), ("</think>"+seal, "stop", seal)]:
            choice = {"text":text, "finish_reason":finish}
            rows.append({"raw_response":{"choices":[choice]}, "event":box.step(action)})
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "calls.jsonl"
            path.write_text("\n".join(map(json.dumps, rows))+"\n")
            score_archive("GB01", {"id":"Q01"}, DEFAULT_DATA, path)
            self.assertEqual([json.loads(line)["reward"] for line in path.read_bytes().splitlines()], [0,0,1,0])
