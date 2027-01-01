"""Replay the archived model replies through the same comparison evaluator."""
import json
from copy import copy
from pathlib import Path
import tempfile
from types import SimpleNamespace

from .request_ledger import request_counts
from .baseline_eval import (CHAT_PROTOCOL, DEPENDENCY_OBSERVATION_PROTOCOL, FORMAT_ERRORS_VERSION,
                            completion_result, decode, run_case, run_interactive_case, sha)
from experiments.constrained_actions import JSON_PROTOCOL
from skill_experiments.model import Settings


def read(path):
    return json.loads(path.read_bytes())


def replay(suite, method, contexts, source):
    metrics = read(source / "metrics.json")
    # Legacy dependency runs recorded feedback="hidden" but forwarded the native receipt.
    legacy_dependency = suite.family == "dependency" and "observation_protocol" not in metrics
    if "observation_protocol" in metrics and metrics["observation_protocol"] != DEPENDENCY_OBSERVATION_PROTOCOL:
        raise ValueError(f"Unknown observation_protocol: {metrics['observation_protocol']}")
    format_version = metrics.get("format_errors_version")
    if format_version not in (None, FORMAT_ERRORS_VERSION):
        raise ValueError(f"Unknown format_errors_version: {format_version}")
    recorded_settings = dict(metrics["settings"])
    # Older metrics omitted the budget when it was fixed by family.
    recorded_settings.setdefault("test_tokens", 4096 if suite.family == "state_prediction" else 8192)
    settings = Settings(model=metrics["model"], **recorded_settings)
    if "physical_api_requests" in metrics:
        if any(metrics.get(key) != count for key, count in request_counts(source).items()):
            raise ValueError("Transport attempt records differ from the evaluation metrics")
    protocol = metrics.get("answer_protocol")
    legacy_interactive = suite.protocol == "interactive" and protocol != CHAT_PROTOCOL
    if suite.protocol == "interactive":
        from experiments.four_systems.ol_v1_id_only import OriginalLetter, PROFILE, TRANSPORT
        from experiments.legal_actions import PROTOCOL as LEGAL_PROTOCOL, constraint_for
        if protocol in (LEGAL_PROTOCOL, TRANSPORT):
            # These transports keep each turn under cases/, unlike the legacy calls/ cache.
            legacy_interactive = False
            suite = copy(suite)
            suite.answer_protocol = protocol
            suite.legal_actions = protocol == LEGAL_PROTOCOL
            if metrics.get("turn_prompt") == PROFILE:
                assert suite.prefix == "OL"
                suite.interactive = OriginalLetter(suite.instance)
    with tempfile.TemporaryDirectory() as temp:
        scratch = Path(temp)
        if suite.protocol == "interactive":
            suite.interactive.base = scratch
        if legacy_interactive:
            calls = {}
            for path in (source / "calls").glob("*/request.json"):
                request = read(path)
                calls[request["metadata"]["phase"]] = (request, path.with_name("response.json"))
            def generate(messages, budget, metadata):
                request, response_path = calls[metadata["phase"]]
                assert request["messages"] == messages and request["metadata"] == metadata
                assert request["settings"]["seed"] == metadata["paired_seed"]
                assert request["settings"]["model"] == metrics["model"]
                choice, = read(response_path)["choices"]
                if metadata.get("action_protocol"):
                    final, closed = choice["text"], True
                else:
                    _, sep, text = choice["text"].partition("</think>")
                    final, closed = text.strip(), bool(sep) and "</think>" not in text
                return SimpleNamespace(final=final, closed=closed, finish=choice["finish_reason"])
            runner = SimpleNamespace(settings=settings, generate=generate)
        for row in metrics["cases"]:
            qid = row["id"]
            folder = source / "cases" / qid
            context = contexts[qid]
            if method not in ("direct", "given_rules", "direct20"):
                assert sha(context) == metrics["skill_sha256_by_case"][qid]
            if legacy_interactive:
                first, _ = calls[f"{method}/test/{qid}/0"]
                protocol = first["metadata"].get("action_protocol")
                if "answer_protocol" in metrics:
                    assert protocol == metrics["answer_protocol"]
                observed = run_interactive_case(suite, qid, method, context, scratch / qid, runner,
                                                metrics["feedback"], action_protocol=protocol,
                                                turn_prompt=metrics.get("turn_prompt"))
            else:
                def recorded(client, settings, messages, budget, seed, turn, *, application=None):
                    original = folder / turn.name
                    request = read(original / "request.json")
                    if suite.protocol == "interactive" and protocol == TRANSPORT:
                        assert request["messages"] == messages and request["protocol"] == TRANSPORT
                        assert request["settings"]["seed"] == seed and request["settings"]["model"] == settings.model
                        raw = read(original / "response.json")
                        choice, = raw["choices"]
                        _, sep, text = choice["text"].partition("</think>")
                        valid = bool(sep) and "</think>" not in text and choice["finish_reason"] == "stop"
                        return text.strip(), valid, choice["finish_reason"], raw
                    if protocol == JSON_PROTOCOL or (suite.protocol == "interactive" and protocol == LEGAL_PROTOCOL):
                        reasoning = read(original / "reasoning-request.json")
                        for stage in (reasoning, request):
                            assert stage["messages"] == messages and stage["settings"]["seed"] == seed
                            assert stage["metadata"]["turn_budget"] == budget and stage["protocol"] == protocol
                            assert stage["settings"]["model"] == settings.model
                        if suite.protocol == "interactive" and protocol == LEGAL_PROTOCOL:
                            assert request["settings"]["structured_outputs"] == constraint_for(suite.prefix, application)
                        assert read(original / "reasoning-response.json")["model"] == settings.model
                        assert request["input_tokens"] - reasoning["input_tokens"] + request["settings"]["max_tokens"] <= budget
                        return completion_result(read(original / "response.json"))
                    assert request["messages"] == messages and request["seed"] == seed
                    if (original / "context.json").is_file():
                        budget = min(budget, settings.context_window - read(original / "context.json")["prompt_tokens"])
                    assert request["max_tokens"] == budget and request["model"] == settings.model
                    if metrics.get("answer_protocol") == CHAT_PROTOCOL:
                        assert request["extra_body"]["chat_template_kwargs"]["enable_thinking"] == settings.enable_thinking
                    return decode(read(original / "response.json"))
                observed = run_case(suite, qid, method, context, scratch / qid, settings, None, generate=recorded,
                                    feedback=metrics.get("feedback", "hidden"), turn_prompt=metrics.get("turn_prompt"),
                                    legacy_dependency_observations=legacy_dependency)
            episode = read(scratch / qid / "episode.json")
            if format_version is None:
                # Unversioned runs counted incomplete interactive turns or top-level parse errors.
                steps = episode["steps"]
                legacy_count = (sum(not step["usable"] for step in steps) if suite.protocol == "interactive"
                                else sum(step.get("parse_error") is not None for step in steps))
                observed["format_errors"] = episode["result"]["format_errors"] = legacy_count
            assert observed == row
            assert episode == read(folder / "episode.json")
        scored = [row["id"] for row in metrics["cases"]]
        assert sorted(scored + metrics["missing_cases"]) == sorted(metrics["case_ids"])
        for qid in metrics["missing_cases"]:
            assert read(source / "cases" / qid / "unscored.json")["id"] == qid
        assert metrics["correct"] == sum(r["success"] for r in metrics["cases"])
        assert metrics["total"] == len(metrics["cases"])
        if format_version is not None or "format_errors" in metrics:
            assert metrics["format_errors"] == sum(row["format_errors"] for row in metrics["cases"])
    return metrics
