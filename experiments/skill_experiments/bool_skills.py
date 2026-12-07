"""Inspect and extract skills from the four balanced Boolean benchmarks."""
import argparse
import json
from pathlib import Path

from .family_inputs import FAMILIES, FamilyInputs
from .model import save

ROOT = Path(__file__).resolve().parents[2]
MAIL_PROFILE = ROOT / "tasks/boolean/email-priority/source/prompts/mail_mixed_english_v4_trace2skill"
METHODS = ("qwen_one", "qwen_twenty", "trace2skill")
DOWNSTREAM_METHODS = ("qwen_merge20", "bge_top5", "skillpyramid")


def evidence(instance):
    """Compatibility accessor for callers that need a native Boolean adapter."""
    return FamilyInputs("boolean", instance).boolean_evidence


def extraction_runtime(config_path, method):
    from .__main__ import load_config, token_counter
    from .model import HttpTransport, Settings
    config = load_config(config_path)
    settings = Settings(**config["settings"])
    transport = HttpTransport(config["endpoints"], settings)
    health = transport.check(["extraction"], {"extraction": settings.extraction_cap((method,))})
    if health["extraction"]["model"] != settings.model:
        raise ValueError("Extraction endpoint serves a different model.")
    return config, settings, token_counter(config["tokenizer"], enable_thinking=settings.enable_thinking), transport


def multi_select_trace_inputs(inputs):
    env = inputs.selection
    if inputs.protocol == "selection":
        from experiments.selection.native_methods import PolicyInputs
    elif inputs.prefix == "GB":
        from experiments.gift_methods.gift_inputs import GiftInputs
        from multi_select import instance_dir
        return GiftInputs(instance_dir(inputs.instance).parent)
    elif inputs.prefix == "PR":
        return env.review
    else:
        from experiments.four_systems.native_methods import PolicyInputs
    return PolicyInputs(env)


def main(*, families=False):
    parser = argparse.ArgumentParser(description="Prepare shared Qwen skills for benchmark instances." if families else __doc__)
    if families:
        parser.add_argument("family", choices=FAMILIES)
        parser.add_argument("--protocol", choices=("interactive", "selection"),
                            help="Multi-select protocol (default: interactive)")
    parser.set_defaults(family="boolean", protocol=None)
    parser.add_argument("instance")
    commands = parser.add_subparsers(dest="command", required=True)
    if families:
        direct20 = commands.add_parser("direct20", help="Render a held-out opening with all twenty public trajectories")
        direct20.add_argument("--case", required=True)
        commands.add_parser("check", help="Validate local training and test inputs without a model")
    commands.add_parser("trajectories")
    prompts = commands.add_parser("messages")
    prompts.add_argument("--method", choices=METHODS, required=True)
    prompts.add_argument("--trace")
    run = commands.add_parser("extract")
    extract_methods = (*METHODS, "ease_replay")
    if families:
        extract_methods += ("skill_state", "skill_state_triples")
        run.add_argument("--case", help="Extract triples for a single public training trajectory")
    run.add_argument("--method", choices=extract_methods, required=True)
    run.add_argument("--config", type=Path, required=True, help="Benchmark config with an extraction endpoint")
    run.add_argument("--out", type=Path, required=True)
    downstream = commands.add_parser("downstream", help="Use one freshly extracted qwen_twenty set")
    downstream.add_argument("--method", required=True, choices=(*DOWNSTREAM_METHODS, "all"),
                            help="Use all to prepare all three methods from the same frozen skills")
    downstream.add_argument("--seeds", type=Path, required=True, help="Output directory of this instance's qwen_twenty extraction")
    downstream.add_argument("--out", type=Path, required=True)
    downstream.add_argument("--config", type=Path, help="Extraction endpoint config for merge or SkillPyramid")
    downstream.add_argument("--pyramid-root", type=Path, default=ROOT / "baselines/upstream/skill_pyramid", help="Pinned SkillPyramid checkout")
    downstream.add_argument("--encoder", choices=("qwen", "bge"), default="qwen")
    downstream.add_argument("--weights", type=Path, help="Local embedding checkpoint for top-five retrieval")
    downstream.add_argument("--match", choices=("skill", "situation"), default="skill")
    args = parser.parse_args()
    if getattr(args, "match", None) == "situation" and args.family != "boolean":
        parser.error("Situation matching is supported only for boolean.")
    if getattr(args, "case", None) and args.command == "extract" and args.method != "skill_state_triples":
        parser.error("--case on extract requires --method skill_state_triples")
    adapter = FamilyInputs(args.family, args.instance, protocol=args.protocol)
    if args.command == "extract" and args.method in ("skill_state", "skill_state_triples"):
        from algorithm import skill_state, skill_state_triples
        from .model import RecordedModel

        config, settings, counter, transport = extraction_runtime(args.config, args.method)
        args.out.mkdir(parents=True, exist_ok=False)
        model = RecordedModel(args.out, settings, counter, transport, actual=True, endpoints=config["endpoints"])
        if args.method == "skill_state_triples":
            skill_state_triples.extract(adapter, model, args.out, case=args.case)
        else:
            skill_state.extract(adapter, model, args.out)
        return
    if args.command == "direct20":
        print(json.dumps(adapter.history_messages(args.case), ensure_ascii=False, indent=2))
        return
    if args.command == "downstream":
        from .bool_downstream import run_downstream
        if args.method != "bge_top5" and args.config is None:
            parser.error("--config is required for merge and SkillPyramid")
        run_downstream(args, adapter)
        return
    learner = adapter
    if getattr(args, "method", None) == "trace2skill":
        if args.family == "boolean":
            learner = adapter.boolean_evidence
        elif args.family == "multi_select":
            learner = multi_select_trace_inputs(adapter)
        else:
            parser.error("Trace2Skill extraction here supports boolean and multi_select.")
    rows = learner.training(args.instance)
    if args.command == "check":
        cases = adapter.public_cases()
        if len(cases) != 12:
            raise ValueError(f"Expected twelve distinct public questions for {args.instance}")
        for row in rows:
            adapter.induction_messages(args.instance, row["id"])
        print(json.dumps({"family": args.family, "instance": args.instance, "trajectories": len(rows), "cases": len(cases)}))
        return
    if args.command == "trajectories":
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
        return
    if args.command == "messages":
        by_id = {r["id"]: r for r in rows}
        if args.method == "qwen_one" and args.trace:
            parser.error("Pooled induction uses all twenty trajectories.")
        if args.method != "qwen_one" and args.trace not in by_id:
            parser.error("Select one historical ID with --trace, for example H01.")
        from .public_rules import skill_rules, with_public_rules
        if args.method == "trace2skill":
            msgs = with_public_rules(learner.analysis_messages(by_id[args.trace]), skill_rules(learner, args.instance, rows))
        else:
            msgs = adapter.induction_messages(args.instance, args.trace)
        print(json.dumps(msgs, ensure_ascii=False, indent=2))
        return

    from dataclasses import asdict
    from .pipeline import Pipeline
    from .trace2skill import UpstreamTrace2Skill
    config, settings, counter, transport = extraction_runtime(args.config, args.method)
    extractor = UpstreamTrace2Skill(config["upstream"]) if args.method == "trace2skill" else None
    if extractor is not None:
        extractor.check()
    args.out.mkdir(parents=True, exist_ok=False)
    save(args.out / "manifest.json", {"instance": args.instance, "method": args.method, "settings": asdict(settings),
                                      "skill_schema": adapter.skill_schema,
                                      "source": "actual_model_api"})
    save(args.out / "training.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    if args.method == "ease_replay":
        from algorithm.ease_replay import extract
        from .model import RecordedModel
        model = RecordedModel(args.out, settings, counter, transport, actual=True, endpoints=config["endpoints"])
        extract(adapter, model, args.out)
        return
    pipeline = Pipeline(learner, args.out, settings, counter, transport,
                        conditions=[args.method], instances=[args.instance], actual=True,
                        endpoints=config["endpoints"], trace_extractor=extractor)
    pipeline.extract(args.instance, args.method, args.out)


if __name__ == "__main__":
    main()
