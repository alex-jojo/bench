"""Check per-case SkillPyramid creation failures during interactive evaluation."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from offline_skill_pyramid.bridge import BUILD_PROTOCOL, build
from offline_skill_pyramid.core import tree, write
from experiments.four_systems.experiment import Env, Model
from experiments.gift_methods import run_pair
from experiments.selection.experiment import Model as SelectionModel
from skill_experiments.model import ContextLimit


NATIVE = Path(os.environ.get("OFFLINE_PYRAMID_UPSTREAM", Path(__file__).resolve().parents[1] / "baselines/upstream/skill_pyramid"))


class InteractivePyramidTests(unittest.TestCase):
    @unittest.skipUnless((NATIVE / "skill_pyramid/api.py").is_file(), "Requires the pinned SkillPyramid checkout")
    def test_build_resume_and_create_use_the_frozen_api_tree(self):
        phases = []

        def generate(messages, budget, metadata):
            if metadata["phase"] == "offline_build":
                stage = "build"
                answer = "ASSIGNMENT: NONE\nREASON: Independent skills.\nEND"
            else:
                stage = json.loads(messages[-1]["content"])["stage"]
                answer = {"FRAMEWORK_CONSTRUCTION": "STAGE: FRAMEWORK_CONSTRUCTION\nNAME: plan\nHIGH_LEVEL_LOGIC: Check.\nEND",
                          "DETAIL_INSTANTIATION": "NAME: plan\nDESCRIPTION: Check\nCONTENT:\n# Plan\nCheck.\nEND"}[stage]
            phases.append(stage)
            return SimpleNamespace(skill=lambda: answer)

        qwen = SimpleNamespace(settings=SimpleNamespace(extraction_tokens=16384), generate=generate)
        adapter = SimpleNamespace(public_rules=lambda iid: "Inspect the booking.",
                                  creation_inputs=lambda q: dict(query="Set up the room.", context="Check the booking.",
                                                                 initial_observation="Morning meeting.", action_space="ready"))
        with TemporaryDirectory() as tmp:
            group = Path(tmp)
            seeds = group / "seeds"
            for n in range(20):
                write(seeds / "L0" / f"s{n}" / "SKILL.md",
                      f"---\nname: s{n}\ndescription: Prepare the room.\n---\nCheck booking rule {n}.")
            attempt = group / "builds/attempt-001"
            receipt = build("MR01", seeds, attempt, run_pair.PyramidModel(qwen, "offline_build", "Room rules."), NATIVE)
            self.assertEqual(receipt["entrypoint"], "skill_pyramid.api.build_pyramid")
            self.assertEqual((receipt["seed_count"], receipt["node_count"], receipt["layer_counts"]), (20, 20, {"L0": 20}))
            write(group / "receipt.json", receipt)
            self.assertEqual(run_pair.cached_build(group, "MR01", NATIVE), receipt)
            path = group / "cases/Q01/skill.md"
            skill = run_pair.case_skill(attempt, adapter, {"id": "Q01"}, receipt, qwen, path)
            self.assertEqual(run_pair.case_skill(attempt, adapter, {"id": "Q01"}, receipt, qwen, path), skill)
            write(path, "Skill from an earlier attempt")
            with self.assertRaisesRegex(ValueError, "differs from the frozen build"):
                run_pair.case_skill(attempt, adapter, {"id": "Q01"}, receipt, qwen, path)
            self.assertIn("Check.", skill)
            self.assertIn("build", phases)
            self.assertEqual(phases[-2:], ["FRAMEWORK_CONSTRUCTION", "DETAIL_INSTANTIATION"])
            self.assertEqual(tree(receipt["pyramid_dir"]), receipt["pyramid_files"])

            write(group / "receipt.json", {**receipt, "entrypoint": "skill_pyramid.run_pipeline.main"})
            with self.assertRaisesRegex(ValueError, "incompatible SkillPyramid"):
                run_pair.cached_build(group, "MR01", NATIVE)
            write(group / "receipt.json", receipt)
            config = Path(receipt["config_path"])
            with config.open("a") as output:
                output.write("\n# changed")
            with self.assertRaisesRegex(ValueError, "configuration or tree changed"):
                run_pair.cached_build(group, "MR01", NATIVE)

    @unittest.skipUnless((NATIVE / "skill_pyramid/api.py").is_file(), "Requires the pinned SkillPyramid checkout")
    def test_swallowed_build_failure_does_not_publish_a_receipt(self):
        with TemporaryDirectory() as tmp:
            group = Path(tmp)
            seeds = group / "seeds"
            for n in range(20):
                write(seeds / "L0" / f"s{n}" / "SKILL.md", f"# Room setup {n}\nCheck the room and booking.")
            dispatch = Mock(side_effect=ValueError("model dispatch failed"))
            model = SimpleNamespace(model_name="Qwen3-4B", generate=dispatch)
            with self.assertRaisesRegex(ValueError, "model dispatch failed"):
                build("MR01", seeds, group, model, NATIVE)
            dispatch.assert_called_once()
            self.assertFalse((group / "build/BUILD_RECEIPT.json").exists())
            self.assertFalse((group / "build/FROZEN.json").exists())

    def test_single_response_reports_full_context_to_the_same_scheduler(self):
        with TemporaryDirectory() as tmp, patch.dict("sys.modules", transformers=Mock()):
            model = SelectionModel("MR01", Path(tmp))
            model.tokenizer.apply_chat_template.return_value = range(32768)
            with self.assertRaisesRegex(ContextLimit, "32768"):
                model.generate([{"role": "user", "content": "Q02"}], 100, {"phase": "create/Q02"})

    def test_full_context_skips_only_the_middle_case(self):
        env = Env("MR01")
        env.tests = env.tests[:3]
        method = "skillpyramid_offline"

        receipt = {**BUILD_PROTOCOL, "max_rounds": 3, "node_count": 20, "layer_count": 1,
                   "layer_counts": {"L0": 20}}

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
                run_pair.schedule_cases(env, model, group, group / "build", None, receipt, players)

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
                             {"planned": 3, "tested": 2, "status": "partial", "failed_cases": ["Q02"],
                              "pyramid_build": receipt})
