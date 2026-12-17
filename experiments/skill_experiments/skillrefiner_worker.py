"""Transport for the pinned SkillRefiner pipeline. Stdout carries JSON requests."""
import asyncio
from contextlib import contextmanager, redirect_stdout
from contextvars import ContextVar
import json
from pathlib import Path
import sys
from threading import Lock
from types import SimpleNamespace
from unittest.mock import patch

from openhands.sdk.skills import Skill
from openhands.sdk.llm.message import Message, TextContent
from skill_refiner import pipeline
from skill_refiner.propose import clustered
from skill_refiner.propose.polarity import PolarityClusterRefiner
from skill_refiner.summarize import llm as summary_llm
import skillrefiner_state as legacy_state
import skillrefiner_summary as single_summary
from skillrefiner_format import CLUSTER_FORMAT_PROTOCOL
from skillrefiner_prompts import refinement_prompts

lock = Lock()
format_target = ContextVar("skillrefiner_format_target", default={})


def read_prompts(folder, profile):
    if profile is None:
        return None
    filename = {single_summary.PROFILE: single_summary.PROMPTS_FILE,
                legacy_state.STATE_SUMMARY: legacy_state.PROMPTS_FILE}[profile]
    return json.loads((folder / "inputs" / filename).read_bytes())


@contextmanager
def track_format_stages(prompts, profile, *, clusters):
    """Label requests at their upstream call sites, independently of the prompt text."""
    upstream_merge = pipeline.merge_polarity_proposals

    class Summarizer(pipeline.LLMTraceSummarizer):
        @property
        def technique(self):
            return profile if prompts is not None else super().technique

        async def summarize(self, trace_id, trace, ctx):
            token = format_target.set({"format_stage": "summary", "trace_id": trace_id})
            try:
                if prompts is None:
                    return await super().summarize(trace_id, trace, ctx)
                prompt = prompts[trace_id]
                messages = [Message(role=m["role"], content=[TextContent(text=m["content"])]) for m in prompt]
                try:
                    response = await ctx.llm.acompletion(messages=messages)
                except Exception as exc:
                    print(f"  WARNING: summarizer LLM call failed for trace {trace_id}: {exc} — skipped")
                    return None
                return summary_llm._summary_from_parsed(
                    trace_id, summary_llm._parse_summary_response(summary_llm._response_text(response)),
                    json.dumps(prompt, ensure_ascii=False), technique=self.technique,
                    summarization_cost=summary_llm.response_cost(response))
            finally:
                format_target.reset(token)

    async def merge(*args, **kwargs):
        token = format_target.set({"format_stage": "merge"})
        try:
            return await upstream_merge(*args, **kwargs)
        finally:
            format_target.reset(token)

    upstream_propose = PolarityClusterRefiner.propose
    upstream_audit = PolarityClusterRefiner._is_supported

    async def propose(self, cluster_id, items, skill, ctx, model):
        token = format_target.set({"format_stage": "proposal", "polarity": self._polarity,
                                   "cluster_id": cluster_id, "cluster_trace_ids": [s.trace_id for s in items]})
        try:
            return await upstream_propose(self, cluster_id, items, skill, ctx, model)
        finally:
            format_target.reset(token)

    async def audit(self, cluster_id, proposal, summaries_block, ctx):
        token = format_target.set({**format_target.get(), "format_stage": "audit"})
        try:
            return await upstream_audit(self, cluster_id, proposal, summaries_block, ctx)
        finally:
            format_target.reset(token)

    with patch.object(pipeline, "LLMTraceSummarizer", Summarizer), \
            patch.object(pipeline, "merge_polarity_proposals", merge):
        if clusters:
            with patch.object(PolarityClusterRefiner, "propose", propose), \
                    patch.object(PolarityClusterRefiner, "_is_supported", audit):
                yield
        else:
            yield


def request(payload):
    with lock:
        print(json.dumps(payload, ensure_ascii=False), file=sys.__stdout__, flush=True)
        return json.loads(input())


class BenchmarkLLM:
    def __init__(self, model):
        self.model = model
        self.base_url = "benchmark-recorded-model"
        usage = SimpleNamespace(prompt_tokens=0, completion_tokens=0)
        self.metrics = SimpleNamespace(accumulated_cost=0, accumulated_token_usage=usage, costs=[])

    async def acompletion(self, messages):
        encoded = [{"role": msg.role, "content": "".join(block.text for block in msg.content)}
                   for msg in messages]
        result = request({"kind": "completion", "messages": encoded, **format_target.get()})
        usage = self.metrics.accumulated_token_usage
        usage.prompt_tokens += result["usage"]["prompt_tokens"]
        usage.completion_tokens += result["usage"]["completion_tokens"]
        self.metrics.costs.append(0)
        if "format_error" in result:
            # Use the pinned stage's native error policy. The parent records its effect.
            raise ValueError(result["format_error"])
        content = [SimpleNamespace(text=result["text"])] if result["text"] is not None else []
        return SimpleNamespace(message=SimpleNamespace(content=content))


def main(folder):
    config = json.loads((folder / "run.json").read_bytes())
    pipeline._build_llm = lambda cfg: BenchmarkLLM(cfg.model)
    clustered._DEFAULT_CACHE_DIR = folder / "embedding_cache"
    if config["embedding_base_url"] == "benchmark-local":
        if config["embedding_model"] != "Qwen/Qwen3-Embedding-0.6B":
            raise ValueError("The local encoder serves Qwen/Qwen3-Embedding-0.6B")
        client = SimpleNamespace(model=config["embedding_model"], base_url="benchmark-local",
                                 embed_one=lambda text: request({"kind": "embedding", "text": text}))
        clustered.ClusteredTraceDrivenRefiner._build_embedding_client = lambda self: client
    seed = folder / "inputs/seed_skill.md"
    args = pipeline.RefineConfig(skill_file=seed, skill_name=Skill.load(seed, strict=False).name,
        raw_jsonl=folder / "inputs/traces.jsonl", binary_rewards=folder / "inputs/binary_rewards.json",
        output_dir=folder / "official", model=config["model"], embedding_model=config["embedding_model"],
        embedding_base_url=config["embedding_base_url"])
    profile = config.get("summary_prompt")
    with (refinement_prompts(config, args.output_dir),
          track_format_stages(read_prompts(folder, profile), profile,
                              clusters=config.get("protocol") == CLUSTER_FORMAT_PROTOCOL)):
        result = asyncio.run(pipeline.refine(args))
    if result is not None:
        return 0
    # The pinned upstream writes usage after an attempted merge, including a failed one.
    return 4 if (folder / "official/usage.json").is_file() else 3


if __name__ == "__main__":
    with redirect_stdout(sys.stderr):
        sys.exit(main(Path(sys.argv[1])))
