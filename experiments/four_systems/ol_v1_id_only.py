"""Interactive OL comparison against the original text-completion baseline."""
import json
import secrets
from pathlib import Path

from evaluation.request_ledger import send_request
from experiments.four_systems.experiment import Env, block
from multi_select.scenarios import table
from onboarding_letter_env.core import FIELDS, Letter, TEMPLATES
from skill_experiments.model import ContextLimit, save

PROFILE = "ol-v1-add-section-v1"
TRANSPORT = "single-completion-thinking-v1"
SYSTEM = Path(__file__).with_name("ol_v1_id_only.txt").read_text(encoding="utf-8").strip()


def _fields(reference, key):
    return {name: reference[name] for name in FIELDS[key]}


class OriginalLetter(Env):
    """Keep the original work order and draft. Env.rules reads the active company policy."""

    def _new_session(self, q):
        # The legal-action runtime needs the work order to expand the draft fields.
        return Letter(q)

    def first_user(self, q):
        reference = q["reference"]
        templates = []
        for key, (title, _) in TEMPLATES.items():
            values = " · ".join(f"{field} = {value}" for field, value in _fields(reference, key).items())
            templates.append((key, title, values))
        return block("user", "\n\n".join((
            f"# People Operations · Welcome letter request {q['id']}",
            f"Please prepare the welcome letter for our new {reference['position']}, who starts on "
            f"{reference['start_date']}. " + onboarding_details(q["flags"]),
            f"The draft is empty. Use company {self.inst}'s policy to decide which sections belong in "
            "the letter. The mail-merge sheet has an entry for every available template. For each section you "
            "use, the system copies its field names and values automatically.",
            table(("Section ID", "Template", "Mail-merge fields and values"), templates),
            "Use add_section to append each required section once. When the letter is complete, file it with "
            "submit. You have 12 calls, including submission.",
        )))

    def execution_system(self, *, show_step_rewards, include_history=False):
        if show_step_rewards:
            raise ValueError("The expanded OL draft profile requires hidden live feedback")
        # The system already explains training histories. The caller supplies them only for direct20.
        return SYSTEM

    def turn_prompt(self, method):
        return PROFILE

    def step(self, session, final, usable):
        event, _, done = super().step(session, final, usable)
        # Only the visible transcript expands fields. The evaluator scores the original ID array.
        draft = [dict(section=k, fields=_fields(session._reference, k)) for k in event["draft"]]
        return event, "Observation\n" + json.dumps({**event, "draft": draft}), done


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


# Preserve the original work-order language.
def onboarding_details(flags):
    move = "They're moving from another city" if flags["cross_city_move"] else "They're staying in the same city"
    support = "have requested relocation support" if flags["support_requested"] else "haven't requested relocation support"
    remote = "usually work remotely" if flags["normally_remote"] else "usually work on site"
    equipment = "we'll issue company equipment" if flags["company_equipment"] else "we won't issue company equipment"
    training = "They'll attend cohort training." if flags["cohort_training"] else "They won't be attending cohort training."
    return f"{move} and {support}. They'll {remote} and {equipment}. {training}"
