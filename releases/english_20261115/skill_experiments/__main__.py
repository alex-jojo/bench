"""prepare is CPU-only; run is the sole entry that sends model requests."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .adapters import create_adapter
from .model import HttpTransport, Settings, save
from .pipeline import CONDITIONS, SUPPORTED, Pipeline
from .trace2skill import UpstreamTrace2Skill


def token_counter(path):
    from transformers import AutoTokenizer
    from .tokenization import input_tokens
    tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True, trust_remote_code=False)
    return lambda messages: input_tokens(tokenizer, messages)


def load_config(path):
    path = Path(path).resolve()
    config = json.loads(path.read_bytes())
    base = path.parent
    for key in ("data", "out", "tokenizer", "prompt_dir", "upstream"):
        if config.get(key):
            value = Path(config[key])
            config[key] = str(value if value.is_absolute() else (base / value).resolve())
    return config


def main(argv=None, *, default_config=None, default_conditions=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "run", "audit"))
    parser.add_argument("--config", type=Path, default=default_config, required=default_config is None)
    parser.add_argument("--minimal-direct", action="store_true", help="mail direct control with the task-only prompt")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--conditions", nargs="+", choices=tuple(SUPPORTED))
    parser.add_argument("--instances", nargs="+")
    args = parser.parse_args(argv)
    config = load_config(args.config)
    if args.out:
        config["out"] = str(args.out.resolve())
    conditions = args.conditions or default_conditions or config.get("conditions") or list(CONDITIONS)
    if args.minimal_direct:
        if config["environment"] not in ("mail", "mail_mixed") or (args.conditions and args.conditions != ["direct"]):
            parser.error("--minimal-direct requires a mail config and the direct condition")
        config["environment"], conditions = "mail_mixed_minimal", ["direct"]
        if not args.out:
            config["out"] += "_minimal"
    instances = args.instances or config.get("instances")
    settings = Settings(**config.get("settings", {}))
    counter = token_counter(config["tokenizer"])
    if args.mode == "audit":
        from .audit import audit_run
        print(json.dumps(audit_run(config["out"], counter), ensure_ascii=False))
        return
    adapter = create_adapter(config["environment"], config["data"], config.get("prompt_dir"))
    endpoints = config.get("endpoints", {})
    transport = HttpTransport(endpoints, settings)
    if args.mode == "run":
        phases = ["test"] + (["extraction"] if any(c in conditions for c in ("qwen_one", "qwen_twenty", "trace2skill", "skillrefiner")) else [])
        outputs = {"test": settings.test_tokens,
                   "extraction": settings.extraction_cap(conditions)}
        health = transport.check(phases, outputs)
    extractor = UpstreamTrace2Skill(config["upstream"], config.get("trace_max_calls", 200)) if config.get("upstream") else None
    if args.mode == "run" and "trace2skill" in conditions and extractor is None:
        parser.error("configure the clean pinned Trace2Skill checkout before run")
    pipeline = Pipeline(adapter, config["out"], settings, counter, transport,
                        conditions=conditions, instances=instances, actual=args.mode == "run",
                        endpoints=endpoints, trace_extractor=extractor)
    result = pipeline.run(prepare_only=args.mode == "prepare")
    if args.mode == "run":
        save(Path(config["out"]) / "SERVICE_HEALTH.json", health)
    print(json.dumps(result, ensure_ascii=False))
    if args.mode == "run" and "skillrefiner" in conditions and any(
            row["skillrefiner"]["status"] != "complete" for row in result.values()):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
