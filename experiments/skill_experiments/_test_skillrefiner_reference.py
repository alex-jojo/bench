"""Compare a benchmark run with a direct call to the pinned pipeline on the same model outputs."""
import asyncio
import json
from pathlib import Path
import sys
from types import SimpleNamespace

from openhands.sdk.skills import Skill
from skill_refiner import pipeline
from skill_refiner.propose import clustered
from skillrefiner_format import CLUSTER_FORMAT_PROTOCOL, format_response
from skillrefiner_worker import format_target, read_prompts, track_format_stages
from skillrefiner_prompts import refinement_prompts


def main(run, folder, out):
    config = json.loads((folder / "run.json").read_bytes())
    ledger = json.loads((run / "CALL_LEDGER.json").read_bytes())
    calls = iter(run / entry["folder"] for entry in ledger if entry["endpoint"] == "extraction")

    rules = (folder / "inputs/public_rules.txt").read_text(encoding="utf-8")
    checked_format = (folder / "JSON_FORMAT.json").is_file()
    profile = config.get("summary_prompt")
    prompts = read_prompts(folder, profile)

    async def complete(messages):
        call = next(calls)
        # Compare the native pipeline's messages with what the benchmark actually sent.
        expected = json.loads((call / "request.json").read_bytes())["messages"]
        native = [{"role": m.role, "content": "".join(b.text for b in m.content)} for m in messages]
        if prompts is not None and format_target.get().get("format_stage") == "summary":
            assert native == expected == prompts[format_target.get()["trace_id"]]
        elif native[0]["role"] == "system":
            assert rules in expected[0]["content"]
            assert expected[0]["content"].endswith(native[0]["content"])
            assert expected[1:] == native[1:]
        else:
            assert rules in expected[0]["content"]
            assert expected[1:] == native
        raw = json.loads((call / "raw_response.json").read_bytes())
        text = raw["choices"][0]["message"]["content"]
        if checked_format and format_target.get():
            state = json.loads((call / "CALL_STATE.json").read_bytes())
            target = format_target.get()
            assert all(state["metadata"][k] == v for k, v in target.items())
            final = (call / "final.txt").read_bytes().decode()
            text, _ = format_response(target["format_stage"], final, state["thinking_closed"], state["finish_reason"],
                                      polarity=target.get("polarity"))
        return SimpleNamespace(message=SimpleNamespace(content=[SimpleNamespace(text=text)]))

    metrics = SimpleNamespace(accumulated_cost=0, accumulated_token_usage=None, costs=[])
    pipeline._build_llm = lambda cfg: SimpleNamespace(model=cfg.model, base_url="reference-replay",
                                                      acompletion=complete, metrics=metrics)
    # These are the actual embedding vectors from the benchmark run, keyed by text and model.
    def cache_miss(text):
        raise AssertionError(f"Native pipeline requested an uncached embedding: {text!r}")
    embeddings = SimpleNamespace(model=config["embedding_model"], base_url=config["embedding_base_url"],
                                 embed_one=cache_miss)
    clustered.ClusteredTraceDrivenRefiner._build_embedding_client = lambda self: embeddings
    clustered._DEFAULT_CACHE_DIR = folder / "embedding_cache"
    seed = folder / "inputs/seed_skill.md"
    args = pipeline.RefineConfig(skill_file=seed, skill_name=Skill.load(seed, strict=False).name,
        raw_jsonl=folder / "inputs/traces.jsonl", binary_rewards=folder / "inputs/binary_rewards.json",
        output_dir=out, model=config["model"], embedding_model=config["embedding_model"],
        embedding_base_url=config["embedding_base_url"])
    with (refinement_prompts(config, args.output_dir),
          track_format_stages(prompts, profile, clusters=config.get("protocol") == CLUSTER_FORMAT_PROTOCOL)):
        asyncio.run(pipeline.refine(args))
    assert next(calls, None) is None
    for pattern in ("summaries/*/*/summary.json", "*/cluster_proposals.json",
                    "*/rejected_cluster_proposals.json", "combined/proposed_skill.md"):
        original = folder / "official"
        actual = {f.relative_to(original): f.read_bytes() for f in original.glob(pattern)}
        expected = {f.relative_to(out): f.read_bytes() for f in out.glob(pattern)}
        assert actual == expected, pattern


if __name__ == "__main__":
    main(*(Path(arg) for arg in sys.argv[1:]))
