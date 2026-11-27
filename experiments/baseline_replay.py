"""Replay the archived model replies through the same comparison evaluator."""
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

from .baseline_eval import decode, run_case, sha
from skill_experiments.model import Settings


def read(path):
    return json.loads(path.read_bytes())


def replay(suite, method, contexts, source):
    metrics = read(source / "metrics.json")
    settings = Settings(model=metrics["model"], **metrics["settings"])
    with tempfile.TemporaryDirectory() as temp:
        scratch = Path(temp)
        if suite.protocol == "interactive":
            env = suite.interactive
            env.base = scratch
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
            runner = SimpleNamespace(settings=Settings(test_tokens=8192), generate=generate)
        for row in metrics["cases"]:
            qid = row["id"]
            folder = source / "cases" / qid
            context = contexts[qid]
            if method not in ("direct", "given_rules", "direct20"):
                assert sha(context) == metrics["skill_sha256_by_case"][qid]
            if suite.protocol == "interactive":
                grade = env.play(method, suite.questions[qid], env.rules() if method == "given_rules" else context,
                                 runner, show_step_rewards=metrics["feedback"] == "step")
                assert grade == row["grade"]
            else:
                def recorded(client, settings, messages, budget, seed, turn):
                    original = folder / turn.name
                    request = read(original / "request.json")
                    assert request["messages"] == messages and request["seed"] == seed
                    assert request["max_tokens"] == budget and request["model"] == settings.model
                    return decode(read(original / "response.json"))
                observed = run_case(suite, qid, method, context, scratch / qid, settings, None, generate=recorded)
                assert observed == row
                assert read(scratch / qid / "episode.json") == read(folder / "episode.json")
        assert metrics["correct"] == sum(r["success"] for r in metrics["cases"])
        assert metrics["total"] == len(metrics["cases"])
    return metrics
