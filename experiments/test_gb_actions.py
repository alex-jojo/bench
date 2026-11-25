"""Regression tests for constrained gift-box actions and atomic batch rejection."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock

from experiments.gift_methods.action_generation import ACTIONS, generate_action
from experiments.process_rewards import score_archive
from gift_box_env.core import BATCH_ERROR, INVALID_ACTION, SHELF, Box
from gift_box_env.dataset import DEFAULT_DATA


class GiftBoxActions(TestCase):
    def test_catalog_contains_every_public_action(self):
        actions = [json.loads(text) for text in ACTIONS]
        self.assertCountEqual(actions, [{"tool": "pack", "arguments": {"item": item}} for item in SHELF]
                              + [{"tool": "seal", "arguments": {}}])
        for action in actions:
            self.assertTrue(Box().step(action)["ok"])

    def test_reject_batch_atomically(self):
        pack, seal = ACTIONS[0], ACTIONS[-1]
        pair = [json.loads(pack), json.loads(seal)]
        for batch in (pair, json.dumps(pair), pack + seal, pack + "\n" + seal,
                      "```jsonl\n" + pack + "\n" + seal + "\n```"):
            with self.subTest(batch=batch):
                box = Box()
                box.step(pack)
                observed = box.step(batch)
                self.assertEqual(observed, {"ok": False, "error": BATCH_ERROR, "box": ["a"],
                                            "calls_left": 10, "status": "open"})
                self.assertTrue(box.step(seal)["ok"])
        self.assertEqual(Box().step('{"tool":"bad","arguments":{}}')["error"], INVALID_ACTION)

    def test_old_observation_can_be_replayed(self):
        box = Box()
        batch = "\n".join([ACTIONS[0], ACTIONS[-1]])
        rows = [{"action": batch, "event": {**box.step(batch), "error": INVALID_ACTION}},
                {"action": ACTIONS[-1], "event": box.step(ACTIONS[-1])}]
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "episode.json"
            path.write_text(json.dumps(rows))
            score_archive("GB01", {"id": "Q01"}, DEFAULT_DATA, path)
            stored = json.loads(path.read_bytes())
            self.assertEqual(stored[0]["reward"], 0)
            self.assertEqual(stored[0]["event"], rows[0]["event"])

    def test_thinking_limit_leaves_room_for_one_constrained_call(self):
        budget = 128
        inputs = []
        def post(payload):
            inputs.append(payload)
            if len(inputs) == 1:
                choice = {"finish_reason": "length", "text": "thinking", "token_ids": [3] * payload["max_tokens"]}
            else:
                self.assertEqual(payload["structured_outputs"], {"choice": list(ACTIONS)})
                self.assertLessEqual(len(payload["prompt"]) - 1 + payload["max_tokens"], budget)
                choice = {"finish_reason": "stop", "text": ACTIONS[-1]}
            return {"model":"Qwen3-4B", "usage":{"prompt_tokens":len(payload["prompt"])}, "choices":[choice]}
        tokenizer = Mock()
        tokenizer.convert_tokens_to_ids.return_value = 4
        tokenizer.encode.return_value = [5]
        params = {"model":"Qwen3-4B", "stop_token_ids":[6], "max_tokens":budget}
        with TemporaryDirectory() as tmp:
            args = post, tokenizer, [1], [], params, {}, Path(tmp), 18820
            self.assertEqual(generate_action(*args).final, ACTIONS[-1])
            self.assertEqual(generate_action(*args).final, ACTIONS[-1])
            self.assertEqual(len(inputs), 2)
            raw = json.loads((Path(tmp) / "response.json").read_bytes())
            raw["choices"][0]["text"] = ACTIONS[0] + "\n" + ACTIONS[-1]
            (Path(tmp) / "response.json").write_text(json.dumps(raw))
            with self.assertRaises(RuntimeError):
                generate_action(*args)
