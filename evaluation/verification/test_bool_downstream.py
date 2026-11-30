"""Offline checks for the handoff from single-history Qwen extraction to each consumer."""
import json
import os
from pathlib import Path
from types import SimpleNamespace
import sys
import tempfile
import unittest
from unittest.mock import patch

from offline_skill_pyramid.bridge import BUILD_PROTOCOL, build_summary
from skill_experiments import bool_downstream, bool_protocol, bool_skills
from skill_experiments.model import Settings, save
from skill_experiments.pipeline_test_support import offline, response

NATIVE = Path(os.environ.get("OFFLINE_PYRAMID_UPSTREAM", bool_skills.ROOT / "baselines/upstream/skill_pyramid")).resolve()


def fixture_runtime(settings):
    endpoint = {"gpu_index": 0, "gpu_uuid": "offline-fixture"}
    config = {"endpoints": {"extraction": endpoint}}

    def transport(payload, md):
        phase = md["phase"]
        if phase.startswith("induction/"):
            text = f"# Recorded fixture\nCheck the public observation for {md['instance']}/{phase[-3:]}.\n"
        elif phase == "merge":
            text = "# Merged fixture\nApply the shared evidence."
        elif phase.endswith("relation_analyzer"):
            text = "ASSIGNMENT: NONE\nREASON: Independent observations.\nEND"
        elif phase.endswith("FRAMEWORK_CONSTRUCTION"):
            text = "STAGE: FRAMEWORK_CONSTRUCTION\nNAME: fixture\nHIGH_LEVEL_LOGIC: Check the input.\nEND"
        elif phase.endswith("DETAIL_INSTANTIATION"):
            text = "NAME: fixture\nDESCRIPTION: Recorded fixture\nCONTENT:\n# Fixture\nCheck the input.\nEND"
        else:
            raise AssertionError(f"Unexpected model call: {phase}")
        raw = response(text, payload["max_tokens"])
        if not settings.enable_thinking:
            raw["choices"][0]["message"]["content"] = text
        # Exercise the recorded production schema with a temporary local transport.
        raw["local_runtime"] = {"physical_gpu_index": 0, "physical_gpu_uuid": "offline-fixture",
                                "enable_thinking": settings.enable_thinking, "effective_top_k": settings.top_k,
                                "max_output_tokens": payload["max_tokens"]}
        return raw
    return config, settings, lambda _: 17, transport


class FixtureEncoder:
    def __init__(self, *_):
        import torch
        self.tensor = torch.tensor

    def encode_queries(self, texts):
        return self.tensor([[1., 0.]] * len(texts))

    def encode(self, texts):
        return self.tensor([[float(i), 1.] for i in range(len(texts))])


class BooleanDownstreamTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        guard = offline()
        guard.__enter__()
        self.addCleanup(guard.__exit__, None, None, None)

    def command(self, *args):
        with patch.object(sys, "argv", ["bool_skills", *map(str, args)]):
            bool_skills.main()

    def seeds(self, iid, thinking=True):
        folder = self.root / iid
        runtime = fixture_runtime(Settings(enable_thinking=thinking))
        with patch.object(bool_skills, "extraction_runtime", return_value=runtime):
            self.command(iid, "extract", "--method", "qwen_twenty", "--config", "fixture", "--out", folder)
        return folder

    def downstream(self, iid, method, seeds, *extra):
        folder = self.root / (iid + "-" + method + "-" + str(len(list(self.root.iterdir()))))
        with patch.object(bool_downstream, "extraction_runtime", return_value=fixture_runtime(Settings())):
            self.command(iid, "downstream", "--method", method, "--seeds", seeds, "--out", folder, *extra)
        return folder

    def check_cases(self, folder, texts):
        ids = json.loads((folder / "COMPLETE.json").read_bytes())["cases"]
        self.assertEqual(len(set(ids)), 12)
        for qid in ids:
            msg = json.loads((folder / "cases" / qid / "messages.json").read_bytes())[1]["content"]
            observation = json.loads(msg)
            reference = observation["reference_context"]
            self.assertEqual(reference["kind"], "skill")
            self.assertIn(texts(qid), reference["content"])
            self.assertNotIn("options", observation)
            self.assertNotIn("task", observation)

    def test_merge_and_retrieval_share_exact_originals(self):
        for iid in ("MX01", "OD01", "CO01", "HT01"):
            with self.subTest(iid=iid):
                seeds = self.seeds(iid, thinking=iid != "HT01")
                merged = self.downstream(iid, "qwen_merge20", seeds, "--config", "fixture")
                from skill_experiments.bool_protocol import learning_context
                system, user = json.loads((merged / "calls/000001/request.json").read_bytes())["messages"]
                options = json.loads((seeds / "training.jsonl").read_bytes().splitlines()[0])["initial_observation"]["options"]
                self.assertIn(learning_context(iid[:2], options=options), system["content"])
                prompt = user["content"]
                for path in sorted((seeds / "individual_skills").glob("*.md")):
                    self.assertIn(f"## Source {path.stem}\n\n" + path.read_bytes().decode(), prompt)
                self.check_cases(merged, lambda _: (merged / "SKILL.md").read_text())
                for match, encoder, target in (("skill", "qwen", "QwenEncoder"), ("situation", "bge", "DenseEncoder")):
                    with patch("skill_experiments.bge_top5." + target, FixtureEncoder):
                        top = self.downstream(iid, "bge_top5", seeds, "--match", match, "--encoder", encoder)
                    ranks = json.loads((top / "RANKINGS.json").read_bytes())
                    self.assertEqual(json.loads((top / "SOURCE.json").read_bytes())["skills"],
                                     json.loads((merged / "SOURCE.json").read_bytes())["skills"])
                    for qid, records in ranks.items():
                        self.assertEqual([r["id"] for r in records], ["H20", "H19", "H18", "H17", "H16"])
                        expected = [(seeds / "individual_skills" / (r["id"] + ".md")).read_bytes().decode() for r in records]
                        body = (top / "cases" / qid / "TASK_SKILL.md").read_bytes().decode()
                        self.assertTrue(all(text in body for text in expected))
                    self.check_cases(top, lambda q: (top / "cases" / q / "TASK_SKILL.md").read_bytes().decode())

    def test_group_uses_one_collection_for_all_three_methods(self):
        seeds = self.seeds("CO01")
        def fixture_pyramid(iid, cases, seeds, native_root, out, model, adapter, *, on_ready):
            save(out / "build/BUILD_RECEIPT.json", {**BUILD_PROTOCOL, "max_rounds": 3, "node_count": 20,
                                                    "layer_count": 1, "layer_counts": {"L0": 20}})
            skills = dict.fromkeys(cases, "Fixture task skill")
            for qid, text in skills.items():
                on_ready(qid, text)
            return skills

        with patch.object(bool_downstream, "read_seeds", wraps=bool_downstream.read_seeds) as load, \
             patch("skill_experiments.bge_top5.QwenEncoder", FixtureEncoder), \
             patch.object(bool_downstream, "pyramid_skills", side_effect=fixture_pyramid):
            folder = self.downstream("CO01", "all", seeds, "--config", "fixture")
        load.assert_called_once()
        group = json.loads((folder / "COMPLETE.json").read_bytes())
        self.assertEqual(group["methods"], ["qwen_merge20", "bge_top5", "skillpyramid"])
        sources = []
        for method in group["methods"]:
            source = json.loads((folder / method / "SOURCE.json").read_bytes())
            self.assertEqual(source["qwen_twenty"], str(seeds.resolve()))
            self.assertEqual(source["source_combined_sha256"], group["source_combined_sha256"])
            sources.append(source["skills"])
            self.assertEqual(len(list((folder / method / "cases").glob("*/messages.json"))), 12)
        self.assertEqual(len(sources[0]), 20)
        self.assertEqual(sources, [sources[0]] * 3)

    @unittest.skipUnless((NATIVE / "skill_pyramid/api.py").is_file(), "Requires the pinned native creator")
    def test_malformed_cases_do_not_block_earlier_or_later_prompts(self):
        iid = "CO01"
        adapter = bool_skills.evidence(iid)
        cases = list(bool_downstream.public_cases(iid, adapter))
        failed = {cases[2], cases[-1]}
        ready = []
        config, settings, count, transport = fixture_runtime(Settings())
        def dispatch(payload, metadata):
            qid = metadata.get("case")
            if qid and metadata["phase"].endswith("FRAMEWORK_CONSTRUCTION"):
                earlier = cases[:cases.index(qid)]
                self.assertEqual(ready, [q for q in earlier if q not in failed])
            raw = transport(payload, metadata)
            if qid in failed and metadata["phase"].endswith("DETAIL_INSTANTIATION"):
                raw["choices"][0]["message"]["content"] = '<think>done</think>\n{"action":{"name":"install_print"}}'
            return raw
        out = self.root / "partial"
        args = SimpleNamespace(instance=iid, out=out, seeds=self.seeds(iid), method="skillpyramid",
                               config="fixture", pyramid_root=NATIVE)
        def score(qid, messages):
            self.assertTrue((out / "cases" / qid / "TASK_SKILL.md").is_file())
            self.assertEqual(json.loads((out / "cases" / qid / "messages.json").read_bytes()), messages)
            ready.append(qid)
        with patch.object(bool_downstream, "extraction_runtime", return_value=(config, settings, count, dispatch)):
            bool_downstream.run_downstream(args, adapter, on_prompt=score)
        receipt = json.loads((out / "PARTIAL.json").read_bytes())
        self.assertFalse((out / "COMPLETE.json").exists())
        self.assertEqual(receipt["cases"], ready)
        self.assertEqual(ready, [q for q in cases if q not in failed])
        self.assertEqual(set(receipt["failed_cases"]), failed)
        for qid in failed:
            folder = out / "cases" / qid
            self.assertFalse((folder / "messages.json").exists())
            self.assertFalse(json.loads((folder / "CREATION_ERROR.json").read_bytes())["tested"])

    def test_all_held_out_prompts_match_the_native_skill_condition(self):
        from code_review_routing_pilot.episode import mixed_messages
        from hotel_booking_env import messages as hotel_messages, questions as hotel_questions
        from order_checkout_env.environment import OrderEnvironment
        from order_checkout_env.mail_style import checkout_messages
        from skill_experiments import bool_protocol
        skill = "Fixture skill for the current instance."
        for family in bool_protocol.INPUT_FIELDS:
            for number in range(1, 13):
                iid = f"{family}{number:02}"
                adapter = bool_skills.evidence(iid)
                cases = bool_downstream.public_cases(iid, adapter)
                self.assertEqual(len(cases), 12)
                if family == "MX":
                    native = {q["id"]: adapter.session(iid, q).messages("skill", skill) for q in adapter.questions(iid)}
                elif family == "OD":
                    native = {q: checkout_messages(OrderEnvironment(iid, q).observation(), kind="skill", reference=skill)
                              for q in cases}
                elif family == "CO":
                    native = {q: mixed_messages(iid, q, "qwen_merge20", balanced=True, skill=skill) for q in cases}
                else:
                    native = {q["id"]: hotel_messages(q, iid, "skill", skill=skill) for q in hotel_questions(iid)}
                for qid, obs in cases.items():
                    self.assertEqual(bool_protocol.messages(family, obs, "skill", skill), native[qid], (iid, qid))

    @unittest.skipUnless((NATIVE / "skill_pyramid/api.py").is_file(), "Set OFFLINE_PYRAMID_UPSTREAM to the pinned checkout")
    def test_native_pyramid_uses_all_twenty_and_creates_twelve_task_skills(self):
        for iid in ("MX01", "OD01", "CO01", "HT01"):
            with self.subTest(iid=iid):
                seeds = self.seeds(iid)
                output = self.downstream(iid, "skillpyramid", seeds, "--config", "fixture", "--pyramid-root", NATIVE)
                cases = bool_downstream.public_cases(iid, bool_skills.evidence(iid))
                manifest = json.loads((output / "COMPLETE.json").read_bytes())
                receipt = json.loads((output / "build/BUILD_RECEIPT.json").read_bytes())
                self.assertEqual(manifest["pyramid_build"], build_summary(receipt))
                self.assertEqual(receipt["instance"], iid)
                queries = []
                for qid, obs in cases.items():
                    creation = json.loads((output / "cases" / qid / "CREATION_INPUT.json").read_bytes())
                    task = bool_protocol.TASKS["MX"][0] if iid.startswith("MX") else obs["task"]
                    self.assertEqual(json.loads(creation["initial_observation"]), {**obs, "task": task})
                    self.assertEqual(creation["context"], bool_protocol.learning_context(iid[:2], options=obs["options"]))
                    self.assertNotIn("Output Contract", str(creation))
                    self.assertIn(bool_downstream.retrieval_text(iid[:2], obs), creation["query"])
                    queries.append(creation["query"])
                self.assertEqual(len(set(queries)), len(cases))
                originals = sorted((seeds / "individual_skills").glob("*.md"))
                self.assertEqual(len(originals), 20)
                for path in originals:
                    body = (output / "collection/L0" / path.stem / "SKILL.md").read_bytes()
                    self.assertTrue(body.endswith(path.read_bytes()))
                self.check_cases(output, lambda q: (output / "cases" / q / "TASK_SKILL.md").read_bytes().decode())

    def test_source_must_be_complete_current_and_instance_local(self):
        seeds = self.seeds("CO01")
        with self.assertRaisesRegex(ValueError, "for HT01"):
            self.downstream("HT01", "qwen_merge20", seeds, "--config", "fixture")
        request = seeds / "calls/000001/request.json"
        before = request.read_bytes()
        save(request, {"messages": []})
        with self.assertRaisesRegex(ValueError, "current prompt"):
            bool_downstream.read_seeds(seeds, "CO01", bool_skills.evidence("CO01"))
        request.write_bytes(before)
        path = seeds / "individual_skills/H01.md"
        path.write_text("Edited")
        with self.assertRaisesRegex(ValueError, "raw final"):
            bool_downstream.read_seeds(seeds, "CO01", bool_skills.evidence("CO01"))
        path.unlink()
        with self.assertRaisesRegex(ValueError, "twenty skills"):
            bool_downstream.read_seeds(seeds, "CO01", bool_skills.evidence("CO01"))
