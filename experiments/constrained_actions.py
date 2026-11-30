"""Two-stage Qwen completions for interactive actions with constrained decoding."""
import json
from uuid import uuid4

from skill_experiments.model import ContextLimit, Generation, save


PR_PROTOCOL = "pr-json-object-v1"
JSON_PROTOCOL = "two-stage-json-object-v1"


def generate_constrained(post, tokenizer, ids, messages, params, metadata, folder, port, *,
                         protocol, constraint, reserve, use_remaining=False, isolate_vllm_cache=False):
    """Account for reasoning, the closing separator and the action within one turn."""
    close = tokenizer.convert_tokens_to_ids("</think>")
    separator = [close, *tokenizer.encode("\n\n", add_special_tokens=False)]
    available = params["max_tokens"] - len(separator)
    reasoning_budget = available - reserve
    if reasoning_budget < 1:
        raise ContextLimit(f"Insufficient token budget for {protocol}")

    def complete(stage, prompt, settings):
        response_path = folder / (stage + "response.json")
        if response_path.is_file():
            raw = json.loads(response_path.read_bytes())
        else:
            if isolate_vllm_cache:
                settings = {**settings, "cache_salt": uuid4().hex}
            save(folder / (stage + "request.json"), dict(messages=messages, settings=settings,
                 input_tokens=len(prompt), endpoint=port, metadata=metadata, protocol=protocol,
                 effective_turn_budget=params["max_tokens"]))
            raw = post({**settings, "prompt": prompt})
            if raw["model"] != params["model"] or raw["usage"]["prompt_tokens"] != len(prompt):
                raise ValueError(f"Unexpected model or tokenizer during {protocol}")
            save(response_path, raw)
        return raw

    think_params = dict(params, max_tokens=reasoning_budget, return_token_ids=True,
                        stop_token_ids=[*params["stop_token_ids"], close])
    thinking, = complete("reasoning-", ids, think_params)["choices"]
    if thinking["finish_reason"] not in ("length", "stop"):
        raise RuntimeError(f"Reasoning request did not complete for {protocol}")
    tokens = list(thinking["token_ids"])
    if tokens and tokens[-1] in think_params["stop_token_ids"]:
        tokens.pop()
    action_budget = available - len(tokens) if use_remaining else reserve
    action_params = dict(params, max_tokens=action_budget, structured_outputs=constraint)
    raw = complete("", ids + tokens + separator, action_params)
    choice, = raw["choices"]
    return Generation(raw, choice["text"], thinking["text"], True, choice["finish_reason"])


def generate_json_action(post, tokenizer, ids, messages, params, metadata, folder, port, *,
                         protocol=JSON_PROTOCOL, isolate_vllm_cache=False):
    # Reserve room for a complete answer. Shorter reasoning leaves more room for JSON.
    reserve = min(1024, max(1, params["max_tokens"] // 2))
    output = generate_constrained(post, tokenizer, ids, messages, params, metadata, folder, port,
                                  protocol=protocol, reserve=reserve, use_remaining=True,
                                  isolate_vllm_cache=isolate_vllm_cache,
                                  constraint={"json": {"type": "object", "additionalProperties": True}})
    if output.finish == "length":
        return output  # The executor records an incomplete turn and charges one call.
    if output.finish != "stop":
        raise RuntimeError(f"PR action request ended with {output.finish!r}")
    try:
        def invalid_constant(value):
            raise ValueError(f"Invalid JSON constant: {value}")
        value = json.loads(output.final, parse_constant=invalid_constant)
    except ValueError as exc:
        raise RuntimeError(f"{protocol} returned invalid JSON") from exc
    if not isinstance(value, dict):
        raise RuntimeError(f"{protocol} returned a non-object JSON value")
    return output


def generate_pr_action(post, tokenizer, ids, messages, params, metadata, folder, port):
    return generate_json_action(post, tokenizer, ids, messages, params, metadata, folder, port,
                                protocol=PR_PROTOCOL)
