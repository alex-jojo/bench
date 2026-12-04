"""One recorded, preflighted call at a time; no generation retries."""
from __future__ import annotations

from contextlib import contextmanager
import tempfile
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import time
import urllib.request


DEFAULT_SOLVER_TEMPERATURE = 0.0


def test_token_budget(family):
    """Return the shared turn budget for callers that supply a task family."""
    return Settings.test_tokens


class IncompleteSkill(ValueError):
    pass


class ContextLimit(ValueError):
    pass


@contextmanager
def publish(destination):
    """Publish a complete stage by rename. Concurrent writers cannot mix files."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".stage-") as scratch:
        work = Path(scratch) / "stage"
        work.mkdir()
        yield work
        # A Windows file scanner can briefly lock a completed episode directory.
        for attempt in range(6):
            try:
                work.rename(destination)
                break
            except PermissionError as exc:
                if (destination.exists() or getattr(exc, "winerror", None) not in (5, 32)
                        or attempt == 5):
                    raise
                time.sleep(0.05 * 2**attempt)


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = value if isinstance(value, bytes) else (value.encode("utf-8") if isinstance(value, str) else
        (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8"))
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(body)
    # Windows file scanners can briefly hold a just-replaced log. Retry only the
    # local atomic rename, never the model request or any environment action.
    for attempt in range(5):
        try:
            temporary.replace(path)
            break
        except PermissionError as exc:
            if getattr(exc, "winerror", None) not in (5, 32) or attempt == 4:
                raise
            time.sleep(.025)


def hashes(directory):
    root = Path(directory)
    return {f.relative_to(root).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(root.rglob("*")) if f.is_file() and "__pycache__" not in f.parts}


def split_response(raw):
    choice, = raw["choices"]
    message = choice["message"]
    content = message.get("content") or ""
    if not isinstance(content, str):
        raise RuntimeError("model must return textual content")
    if content.count("</think>") == 1:
        reasoning, final = content.split("</think>", 1)
        return reasoning.removeprefix("<think>").strip(), final, True
    if content.count("</think>") > 1 or "<think>" in content:
        return content, "", False
    if isinstance(message.get("reasoning_content"), str):
        return message["reasoning_content"], content, True
    # Current local Qwen native-thinking service must expose a closing boundary.
    return content, "", False


def configured_response(raw, enable_thinking):
    reasoning, final, closed = split_response(raw)
    if not enable_thinking and not closed and "<think>" not in raw["choices"][0]["message"]["content"]:
        return "", raw["choices"][0]["message"]["content"], True
    return reasoning, final, closed


def json_object(text):
    fence = re.fullmatch(r"\s*```(?:json)?\s*\n?(.*?)\n?```\s*", text, re.DOTALL)
    text = fence[1] if fence else text

    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError("duplicate JSON key")
            result[k] = v
        return result

    def invalid(value):
        raise ValueError("invalid JSON constant: " + value)

    value = json.loads(text, object_pairs_hook=unique, parse_constant=invalid)
    if not isinstance(value, dict):
        raise ValueError("one JSON object required")
    return value


@dataclass
class Settings:
    model: str = "Qwen3-4B"
    context_window: int = 32768
    test_tokens: int = 8192
    extraction_tokens: int = 16384
    individual_tokens: int = 16384
    temperature: float = .6
    top_p: float = .95
    top_k: int = 20
    enable_thinking: bool = True
    timeout: int = 1800
    analysis_tokens: int | None = None
    verification_tokens: int | None = None

    def trace_budget(self, phase):
        if phase.startswith("analysis/"):
            return self.extraction_tokens if self.analysis_tokens is None else self.analysis_tokens
        if phase == "verification":
            return self.extraction_tokens if self.verification_tokens is None else self.verification_tokens
        return self.extraction_tokens

    def extraction_cap(self, conditions):
        budgets = [self.extraction_tokens]
        if "qwen_twenty" in conditions:
            budgets.append(self.individual_tokens)
        if "trace2skill" in conditions:
            budgets += [self.trace_budget("analysis/H01"), self.trace_budget("verification")]
        return max(budgets)

    def __post_init__(self):
        for name in ("analysis_tokens", "verification_tokens"):
            value = getattr(self, name)
            if value is not None and (type(value) is not int or value < 1):
                raise ValueError(name + " must be a positive integer or None")
        for field_name in ("context_window", "test_tokens", "extraction_tokens", "individual_tokens", "top_k", "timeout"):
            value = getattr(self, field_name)
            if type(value) is not int or value < 1:
                raise ValueError(field_name + " must be a positive integer")
        if not self.model or type(self.enable_thinking) is not bool or not 0 < self.top_p <= 1 or self.temperature < 0:
            raise ValueError("invalid model generation settings")


@dataclass
class Generation:
    raw: dict
    final: str
    reasoning: str
    closed: bool
    finish: str

    def skill(self):
        if not self.closed or self.finish != "stop" or not self.final.strip():
            raise IncompleteSkill("first extraction output is incomplete; preserved without retry")
        return self.final  # Keep complete final bytes; do not strip fences or rewrite content.


class HttpTransport:
    def __init__(self, endpoints, settings):
        self.endpoints, self.settings = endpoints, settings
        self.health = {}

    def check(self, phases, required_outputs=None):
        for phase in phases:
            endpoint = self.endpoints.get(phase)
            if not endpoint or not {"base_url", "gpu_index", "gpu_uuid"} <= endpoint.keys():
                raise ValueError("configure explicit base_url, gpu_index and gpu_uuid for " + phase)
            base = endpoint["base_url"].rstrip("/")
            with urllib.request.urlopen(base.removesuffix("/v1") + "/health", timeout=10) as response:
                health = json.load(response)
            if health.get("status") != "ready" or health.get("physical_gpu_index") != endpoint["gpu_index"]:
                raise RuntimeError("service is not ready on the configured physical GPU")
            uuid = health.get("physical_gpu_uuid", health.get("cuda_visible_devices"))
            if uuid != endpoint["gpu_uuid"] or health["max_model_len"] < self.settings.context_window:
                raise RuntimeError("service GPU identity or context window differs from configuration")
            required = ((required_outputs or {}).get(phase) or
                         (self.settings.test_tokens if phase == "test" else self.settings.extraction_cap(("qwen_twenty", "trace2skill"))))
            if health.get("max_output_tokens", 0) < required:
                raise RuntimeError("service output cap does not support the configured phase")
            self.health[phase] = health
        return self.health

    def __call__(self, payload, metadata):
        endpoint = self.endpoints[metadata["endpoint"]]
        request = urllib.request.Request(endpoint["base_url"].rstrip("/") + "/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=self.settings.timeout) as response:
            return response.read()


def validate_english(content, source):
    decoded = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), content)
    if re.search(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0002FA1F]", decoded):
        raise ValueError("English-edition input contains untranslated text in " + source)


class RecordedModel:
    def __init__(self, root, settings, counter, transport, *, actual=False, endpoints=None):
        self.root, self.settings, self.counter, self.transport = Path(root), settings, counter, transport
        self.actual, self.endpoints, self.calls = actual, endpoints or {}, []
        self.before_generate = None

    def preflight(self, messages, budget, *, language_messages=None):
        for message in messages if language_messages is None else language_messages:
            if message["role"] in {"system", "user", "tool"}:
                validate_english(message["content"], message["role"])
        count = self.counter(messages)
        if type(count) is not int or count < 1:
            raise ValueError("a real positive input token count is required")
        if count + budget > self.settings.context_window:
            raise ContextLimit(f"context exceeded: {count}+{budget}>{self.settings.context_window}")
        return {"input_tokens": count, "output_budget": budget, "fits": True}

    def generate(self, messages, budget, metadata, *, language_messages=None, response_format=None):
        if self.before_generate:
            self.before_generate()
        check = self.preflight(messages, budget, language_messages=language_messages)
        folder = self.root / "calls" / f"{len(self.calls) + 1:06}"
        folder.mkdir(parents=True, exist_ok=False)
        payload = {"model": self.settings.model, "messages": messages, "temperature": self.settings.temperature,
                   "top_p": self.settings.top_p, "top_k": self.settings.top_k, "max_tokens": budget,
                   "stream": False, "chat_template_kwargs": {"enable_thinking": self.settings.enable_thinking}}
        if response_format is not None:
            payload["response_format"] = response_format
        save(folder / "request.json", payload)
        state = {"metadata": metadata, "attempt": 1, "status": "started_no_retry", **check,
                 "source": "actual_model_api" if self.actual else "offline_mock"}
        self.calls.append({"folder": str(folder.relative_to(self.root)), **metadata})
        save(folder / "CALL_STATE.json", state)
        try:
            response = self.transport(payload, metadata)
            body = response if isinstance(response, bytes) else json.dumps(response, ensure_ascii=False).encode("utf-8")
            save(folder / "raw_response.json", body)
            raw = json.loads(body)
            if raw.get("model") != self.settings.model:
                raise RuntimeError("response model differs")
            usage = raw["usage"]
            if usage["prompt_tokens"] != check["input_tokens"] or not 0 < usage["completion_tokens"] <= budget:
                raise RuntimeError("response token counts differ from preflight")
            if usage["total_tokens"] != usage["prompt_tokens"] + usage["completion_tokens"]:
                raise RuntimeError("response total token count differs")
            if self.actual:
                expected = self.endpoints[metadata["endpoint"]]
                runtime = raw["local_runtime"]
                if (runtime["physical_gpu_index"] != expected["gpu_index"] or runtime["physical_gpu_uuid"] != expected["gpu_uuid"]
                        or runtime["enable_thinking"] != self.settings.enable_thinking or runtime["effective_top_k"] != self.settings.top_k
                        or runtime["max_output_tokens"] != budget):
                    raise RuntimeError("actual model runtime differs from configuration")
            reasoning, final, closed = configured_response(raw, self.settings.enable_thinking)
            save(folder / "native_reasoning.txt", reasoning)
            save(folder / "final.txt", final)
            result = Generation(raw, final, reasoning, closed, raw["choices"][0]["finish_reason"])
            state.update(status="response_saved", thinking_closed=closed, finish_reason=result.finish)
            return result
        except BaseException as exc:
            state.update(status="failed_or_uncertain_no_retry", error=type(exc).__name__ + ": " + str(exc))
            raise
        finally:
            save(folder / "CALL_STATE.json", state)
