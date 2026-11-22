"""Check hidden test scoring through the interactive runners and offline replay."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from experiments.four_systems.experiment import Env
from experiments.gift_methods.run_pair import play
from experiments.process_rewards import ProcessScore, score_archive
from gift_box_env.dataset import DEFAULT_DATA
from meeting_room_env import run_pair as mr
from onboarding_letter_env import run_pair as ol


def call(tool, **arguments):
    return json.dumps({"tool": tool, "arguments": arguments})


class ProcessRewardTests(unittest.TestCase):
    def check_hidden(self, messages):
        for item in messages:
            if item["role"] == "user" and item["content"].startswith("Observation\n"):
                self.assertTrue({"points", "reward"}.isdisjoint(json.loads(item["content"].split("\n", 1)[1])))

    def test_four_systems_and_gift_runner(self):
        actions = [call("pack", item="a"), call("pack", item="a"), call("pack", item="b"), call("seal")]
        for native in (False, True):
            with self.subTest(native=native), TemporaryDirectory() as tmp:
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
                if native:
                    path = folder
                    result = play(DEFAULT_DATA.parent, "GB01", "Q01", "pack the order", model, path)
                else:
                    env.base = folder
                    path = folder / "direct/cases/Q01"
                    result = env.play("direct", case, "", model)
                    self.assertFalse(result["exact"])
                self.assertEqual(result["process_points"], 2)
                rows = json.loads((path / "episode.json").read_bytes())
                self.assertEqual([r["reward"] for r in rows], [1, 0, 1, 0])
                self.assertEqual([r["points"] for r in rows], [1, 1, 2, 2])
                if not native:
                    for r in rows:
                        del r["reward"], r["points"]
                    (path / "episode.json").write_text(json.dumps(rows))
                    legacy = {k:v for k,v in result.items() if k not in ("process_points","max_process_points","process_rate")}
                    (path / "RESULT.json").write_text(json.dumps(legacy))
                    self.assertEqual(env.play("direct", case, "", None), result)
                    self.assertEqual(json.loads((path / "episode.json").read_bytes())[-1]["points"], 2)

    def test_paired_runners_and_legacy_resume(self):
        for instance, module in [("MR01", mr), ("OL01", ol)]:
            with self.subTest(instance=instance), TemporaryDirectory() as tmp:
                data = module.data_for(instance)
                case = Env(instance).tests[0]
                key = json.loads((data / "private/answers.json").read_bytes())[case["id"]]
                if module is mr:
                    device = sorted(set(case["initial_on"]) ^ set(key))[0]
                    correct = call("set_device", device=device, on=device in key)
                    terminal = call("ready")
                    def run(url):
                        return mr.episode(url, Path(tmp), "direct", case, audit=url is None)
                else:
                    correct = call("write_section", section="a", fields=key["a"])
                    terminal = call("submit")
                    def run(url):
                        return ol.episode(Path(tmp), case, "direct", url)[1]
                replies = iter([("length",correct), ("stop",correct), ("stop",correct), ("stop",terminal)])
                def respond(url, payload):
                    self.check_hidden(payload["messages"])
                    finish, action = next(replies)
                    return {"model":mr.SETTINGS["model"], "choices":[{"finish_reason":finish,
                            "message":{"content":"reasoning</think>"+action}}]}
                path = Path(tmp) / "direct/Q01.jsonl"
                with patch.object(module, "request", side_effect=respond):
                    result = run("local")
                rows = [json.loads(line) for line in path.read_bytes().splitlines()]
                self.assertEqual([r["reward"] for r in rows], [0, 1, 0, 0])
                self.assertEqual([r["points"] for r in rows], [0, 1, 1, 1])
                previous = [{k:v for k,v in r.items() if k not in ("points","reward")} for r in rows]
                path.write_text("\n".join(map(json.dumps, previous[:2]))+"\n")
                with patch.object(module, "request", side_effect=[r["response"] for r in rows[2:]]) as server:
                    self.assertEqual(run("local"), result)
                    self.assertEqual(server.call_count, 2)
                frozen = path.read_bytes()
                self.assertEqual([json.loads(line) for line in frozen.splitlines()], rows)
                with patch.object(module, "request", side_effect=AssertionError):
                    self.assertEqual(run(None), result)
                    self.assertEqual(path.read_bytes(), frozen)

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

    def test_no_initial_mismatch(self):
        scorer = ProcessScore("MR", {"initial_on":["a","b"]}, ["a","b"])
        self.assertEqual(scorer.summary(), {"process_points":0, "max_process_points":0, "process_rate":None})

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
