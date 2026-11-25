"""Bounded Qwen reasoning followed by decoding exactly one public gift-box action."""
import json

from gift_box_env.core import SHELF
from skill_experiments.model import Generation, save


PROTOCOL = "gb-choice-v1"
TEST_TOKENS = 8192
WORKERS = 2
_calls = [{"tool": "pack", "arguments": {"item": item}} for item in SHELF]
_calls.append({"tool": "seal", "arguments": {}})
ACTIONS = tuple(json.dumps(call, separators=(",", ":")) for call in _calls)


def generate_action(post, tokenizer, ids, messages, params, metadata, folder, port):
    """Both completions share one token budget and produce one environment turn."""
    close = tokenizer.convert_tokens_to_ids("</think>")
    separator = [close, *tokenizer.encode("\n\n", add_special_tokens=False)]
    # Qwen uses byte-level BPE. Even one token per ASCII byte leaves room for EOS.
    action_budget = max(map(len, ACTIONS)) + 1
    reasoning_budget = params["max_tokens"] - action_budget - len(separator)
    if reasoning_budget < 1:
        raise ValueError("Insufficient context or token budget for a complete gift-box action")

    def complete(stage, prompt, settings):
        response_path = folder / (stage + "response.json")
        if response_path.is_file():
            raw = json.loads(response_path.read_bytes())
        else:
            save(folder / (stage + "request.json"), dict(messages=messages, settings=settings,
                 input_tokens=len(prompt), endpoint=port, metadata=metadata, protocol=PROTOCOL))
            raw = post({**settings, "prompt": prompt})
            if raw["model"] != params["model"] or raw["usage"]["prompt_tokens"] != len(prompt):
                raise ValueError("Unexpected model or tokenizer during gift-box generation")
            save(response_path, raw)
        return raw

    think_params = dict(params, max_tokens=reasoning_budget, return_token_ids=True,
                        stop_token_ids=[*params["stop_token_ids"], close])
    thinking = complete("reasoning-", ids, think_params)["choices"][0]
    if thinking["finish_reason"] not in ("length", "stop"):
        raise ValueError("Gift-box reasoning request did not complete")
    tokens = list(thinking["token_ids"])
    if tokens and tokens[-1] in think_params["stop_token_ids"]:
        tokens.pop()
    action_params = dict(params, max_tokens=action_budget, structured_outputs={"choice": list(ACTIONS)})
    raw = complete("", ids + tokens + separator, action_params)
    choice, = raw["choices"]
    final = choice["text"]
    if choice["finish_reason"] != "stop" or final not in ACTIONS:
        raise RuntimeError("The endpoint returned an incomplete or out-of-catalog gift-box action")
    return Generation(raw, final, thinking["text"], True, "stop")
