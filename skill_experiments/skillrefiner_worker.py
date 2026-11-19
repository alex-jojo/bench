"""Transport for the pinned SkillRefiner pipeline. Stdout carries JSON requests."""
import asyncio
from contextlib import redirect_stdout
import json
from pathlib import Path
import sys
from threading import Lock
from types import SimpleNamespace

from openhands.sdk.skills import Skill
from skill_refiner import pipeline
from skill_refiner.propose import clustered

lock = Lock()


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
        result = request({"kind": "completion", "messages": encoded})
        usage = self.metrics.accumulated_token_usage
        usage.prompt_tokens += result["usage"]["prompt_tokens"]
        usage.completion_tokens += result["usage"]["completion_tokens"]
        self.metrics.costs.append(0)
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
    result = asyncio.run(pipeline.refine(args))
    if result is not None:
        return 0
    # The pinned upstream writes usage after an attempted merge, including a failed one.
    return 4 if (folder / "official/usage.json").is_file() else 3


if __name__ == "__main__":
    with redirect_stdout(sys.stderr):
        sys.exit(main(Path(sys.argv[1])))
