"""Two-stage Qwen generation restricted to public interactive multi-select actions."""
import json
import re

from evaluation.request_ledger import send_request
from experiments.constrained_actions import generate_constrained
from gift_box_env.core import SHELF
from meeting_room_env.core import DEVICES
from onboarding_letter_env.core import CATALOG
from parallel_review_env.catalog import CHECKS, FAILURE_CODES
from skill_experiments.model import ContextLimit, save

PROTOCOL = "multi-select-legal-action-v1"
CATALOGS = {
    "GB": ("pack", "item", SHELF, "seal"),
    "MR": ("enable_device", "device", DEVICES, "ready"),
    "OL": ("add_section", "section", CATALOG, "submit"),
}


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def report_pattern(application):
    """Public report grammar. Never bind a finding or evidence ID to a check."""
    if not re.fullmatch("[a-zA-Z0-9_-]+", application):
        raise ValueError("Unexpected application ID")
    def enum(values):
        return "(" + "|".join(map(compact, values)) + ")"
    check = enum(CHECKS)
    finding = enum(["consistent", *FAILURE_CODES.values()])
    # The six independent inspections issue V1 through V6 in order of first inspection.
    # Any ID, even an unobserved or mismatched one, remains selectable.
    evidence = enum(["V" + str(i+1) for i in range(len(CHECKS))])
    app = compact(application)
    inspect = (r'\{"tool":"inspect","arguments":\{"application_id":' + app +
               r',"check_id":' + check + r'\}\}')
    entry = (r'\{"check_id":' + check + ',"finding":' + finding +
             ',"evidence_id":' + evidence + r'\}')
    entries = r'\[(' + entry + '(,' + entry + r'){0,5})?\]'
    report = (r'\{"tool":"submit_report","arguments":\{"application_id":' + app +
              r',"report":\{"checks":' + entries +
              r',"decision":("approve"|"request_changes")\}\}\}')
    return "(" + inspect + "|" + report + ")"


def constraint_for(prefix, application=None):
    if prefix == "PR":
        return {"regex": report_pattern(application)}
    tool, field, ids, terminal = CATALOGS[prefix]
    options = [compact(dict(tool=tool, arguments={field: key})) for key in ids]
    options.append(compact(dict(tool=terminal, arguments={})))
    return {"choice": options}


def legal(text, constraint):
    if "choice" in constraint:
        return text in constraint["choice"]
    return re.fullmatch(constraint["regex"], text) is not None


def legal_turn(client, settings, messages, budget, seed, folder, *, tokenizer, prefix,
               application=None, isolate_vllm_cache=False):
    """Free reasoning, then one constrained action under the same per-turn budget."""
    ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                        enable_thinking=True)
    cap = min(budget, settings.context_window - len(ids))
    constraint = constraint_for(prefix, application)
    # A six-row compact report fits comfortably in this reserve. Leave unused thinking
    # tokens available to the action. Never return raw text as a fallback.
    reserve = 512 if prefix == "PR" else 64
    if cap < reserve + 8:
        raise ContextLimit("Not enough context left for a constrained turn")
    params = dict(model=settings.model, max_tokens=cap, seed=seed, temperature=settings.temperature,
                  top_p=settings.top_p, top_k=settings.top_k, stop_token_ids=[151645, 151643], n=1)
    save(folder / "context.json", dict(prompt_tokens=len(ids), action_reserve=reserve))
    def post(payload):
        stage = "reasoning" if "return_token_ids" in payload else "answer"
        fields = ("model", "prompt", "max_tokens", "temperature", "seed", "top_p", "n")
        standard = {k: payload[k] for k in fields}
        extra = {k: v for k, v in payload.items() if k not in fields}
        def send():
            return client.completions.create(**standard, extra_body=extra)
        return send_request(folder, stage, payload["max_tokens"], send, attempts=3).model_dump()
    meta = dict(paired_seed=seed, turn_budget=budget, action_protocol=PROTOCOL, prefix=prefix)
    output = generate_constrained(post, tokenizer, ids, messages, params, meta, folder,
        str(client.base_url), protocol=PROTOCOL, constraint=constraint, reserve=reserve,
        use_remaining=True, isolate_vllm_cache=isolate_vllm_cache)
    if output.finish != "stop" or not legal(output.final, constraint):
        raise RuntimeError(f"Endpoint did not honor {PROTOCOL} in {folder}")
    return output.final, True, output.finish, output.raw
