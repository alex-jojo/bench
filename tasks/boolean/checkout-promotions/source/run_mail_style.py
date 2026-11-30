"""Preview or evaluate English checkout submissions with the mail-style action contract."""
import argparse
import hashlib
import json
from dataclasses import asdict
from pathlib import Path

from .environment import CONDITIONS, DATA_DIR, OrderEnvironment, list_instances, training_trajectories
from .mail_style import PROTOCOL, checkout_messages, score_submission

METHODS = ("direct", "given_rules", "direct20", "qwen_twenty", "qwen_merge20", "skillpyramid",
           "trace2skill", "seed_only", "skillrefiner")
ROOT = Path(__file__).absolute().parents[4]


def read(path):
    return json.loads(path.read_bytes())


def question_ids(store):
    records = (DATA_DIR / "instances" / store / "public/test12.jsonl").read_bytes().splitlines()
    return [json.loads(line)["id"] for line in records]


def baseline_messages(episode, condition, store, traces):
    observation = episode.observation()
    public = {key: observation[key] for key in ("task", "order", "options")}
    if condition == "given_rules":
        from skill_experiments.bool_protocol import condition_text, policy_text
        policy = observation["rules"]
        rules = [(condition_text(row["condition"].split("|")), row["label"]) for row in policy["rules"]]
        return checkout_messages(public, kind="rules", reference=policy_text(rules, policy["default"]))
    if condition == "direct":
        return checkout_messages(public)
    if condition != "direct20":
        raise ValueError(f"Unknown baseline condition: {condition}")
    folder = traces / "instances" / store / "training20"
    records = training_trajectories(folder)
    return checkout_messages(public, kind="experiences", reference=records)


def reference(args, episode, store, case):
    if args.condition in ("seed_only", "skillrefiner"):
        from .run_trace2skill import CheckoutEvidence, PROFILE
        from skill_experiments.skillrefiner import PROTOCOL as refiner_protocol, QWEN_CONTEXT_V4, load_skill
        adapter = CheckoutEvidence(PROFILE, DATA_DIR / "instances")
        if args.condition == "seed_only":
            return "skill", adapter.seed()
        expected = (QWEN_CONTEXT_V4, refiner_protocol) if args.show else refiner_protocol
        return "skill", load_skill(args.source / "instances" / store, adapter, store,
                                  require_actual=not args.show, expected_protocol=expected)
    if args.skill_file:
        path = args.skill_file
    elif args.condition == "skillpyramid":
        path = args.source / "pyramid/instances" / store / "cases" / case / "TASK_SKILL.md"
    elif args.condition == "trace2skill":
        locations = args.trace2skill_root or [args.source / "trace2skill"]
        matches = [loc / "instances" / store / "SKILL.md" for loc in locations]
        available = [p for p in matches if p.is_file()]
        if len(available) != 1:
            raise ValueError(f"Expected one frozen Trace2Skill for {store}, found {len(available)} in {locations}")
        path = available[0]
    else:
        path = args.source / "skills/instances" / store / args.condition / "SKILL.md"
    raw = path.read_bytes()
    if not args.skill_file and args.condition != "skillpyramid":
        if read(path.with_name("FROZEN.json"))["sha256"] != hashlib.sha256(raw).hexdigest():
            raise ValueError(f"Frozen skill checksum mismatch at {path}")
    if not raw.strip():
        raise ValueError(f"Empty skill at {path}")
    return "skill", raw.decode("utf-8")


def cases(args):
    for store in ([args.store] if args.store else list_instances()):
        for case in ([args.case] if args.case else question_ids(store)):
            mode = "given_rules" if args.condition == "given_rules" else "direct"
            ep = OrderEnvironment(store, case, mode)
            if args.condition in CONDITIONS:
                yield store, case, ep, baseline_messages(ep, args.condition, store, args.traces)
                continue
            observation = ep.observation()
            public = {key: observation[key] for key in ("task", "order", "options")}
            kind, content = reference(args, ep, store, case)
            yield store, case, ep, checkout_messages(public, kind=kind, reference=content)


def run(args):
    import subprocess
    import traceback
    from skill_experiments.__main__ import token_counter
    from skill_experiments.model import HttpTransport, RecordedModel, Settings, save

    settings = Settings(**read(ROOT / "experiments/skill_experiments/configs/mail_mixed.json")["settings"])
    uuid = subprocess.check_output(["nvidia-smi", "-i", str(args.gpu), "--query-gpu=uuid", "--format=csv,noheader"], text=True).strip()
    endpoint = {"gpu_index": args.gpu, "gpu_uuid": uuid, "base_url": args.url or f"http://127.0.0.1:{18000 + args.gpu}/v1"}
    transport = HttpTransport({"test": endpoint}, settings)
    health = transport.check(["test"], {"test": settings.test_tokens})["test"]
    if health["model"] != settings.model:
        raise RuntimeError("Endpoint model differs from evaluation settings")
    count = token_counter(ROOT / "storage/models/Qwen3-4B")
    prepared = list(cases(args))
    preflight = RecordedModel(args.out, settings, count, transport)
    for _, _, _, messages in prepared:
        preflight.preflight(messages, settings.test_tokens)
    args.out.mkdir(parents=True, exist_ok=False)
    summary = {"method": args.condition, "total": len(prepared), "status": "running", "completed": 0, "valid": 0, "correct": 0}
    if args.condition == "skillrefiner":
        from skill_experiments.skillrefiner_format import CLUSTER_FORMAT_PROTOCOL, refinement_summary
        stores = sorted({store for store, _, _, _ in prepared})
        statuses = {store: refinement_summary(args.source / "instances" / store)["refinement_format_status"]
                    for store in stores}
        summary.update(skillrefiner_protocol=CLUSTER_FORMAT_PROTOCOL, refinement_format_status=statuses,
                       partial_format_instances=[store for store in stores if statuses[store] == "partial"])
    save(args.out / "summary.json", summary)
    save(args.out / "manifest.json", {"protocol": PROTOCOL, "settings": asdict(settings), "health": health,
         "endpoint": endpoint, "cases": [[s, q] for s, q, _, _ in prepared], "source_run": str(args.source) if args.source else None,
         "trace2skill_roots": [str(p) for p in args.trace2skill_root], "traces": str(args.traces),
         "skill_file": str(args.skill_file) if args.skill_file else None})
    try:
        for store, case, episode, messages in prepared:
            dest = args.out / "episodes" / store / case
            model = RecordedModel(dest, settings, count, transport, actual=True, endpoints={"test": endpoint})
            output = model.generate(messages, settings.test_tokens, {"endpoint": "test", "method": args.condition, "instance": store, "case": case})
            score = score_submission(episode, output)
            save(dest / "score.json", {"instance": store, "case": case, **score})
            summary["completed"] += 1
            summary["correct"] += int(score["correct"])
            summary["valid"] += int(score["valid"])
            summary["accuracy"] = summary["correct"] / summary["completed"]
            summary["valid_rate"] = summary["valid"] / summary["completed"]
            save(args.out / "summary.json", summary)
        summary["status"] = "complete"
    except BaseException:
        summary["status"] = "failed"
        save(args.out / "failure.txt", traceback.format_exc())
        raise
    finally:
        save(args.out / "summary.json", summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--condition", required=True, choices=METHODS)
    parser.add_argument("--store", choices=list_instances())
    parser.add_argument("--case", help="One case for the selected store, e.g. Q01")
    parser.add_argument("--show", action="store_true", help="Print the messages for one case without contacting a GPU")
    parser.add_argument("--source", type=Path, help="Baseline run root containing skills, pyramid, and/or trace2skill")
    parser.add_argument("--trace2skill-root", type=Path, action="append", default=[], help="Per-shard Trace2Skill output; repeat for additional shards")
    parser.add_argument("--skill-file", type=Path, help="Use an explicit skill for one store, or one case for SkillPyramid")
    parser.add_argument("--traces", type=Path, default=DATA_DIR)
    parser.add_argument("--out", type=Path, help="New output directory")
    parser.add_argument("--gpu", type=int)
    parser.add_argument("--url", help="Override the default local Qwen endpoint")
    args = parser.parse_args()
    if args.case and not args.store:
        parser.error("--case requires --store")
    if args.trace2skill_root and args.condition != "trace2skill":
        parser.error("--trace2skill-root applies only to trace2skill")
    if args.skill_file and (args.condition in ("direct", "given_rules", "direct20") or not args.store or
                            (args.condition == "skillpyramid" and not args.case)):
        parser.error("--skill-file requires a skill method and one store, plus one case for skillpyramid")
    if args.skill_file and args.condition in ("seed_only", "skillrefiner"):
        parser.error("This condition requires its original seed or a verified refinement directory")
    if args.condition in METHODS[3:] and args.condition != "seed_only" and not (args.source or args.skill_file or args.trace2skill_root):
        parser.error("Specify the location of frozen skills with --source, --skill-file, or --trace2skill-root")
    if args.show:
        if not (args.store and args.case):
            parser.error("--show requires one --store and --case")
        _, _, _, messages = next(cases(args))
        print(json.dumps(messages, ensure_ascii=False, indent=2))
    else:
        if args.out is None or args.gpu is None:
            parser.error("Evaluation requires --gpu and --out")
        run(args)


if __name__ == "__main__":
    main()
