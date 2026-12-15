"""Interactive OL comparison against the original text-completion baseline."""
import secrets

from evaluation.request_ledger import send_request
from experiments.four_systems.experiment import Env
from multi_select.scenarios import with_option_guidance
from onboarding_letter_env.core import Letter
from onboarding_letter_env.transcript import SYSTEM, first_user, observation_message
from skill_experiments.model import ContextLimit, save

PROFILE = "ol-v1-add-section-v1"
TRANSPORT = "single-completion-thinking-v1"


class OriginalLetter(Env):
    """Keep the original work order and draft. Env.rules reads the active company policy."""

    def _new_session(self, q):
        # The legal-action runtime needs the work order to expand the draft fields.
        return Letter(q)

    def first_user(self, q):
        return first_user(self.inst, q)

    def execution_system(self, *, show_step_rewards, include_history=False):
        if show_step_rewards:
            raise ValueError("The expanded OL draft profile requires hidden live feedback")
        # The system already explains training histories. The caller supplies them only for direct20.
        # Keep the archived conversation template intact for exact replay.
        return with_option_guidance(SYSTEM)

    def turn_prompt(self, method):
        return PROFILE

    def step(self, session, final, usable):
        event, _, done = super().step(session, final, usable)
        return event, observation_message(session._reference, event), done


def completion_turn(client, settings, messages, budget, seed, folder, *, tokenizer, isolate_vllm_cache=False):
    """Match the archived a13c9b4 Qwen3-4B tokenized /v1/completions request."""
    ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True)
    available = settings.context_window - len(ids)
    if available < 1:
        raise ContextLimit("The prompt fills the configured context window")
    params = dict(model=settings.model, max_tokens=min(budget, available), seed=seed,
                  temperature=settings.temperature, top_p=settings.top_p, top_k=settings.top_k,
                  stop_token_ids=[151645, 151643], n=1)
    save(folder / "context.json", {"prompt_tokens": len(ids)})
    save(folder / "request.json", dict(messages=messages, input_tokens=len(ids), settings=params, protocol=TRANSPORT))

    def send():
        extra = {"top_k": params["top_k"], "stop_token_ids": params["stop_token_ids"]}
        if isolate_vllm_cache:
            extra["cache_salt"] = secrets.token_urlsafe(32)
        return client.completions.create(
            model=params["model"], prompt=ids, max_tokens=params["max_tokens"], seed=seed,
            temperature=params["temperature"], top_p=params["top_p"], n=1,
            extra_body=extra)

    raw = send_request(folder, "answer", params["max_tokens"], send, attempts=3).model_dump()
    save(folder / "response.json", raw)
    if raw["model"] != settings.model or raw["usage"]["prompt_tokens"] != len(ids):
        raise ValueError("Unexpected model or tokenizer")
    choice, = raw["choices"]
    _, sep, final = choice["text"].partition("</think>")
    closed = bool(sep) and "</think>" not in final
    return final.strip(), closed and choice["finish_reason"] == "stop", choice["finish_reason"], raw
