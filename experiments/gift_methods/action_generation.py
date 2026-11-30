"""Bounded Qwen reasoning followed by decoding exactly one public gift-box action."""
import json

from gift_box_env.core import SHELF
from experiments.constrained_actions import generate_constrained
from skill_experiments.model import test_token_budget


PROTOCOL = "gb-choice-v1"
TEST_TOKENS = test_token_budget("multi_select")
WORKERS = 2
_calls = [{"tool": "pack", "arguments": {"item": item}} for item in SHELF]
_calls.append({"tool": "seal", "arguments": {}})
ACTIONS = tuple(json.dumps(call, separators=(",", ":")) for call in _calls)


def generate_action(post, tokenizer, ids, messages, params, metadata, folder, port):
    """Both completions share one token budget and produce one environment turn."""
    # Qwen uses byte-level BPE. Even one token per ASCII byte leaves room for EOS.
    budget = max(map(len, ACTIONS)) + 1
    output = generate_constrained(post, tokenizer, ids, messages, params, metadata, folder, port,
                                  protocol=PROTOCOL, reserve=budget, constraint={"choice": list(ACTIONS)})
    if output.finish != "stop" or output.final not in ACTIONS:
        raise RuntimeError("The endpoint returned an incomplete or out-of-catalog gift-box action")
    return output
