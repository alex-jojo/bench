"""Check per-case SkillPyramid creation failures during interactive evaluation."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from experiments.four_systems.experiment import Env, Model
from experiments.gift_methods import run_pair


class InteractivePyramidTests(unittest.TestCase):
    def test_full_context_skips_only_the_middle_case(self):
        env = Env("MR01")
        env.tests = env.tests[:3]
        method = "skillpyramid_offline"

        def tokenize(messages, **kwargs):
            if messages[-1]["content"] == "Q02":
                return range(32768)
            return [1] if len(messages) == 1 else [2]

        def post(payload):
            final = ("Check the booking before declaring the room ready." if payload["prompt"] == [1]
                     else '{"tool":"ready","arguments":{}}')
            return {"model": "Qwen3-4B", "usage": {"prompt_tokens": 1},
                    "choices": [{"text": "</think>" + final, "finish_reason": "stop"}]}

        def create_skill(group, adapter, question, receipt, model):
            qid = question["id"]
            messages = [{"role": "user", "content": qid}]
            return model.generate(messages, 100, {"phase": "create/" + qid}).skill()

        with TemporaryDirectory() as tmp:
            env.base = Path(tmp)
            group = env.base / method
            with patch.dict("sys.modules", transformers=Mock()):
                model = Model(env.inst, group)
            model.tokenizer.apply_chat_template.side_effect = tokenize
            with (patch.object(model, "post", side_effect=post),
                  patch.object(run_pair, "task_skill", side_effect=create_skill),
                  ThreadPoolExecutor(max_workers=2) as players):
                run_pair.schedule_cases(env, model, group, group / "build", None, {}, players)

            cases = group / "cases"
            for qid in ("Q01", "Q03"):
                result = json.loads((cases / qid / "RESULT.json").read_bytes())
                self.assertEqual(result["case"], qid)
                self.assertEqual(result["calls"], 1)
            error = json.loads((cases / "Q02" / "creation_error.json").read_bytes())
            self.assertEqual(error["case"], "Q02")
            self.assertFalse(error["tested"])
            self.assertIn("32768", error["reason"])
            self.assertFalse((cases / "Q02" / "RESULT.json").exists())
            self.assertEqual(json.loads((group / "case_summary.json").read_bytes()),
                             {"planned": 3, "tested": 2, "status": "partial", "failed_cases": ["Q02"]})
