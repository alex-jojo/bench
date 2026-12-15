"""Synthesize SkillState policies with direct LLM replay on public training actions."""
import argparse
import json
import sys
from pathlib import Path

from ..python_replay.bucket_skills import dump
from ..python_replay.synthesize_skills import MODEL, load_l1, model_factory
from ..python_replay.task_effects import PUBLIC_SCHEMAS


def run_instance(inputs, instance, args, factory):
    from ..event_library import training_scope
    from .l1_verification import verification_mode, verify_instance
    from .l2_refinement import refine
    from ..python_replay.effect_buckets import for_family
    data = for_family(json.loads(args.buckets.read_bytes()), inputs.family)
    scope = inputs.family if data.get("schema") in PUBLIC_SCHEMAS else ""
    folder = args.output / "L2" / scope / instance
    mode = verification_mode(args, inputs.family)
    manifest = folder / "refinement.json"
    if manifest.exists() and bool(json.loads(manifest.read_bytes()).get("l1_verification")) != bool(mode):
        raise ValueError("Changing L1 verification requires a fresh output directory")
    if mode:
        training_scope(inputs, instance, data)
    rows = load_l1(inputs, instance, args, factory, scope, data)
    receipt = None
    if mode:
        rows, receipt = verify_instance(inputs, instance, args, factory, data, rows)
        if mode == "only":
            return receipt
    refine(inputs, instance, rows, data, folder,
           factory, args.workers, args.max_reflections, l1_verification=receipt)


def main(*, runner=run_instance, description=__doc__, allow_no_replay=False):
    parser = argparse.ArgumentParser(description=description, fromfile_prefix_chars="@")
    parser.add_argument("instances", nargs="+")
    parser.add_argument("--family", help="Disambiguate benchmark instance IDs")
    parser.add_argument("--gpu", type=int, required=True)
    parser.add_argument("--port", type=int, required=True, help="Local vLLM port for the supplied GPU")
    parser.add_argument("--buckets", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--l1-root", type=Path, help="Reuse completed L1 outputs from this directory")
    parser.add_argument("--max-reflections", type=int, choices=range(4))
    if allow_no_replay:
        parser.add_argument("--no-replay", action="store_true",
                            help="Publish the first L2 proposal for GB/OL/PR/MR, MX/OD/CO/HT, state_prediction or dependency")
    if allow_no_replay or runner is run_instance:
        from .l1_verification import CHECKS, CROSS_FAMILIES, MAX_L1_REWRITES

        check = parser.add_mutually_exclusive_group()
        check.add_argument("--verify-l1", action="store_const", const="before_l2",
                           help="Check L1 before L2 (default for multi_select, boolean and state_prediction)")
        check.add_argument("--no-verify-l1", dest="verify_l1", action="store_const", const="off",
                           help="Skip L1 review to reproduce a run with unchecked cards")
        check.add_argument("--verify-l1-only", dest="verify_l1", action="store_const", const="only",
                           help="Check L1 cards and stop before grouping actions for L2")
        parser.add_argument("--l1-check", choices=CHECKS,
                            help="Use review (default), predict, or predict_cross for blind in-bucket "
                                 "prediction and counterexample review across all other buckets in "
                                 "boolean or the same action in multi_select, state_prediction and dependency")
        parser.add_argument("--l1-rewrites", type=int, choices=range(MAX_L1_REWRITES + 1),
                            help="Maximum rewrites per L1 card after the initial review "
                                 f"(default 0 for audit only, {MAX_L1_REWRITES} before L2)")
    args = parser.parse_args()
    selection = getattr(args, "no_replay", False)
    if getattr(args, "l1_rewrites", None) is not None and args.verify_l1 == "off":
        parser.error("--l1-rewrites cannot be combined with --no-verify-l1")
    if getattr(args, "l1_check", None) and args.verify_l1 == "off":
        parser.error("--l1-check cannot be combined with --no-verify-l1")
    if args.workers < 1:
        parser.error("--workers must be positive")
    if selection:
        if args.max_reflections:
            parser.error("--no-replay cannot run reflections")
    if args.max_reflections is None:
        args.max_reflections = 0 if selection else 3
    from skill_experiments.family_inputs import FamilyInputs
    from ..python_replay.python_triples import resolve
    families = json.loads(args.buckets.read_bytes()).get("families", {})
    for iid in args.instances:
        if args.family and iid in families and families[iid] != args.family:
            parser.error(f"{iid} belongs to {families[iid]} in the supplied buckets")
        cross = getattr(args, "l1_check", None) == "predict_cross"
        if selection or cross:
            try:
                family, _ = resolve(iid, args.family or families.get(iid))
                if selection:
                    from .selection_policy import publication
                    publication(family, iid, l1_check=args.l1_check)
            except ValueError as exc:
                parser.error(str(exc))
            if cross and family not in CROSS_FAMILIES:
                parser.error("--l1-check predict_cross is available only for multi_select, state_prediction, boolean and dependency")
    from .replay_pool import replay_factory
    if selection or getattr(args, "verify_l1", None) == "only":
        factory = model_factory(args.gpu, args.port)
    else:
        factory = replay_factory(args.gpu, args.port, model_factory, MODEL)
    args.output.mkdir(parents=True, exist_ok=True)
    results = {}
    for instance in args.instances:
        family = None
        try:
            family, _ = resolve(instance, args.family or families.get(instance))
            inputs = FamilyInputs(family, instance)
            runner(inputs, instance, args, factory)
            results[instance] = {"status": "completed"}
        except Exception as exc:
            print(instance, repr(exc), flush=True)
            results[instance] = {"status": "failed", "error": repr(exc)}
        status_root = args.output / family if families and family else args.output
        status_root.mkdir(parents=True, exist_ok=True)
        dump(status_root / f"gpu{args.gpu}-status.json", results)
    return int(any(row["status"] == "failed" for row in results.values()))


if __name__ == "__main__":
    sys.exit(main())
