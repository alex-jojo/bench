"""Offline coverage of the minimal OL comparison and its single-completion transport."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import Mock

from experiments.four_systems.ol_v1_id_only import OriginalLetter, completion_turn
from onboarding_letter_env.core import COMPANIES, FIELDS, data_for


class OriginalLetterTests(unittest.TestCase):
    def test_orders_and_replay(self):
        for company in COMPANIES:
            env = OriginalLetter(company)
            keys = json.loads((data_for(company) / "private/answers.json").read_bytes())
            policy = (data_for(company) / "private/policy.txt").read_text(encoding="utf-8").strip()
            self.assertEqual(env.rules(), policy)
            for case in env.tests:
                with self.subTest(company=company, case=case["id"]):
                    msgs = env.case_opening(case, "given_rules", env.rules(), show_step_rewards=False)
                    self.assertIn("### Historical records", msgs[0]["content"])
                    self.assertIn("observation.reward", msgs[0]["content"])
                    self.assertNotIn("write_section", msgs[0]["content"])
                    self.assertNotIn("Observed draft now:", msgs[1]["content"])
                    direct = env.case_opening(case, "direct", "", show_step_rewards=False)
                    self.assertEqual(len(direct), 2)
                    self.assertEqual(direct[0], msgs[0])
                    self.assertNotIn("### Reference material", direct[1]["content"])
                    self.assertEqual(msgs[1]["content"], direct[1]["content"] +
                                     "\n\n### Reference material (rules)\n\n" + policy)
                    self.assertEqual(len([x for x in msgs[1]["content"].splitlines()
                                          if x.startswith("| ") and " = " in x]), 8)
                    session, _ = env.start(case)
                    ev, _, _ = env.step(session, '{"tool":"add_section","arguments":{"section":"a","fields":{}}}', True)
                    self.assertFalse(ev["ok"])
                    for key in keys[case["id"]]:
                        call = json.dumps({"tool": "add_section", "arguments": {"section": key}})
                        ev, following, done = env.step(session, call, True)
                        self.assertFalse(done)
                        self.assertTrue(ev["ok"])
                        self.assertEqual(ev["draft"][-1], key)
                        visible = json.loads(following.split("\n", 1)[1])
                        self.assertNotIn("reward", visible)
                        self.assertEqual(visible["draft"][-1], {
                            "section": key, "fields": {k: case["reference"][k] for k in FIELDS[key]}})
                    _, _, done = env.step(session, '{"tool":"submit","arguments":{}}', True)
                    self.assertTrue(done)
                    self.assertTrue(env.grade(session, case)["task_success"])

    def test_original_completion_boundary_and_payload(self):
        client, tokenizer = Mock(), Mock()
        tokenizer.apply_chat_template.return_value = [100, 101]
        settings = SimpleNamespace(model="Qwen3-4B", temperature=.6, top_p=.95, top_k=20, context_window=32768)
        for text, reason, expected in (("text</think> {}", "stop", True),
                                       ("text</think> {}", "length", False), ("{}", "stop", False),
                                       ("</think></think> {}", "stop", False)):
            with TemporaryDirectory() as tmp:
                client.completions.create.return_value.model_dump.return_value = {
                    "model": settings.model, "usage": {"prompt_tokens": 2},
                    "choices": [{"text": text, "finish_reason": reason}]}
                result = completion_turn(client, settings, [], 8192, 123, Path(tmp), tokenizer=tokenizer)
                self.assertEqual(result[1], expected)
                client.completions.create.assert_called_with(
                    model=settings.model, prompt=[100, 101], max_tokens=8192, seed=123,
                    temperature=.6, top_p=.95, n=1, extra_body={"top_k": 20, "stop_token_ids": [151645, 151643]})
