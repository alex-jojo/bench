"""Regression checks for the offline SkillRefiner input, worker and evaluation path."""
import json
import os
from pathlib import Path
import subprocess
from types import SimpleNamespace
import tempfile
import unittest

from .adapters import MailAdapter
from .model import Settings
from .model import RecordedModel
from .pipeline import Pipeline
from .pipeline_test_support import mail_fixture, response
from .skillrefiner import SkillRefiner, inputs, load_skill


class RefinerTest(unittest.TestCase):
    def fixture_transport(self, counts, truncate_proposal=False):
        def transport(payload, meta):
            prompt = payload["messages"][0]["content"]
            if meta["endpoint"] == "test":
                answer = {"thought": "Offline fixture.", "action": {"name": "submit_priority",
                          "arguments": {"email_id": meta["case"], "priority": "P1"}}}
            elif "--- TRACE START ---" in prompt:
                self.assertIn("invoked", prompt)
                self.assertIn("initial_observation", prompt)
                outcome = "incorrect" if "FAILED its downstream evaluation" in prompt else "correct"
                counts[outcome] += 1
                themes = [
                    "Measure the height and canopy spread of the oak.",
                    "Measure the maple's canopy diameter and record tree height.",
                    "Record the height and crown width of the orchard tree.",
                    "Measure the tree from its base to the tallest branch.",
                    "Estimate the width of the tree canopy from its branches.",
                    "Refill the car's fuel tank and check the dashboard gauge.",
                    "Add gasoline to the vehicle and note its fuel level.",
                    "Check remaining petrol and refuel the car at the pump.",
                    "Read the dashboard fuel gauge before filling the tank.",
                    "Use the gas pump to fill the vehicle's nearly empty tank.",
                ]
                theme = themes[counts[outcome] - 1]
                answer = {"summary": theme, "observations": [theme, {"case_fact": theme}]}
            elif "auditing a proposed skill edit" in prompt:
                self.assertIn("the failing traces this was inferred from", prompt)
                self.assertNotIn("answer_key", prompt)
                answer = {"supported": "false" if truncate_proposal else False, "reason": "Fixture verdict."}
            elif '"proposed_content"' in prompt:
                self.assertEqual(len(payload["messages"]), 1)
                self.assertEqual(payload["messages"][0]["role"], "user")
                answer = {"proposed_content": "# Frozen offline fixture\n", "confidence": 1}
            else:
                if truncate_proposal and not counts.get("truncated"):
                    counts["truncated"] = True
                    return response("", payload["max_tokens"], closed=False)
                answer = {"theme": "Offline fixture", "suggested_edit": "Review visible fields.",
                          "reinforce": ["Review visible fields."], "soften": []}
            return response(json.dumps(answer), payload["max_tokens"])
        return transport

    def test_only_public_training_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = mail_fixture(Path(tmp), instances=("MX01", "MX02"))
            adapter = MailAdapter(data)
            exported = inputs(adapter, "MX01")
            rewards = json.loads(exported["binary_rewards.json"])
            traces = [json.loads(line) for line in exported["traces.jsonl"].splitlines()]
            self.assertEqual(set(rewards), {r["trace_id"] for r in traces})
            self.assertEqual(len(rewards), 20)
            self.assertEqual(sum(rewards.values()), 10)
            self.assertEqual(set(rewards) & set(json.loads(inputs(adapter, "MX02")["binary_rewards.json"])), set())
            for trace in traces:
                observation, submission, feedback = [json.loads(s["output_text"]) for s in trace["spans"]]
                self.assertIn("email", observation["initial_observation"])
                self.assertIn("action", submission["submission"])
                self.assertEqual(feedback, {"environment_feedback": {"label_correct": rewards[trace["trace_id"]],
                                                                     "task_success": rewards[trace["trace_id"]]}})

    @unittest.skipUnless(os.environ.get("BENCH_TEST_SKILLREFINER"), "Opt-in installed worker and CPU embedding")
    def test_official_refinement_and_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            adapter = MailAdapter(mail_fixture(root / "fixture"))
            counts = {"correct": 0, "incorrect": 0}
            transport = self.fixture_transport(counts, truncate_proposal=True)

            run = Pipeline(adapter, root / "run", Settings(), lambda _: 17, transport,
                           conditions=["seed_only", "skillrefiner"])
            metrics = run.run()
            self.assertEqual(counts, {"correct": 10, "incorrect": 10, "truncated": True})
            self.assertEqual(metrics["MX01"]["skillrefiner"]["status"], "complete")
            self.assertEqual(json.loads((run.out / "AUDIT.json").read_bytes())["cases_replayed"], 6)
            folder = run.out / "conditions/skillrefiner/instances/MX01/refinement"
            summaries = list((folder / "official/summaries").rglob("summary.json"))
            self.assertEqual(len(summaries), 20)
            for path in summaries:
                item = json.loads(path.read_bytes())
                self.assertEqual(item["observations"], [item["summary"]])
            runtime = SkillRefiner().runtime
            env = dict(os.environ, PYTHONPATH=os.pathsep.join(
                str(p) for p in (runtime["upstream"], runtime.get("packages")) if p),
                NUMBA_CACHE_DIR=str(Path(runtime["cache_dir"]) / "numba"), NUMBA_NUM_THREADS="1",
                OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", LITELLM_LOCAL_MODEL_COST_MAP="True")
            helper = Path(__file__).resolve().with_name("_test_skillrefiner_reference.py")
            subprocess.run([runtime["python"], "-B", helper, run.out, folder, root / "reference"],
                           env=env, check=True)
            self.assertEqual(load_skill(folder, adapter, "MX01"), "# Frozen offline fixture\n")
            (folder / "SKILL.md").write_text("modified", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_skill(folder, adapter, "MX01")

    @unittest.skipUnless(os.environ.get("BENCH_TEST_SKILLREFINER"), "Opt-in installed checkout benchmark and worker")
    def test_checkout_frozen_skill_and_scoring(self):
        from order_checkout_env.run_trace2skill import CheckoutEvidence, DATA_DIR, PROFILE
        from order_checkout_env.run_mail_style import cases
        from order_checkout_env.mail_style import score_submission

        adapter = CheckoutEvidence(PROFILE, DATA_DIR / "instances")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            counts = {"correct": 0, "incorrect": 0}
            model = RecordedModel(root, Settings(), lambda _: 17, self.fixture_transport(counts))
            skill = SkillRefiner().extract(adapter, "OD01", root / "instances/OD01", model)
            self.assertEqual(counts, {"correct": 10, "incorrect": 10})
            dropped, = (root / "instances/OD01/official").rglob("rejected_cluster_proposals.json")
            self.assertIn("Fixture verdict.", dropped.read_text())
            args = SimpleNamespace(store="OD01", case=None, condition="skillrefiner", source=root, show=True)
            seen = set()
            for _, case, episode, messages in cases(args):
                body, _ = json.JSONDecoder().raw_decode(messages[1]["content"])
                self.assertEqual(body["reference_context"]["content"], skill)
                answer = {"thought": "Offline fixture.", "action": {"name": "submit",
                          "arguments": {"label": body["initial_observation"]["options"][0]}}}
                grade = score_submission(episode, SimpleNamespace(final=json.dumps(answer), closed=True, finish="stop"))
                self.assertTrue(grade["valid"])
                self.assertIs(type(grade["correct"]), bool)
                seen.add(case)
            self.assertEqual(len(seen), 12)
            args.show = False
            with self.assertRaisesRegex(ValueError, "live evaluation"):
                next(cases(args))
