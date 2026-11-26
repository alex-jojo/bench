"""PR's action decoder constrains JSON syntax and leaves tool semantics to the environment."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock

from experiments.constrained_actions import generate_pr_action
from experiments.four_systems.experiment import Env


class PRJsonActions(TestCase):
    def decode(self, text, finish="stop"):
        tokenizer = Mock()
        tokenizer.convert_tokens_to_ids.return_value = 4
        tokenizer.encode.return_value = [5]
        params = {"model": "Qwen3-4B", "stop_token_ids": [6], "max_tokens": 2048}
        def post(payload):
            if "structured_outputs" in payload:
                self.assertEqual(payload["structured_outputs"], {"json": {"type": "object", "additionalProperties": True}})
                self.assertEqual(payload["prompt"], [1, 9, 4, 5])
                self.assertEqual(payload["max_tokens"] + len(payload["prompt"]) - 1, 2048)
                choice = {"finish_reason": finish, "text": text}
            else:
                self.assertIn(4, payload["stop_token_ids"])
                choice = {"finish_reason": "stop", "token_ids": [9, 4], "text": "reasoning"}
            return {"model": "Qwen3-4B", "usage": {"prompt_tokens": len(payload["prompt"])}, "choices": [choice]}
        with TemporaryDirectory() as tmp:
            return generate_pr_action(post, tokenizer, [1], [], params, {}, Path(tmp), 52327)

    def test_syntax_does_not_supply_answers(self):
        env = Env("PR01")
        case = next(q for q in env.tests if q["id"] == "Q12")
        session, _ = env.start(case)
        def step(tool, args):
            raw = json.dumps({"tool": tool, "arguments": args})
            action = self.decode(raw)
            self.assertEqual(action.final, raw)
            return env.step(session, action.final, True)[0]["observation"]
        app = case["initial"]["application"]["application_id"]
        self.assertFalse(step("invented_tool", {})["ok"])
        self.assertTrue(step("inspect", {"application_id": app, "check_id": "A"})["ok"])
        report = {"checks": [{"check_id": "A", "finding": "invented } finding", "evidence_id": "fake"}], "decision": "approve"}
        self.assertTrue(step("submit_report", {"application_id": app, "report": report})["accepted"])
        self.assertFalse(env.grade(session, case)["success"])

    def test_never_repairs_or_accepts_malformed_stopped_output(self):
        for bad in ('{"a":{}}}', '{}{}', '[]', '{"a":NaN}', '```json\n{}\n```'):
            with self.subTest(raw=bad), self.assertRaises(RuntimeError):
                self.decode(bad)
        self.assertEqual(self.decode('{"a":', finish="length").finish, "length")

    def test_refuses_legacy_episode_in_new_run(self):
        env = Env("PR01")
        case = env.tests[0]
        with TemporaryDirectory() as tmp:
            env.base = Path(tmp)
            path = env.base / 'direct' / 'cases' / case['id'] / 'RESULT.json'
            path.parent.mkdir(parents=True)
            path.write_text('{}')
            with self.assertRaisesRegex(ValueError, 'decoding protocol'):
                env.play('direct', case, '', Mock())
