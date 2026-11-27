"""Prepare historical rollouts, induce one frozen skill, or evaluate it."""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile

from skill_experiments.public_rules import skill_rules
from .benchmarks import BOOL, DATA, ROOT, history, load_adapter


HISTORY_NOTE = ("These are fixed, synthetic benchmark histories from this instance. "
                "Interpret observed actions and feedback as evidence for reusable rules. "
                "Terminal failure does not invalidate intermediate observations. "
                "Write skill edits in English.")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    # Upstream's trajectory reader uses the platform-default text encoding.
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_bytes(json.dumps(value, ensure_ascii=True, indent=2).encode("ascii"))
    temporary.replace(path)


@contextmanager
def publish(destination):
    """Publish a complete stage by rename. Concurrent writers cannot mix files."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".skillopt-") as scratch:
        work = Path(scratch) / "stage"
        work.mkdir()
        yield work
        work.rename(destination)


def prepare(env, adapter, instance, destination):
    examples = list(history(env, adapter, instance))
    ids = [r["id"] for r, _ in examples]
    if len(ids) != 20 or len(set(ids)) != len(ids) or not all(re.fullmatch(r"[A-Za-z0-9_-]+", i) for i in ids):
        raise ValueError(f"Invalid training IDs for {instance}")
    rows = [result for result, _ in examples]
    shared = skill_rules(adapter, instance)
    if not all(shared in row["target_system_prompt"] for row in rows):
        raise ValueError(f"Training histories omit the public skill context for {instance}")
    fingerprint = digest(json.dumps(examples, ensure_ascii=True, sort_keys=True).encode())
    if destination.exists():
        saved = json.loads((destination / "manifest.json").read_bytes())
        if (saved["fingerprint"] != fingerprint or saved.get("skill_rules", shared) != shared
                or json.loads((destination / "rollouts.json").read_bytes()) != rows):
            raise ValueError(f"Training inputs changed: choose a fresh --out for {instance}")
        for row, messages in examples:
            path = destination / "predictions" / row["id"] / "conversation.json"
            if json.loads(path.read_bytes()) != messages:
                raise ValueError(f"Modified prepared trajectory: {path}")
        return fingerprint
    with publish(destination) as stage:
        for row, messages in examples:
            write_json(stage / "predictions" / row["id"] / "conversation.json", messages)
        write_json(stage / "rollouts.json", rows)
        write_json(stage / "manifest.json", {"environment": env, "instance": instance,
                   "fingerprint": fingerprint, "skill_rules": shared, "count": len(rows), "successes": sum(r["hard"] for r in rows)})
    return fingerprint


@contextmanager
def training_stage(destination, settings):
    """Keep retryable work separate from the atomically published frozen skill."""
    from filelock import FileLock
    from skillopt.model.openai_compatible_backend import get_token_summary

    destination.parent.mkdir(parents=True, exist_ok=True)
    key = digest(json.dumps(settings, sort_keys=True).encode())[:20]
    stage = destination.parent / f".skillopt-{key}"
    with FileLock(str(destination.parent / ".skillopt-train.lock"), timeout=0):
        if destination.exists():
            receipt = json.loads((destination / "frozen.json").read_bytes())
            if receipt["settings"] != settings or digest((destination / "SKILL.md").read_bytes()) != receipt["sha256"]:
                raise ValueError(f"Frozen output differs: choose another --out for {destination}")
            yield None
            return
        stage.mkdir(exist_ok=True)
        usage_file = stage / "usage.json"
        usage = json.loads(usage_file.read_bytes()) if usage_file.exists() else {}
        try:
            yield stage
        finally:
            for name, counts in get_token_summary().items():
                totals = usage.setdefault(name, {})
                for field, count in counts.items():
                    totals[field] = totals.get(field, 0) + count
            write_json(usage_file, usage)
        write_json(stage / "frozen.json", {"settings": settings, "sha256": digest((stage / "SKILL.md").read_bytes()),
                                          "model_usage": usage})
        stage.rename(destination)


def split_training_rounds(rows, rounds, seed):
    if not 1 <= rounds <= len(rows):
        raise ValueError("Each update round requires at least one training history.")
    if rounds == 1:
        return [rows]
    # Distribute each outcome across rounds while keeping overall batch sizes balanced.
    rng = random.Random(seed)
    ordered = []
    for success in (False, True):
        group = [row for row in rows if bool(row["hard"]) == success]
        rng.shuffle(group)
        ordered.extend(group)
    return [ordered[offset::rounds] for offset in range(rounds)]


def patch_step(args, predictions, stage, rows, current_skill, history_note, budget, rules):
    from skillopt.engine.trainer import _normalise_patches
    from .reflection_batches import apply_skill_edits, merge_for_skill, rank_for_skill, reflect

    receipt = stage / "update.json"
    skill_file = stage / "SKILL.md"
    input_sha = digest(current_skill.encode("utf-8"))
    if receipt.exists():
        update = json.loads(receipt.read_bytes())
        content = skill_file.read_bytes()
        if update["input_sha256"] != input_sha or update["output_sha256"] != digest(content):
            raise ValueError(f"Modified round checkpoint: {stage}")
        return content.decode("utf-8"), update["applied"]
    patches = reflect(rows, predictions, stage, history_note, current_skill, workers=args.workers,
                      minibatch_size=args.minibatch, edit_budget=args.edit_budget, seed=args.seed)
    failures, successes = _normalise_patches(patches)
    merged = merge_for_skill(current_skill, failures, successes, workers=args.workers, public_rules=rules)
    ranked = rank_for_skill(current_skill, merged, budget, rules)
    skill, report = apply_skill_edits(current_skill, ranked)
    content = skill.encode("utf-8")
    skill_file.write_bytes(content)
    write_json(receipt, {"merged": merged, "ranked": ranked, "applied": report,
                         "input_sha256": input_sha, "output_sha256": digest(content)})
    return skill, report


def train(args, prepared, destination, fingerprint, *, initial_skill="", history_note=HISTORY_NOTE,
          mode="offline_patch", rounds=1, min_edit_budget=2, public_rules=None):
    import skillopt
    from skillopt.model import configure_openai_compatible, set_optimizer_backend
    from skillopt.model.openai_compatible_backend import reset_token_tracker
    from skillopt.optimizer.scheduler import build_scheduler
    from .reflection_batches import EDIT_PROTOCOL

    checkout = Path(skillopt.__file__).resolve().parents[1]
    if (checkout / ".git").exists():
        revision = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    else:
        from importlib.metadata import distribution
        origin = json.loads(distribution("skillopt").read_text("direct_url.json") or "{}")
        revision = origin.get("vcs_info", {}).get("commit_id", f"package-{skillopt.__version__}")
    settings = {"mode": mode, "skillopt_revision": revision, "edit_protocol": EDIT_PROTOCOL,
                "training_fingerprint": fingerprint, "initial_skill": initial_skill, "selection_gate": False,
                "model": args.model, "endpoint": args.base_url, "seed": args.seed,
                "minibatch": args.minibatch, "edit_budget": args.edit_budget, "workers": args.workers}
    if rounds > 1:
        if not 1 <= min_edit_budget <= args.edit_budget:
            raise ValueError("Minimum edit budget must be between 1 and the maximum edit budget.")
        settings.update(mode="offline_sequential_patch", rounds=rounds, scheduler="cosine",
                        min_edit_budget=min_edit_budget, partition="seeded_outcome_stratified")
        history_note += (" These fixed histories predate the current draft. A recorded success or failure "
                         "describes the historical submission. It does not evaluate the current draft.")
    settings["history_note"] = history_note
    set_optimizer_backend("openai_compatible")
    reset_token_tracker()
    configure_openai_compatible(optimizer_model=args.model, optimizer_base_url=args.base_url,
                                optimizer_api_key=os.getenv("OPENAI_COMPATIBLE_API_KEY", "dummy"),
                                optimizer_max_tokens=16384, optimizer_temperature=0, optimizer_timeout_seconds=1800)
    rows = json.loads((prepared / "rollouts.json").read_bytes())
    manifest = prepared / "manifest.json"
    prepared_rules = json.loads(manifest.read_bytes()).get("skill_rules") if manifest.is_file() else None
    if prepared_rules is not None:
        if public_rules is not None and public_rules not in prepared_rules:
            raise ValueError("Requested rules differ from the prepared benchmark context")
        public_rules = prepared_rules
    if public_rules is None:
        contexts = {row["target_system_prompt"] for row in rows}
        if len(contexts) != 1:
            raise ValueError("Prepared histories must share one public task context")
        public_rules, = contexts
    if not all(public_rules in row["target_system_prompt"] for row in rows):
        raise ValueError("Prepared histories do not contain the current public rules")
    settings["public_rules"] = public_rules
    batches = split_training_rounds(rows, rounds, args.seed)
    scheduler = build_scheduler(mode="cosine", max_lr=args.edit_budget, min_lr=min_edit_budget, total_steps=rounds)
    with training_stage(destination, settings) as stage:
        if stage is None:
            return
        skill = initial_skill
        history_log = []
        for number, batch in enumerate(batches, 1):
            step_dir = stage if rounds == 1 else stage / "rounds" / f"{number:02d}"
            budget = scheduler.step()
            previous_hash = digest(skill.encode("utf-8"))
            if rounds > 1:
                print(f"Round {number}/{rounds}: {len(batch)} histories, at most {budget} edits", flush=True)
            skill, report = patch_step(args, prepared / "predictions", step_dir, batch, skill, history_note, budget, public_rules)
            if rounds > 1:
                history_log.append({"round": number, "training_ids": [row["id"] for row in batch],
                                    "successes": sum(row["hard"] for row in batch), "edit_budget": budget,
                                    "selected_edits": len(report),
                                    "applied_edits": sum(edit["status"].startswith("applied_") for edit in report),
                                    "input_sha256": previous_hash, "output_sha256": digest(skill.encode("utf-8"))})
        if not skill.strip():
            raise RuntimeError("SkillOpt produced an empty final skill.")
        content = skill.encode("utf-8")
        if rounds > 1:
            write_json(stage / "rounds.json", history_log)
            (stage / "SKILL.md").write_bytes(content)


def evaluate(args, adapter, instance, folder):
    from openai import OpenAI
    from skill_experiments.model import Settings, split_response

    frozen = json.loads((folder / "frozen/frozen.json").read_bytes())
    skill = (folder / "frozen/SKILL.md").read_bytes()
    if digest(skill) != frozen["sha256"]:
        raise ValueError(f"Frozen skill changed for {instance}")
    if frozen["settings"].get("public_rules") != skill_rules(adapter, instance):
        raise ValueError("Frozen skill predates the current public rules; train in a fresh output directory")
    source = json.loads((folder / "prepared/manifest.json").read_bytes())
    if (source["environment"], source["instance"], source["fingerprint"]) != (
            args.env, instance, frozen["settings"]["training_fingerprint"]):
        raise ValueError("Frozen skill and benchmark instance do not match")
    destination = folder / "test"
    questions = adapter.questions(instance)
    ids = [q["id"] for q in questions]
    if len(ids) != 12 or len(set(ids)) != 12 or not all(re.fullmatch(r"[A-Za-z0-9_-]+", i) for i in ids):
        raise ValueError(f"Expected twelve distinct official test cases for {instance}")
    run_info = {"environment": args.env, "instance": instance, "model": args.model, "endpoint": args.base_url,
                "data_root": str(adapter.data.resolve()), "skill_sha256": digest(skill),
                "test_inputs_sha256": digest(json.dumps(questions, sort_keys=True).encode())}
    if destination.exists():
        metrics = json.loads((destination / "metrics.json").read_bytes())
        if all(metrics.get(k) == v for k, v in run_info.items()) and metrics["total"] == len(ids):
            return
        raise ValueError(f"Existing evaluation used different inputs: {destination}")
    settings = Settings(model=args.model)
    client = OpenAI(base_url=args.base_url, api_key=os.getenv("OPENAI_COMPATIBLE_API_KEY", "dummy"),
                    timeout=settings.timeout)
    with publish(destination) as stage, client:
        results = []
        for question in questions:
            episode = adapter.session(instance, question)
            messages = episode.messages("skill", skill.decode("utf-8"))
            initial = list(messages)
            steps = []
            for number in range(1, episode.max_calls + 1):
                response = client.chat.completions.create(
                    model=args.model, messages=messages, temperature=settings.temperature, top_p=settings.top_p,
                    max_tokens=8192 if args.env in BOOL else settings.test_tokens, extra_body={"top_k": settings.top_k,
                    "chat_template_kwargs": {"enable_thinking": settings.enable_thinking}})
                raw = response.model_dump()
                _, final, closed = split_response(raw)
                # Current OpenAI-compatible reasoning parsers may name this field "reasoning".
                message = raw["choices"][0]["message"]
                if not closed and isinstance(message.get("reasoning"), str) and "<think>" not in (message["content"] or ""):
                    final, closed = message["content"] or "", True
                transition = episode.step(final, usable=closed and response.choices[0].finish_reason == "stop")
                steps.append({"step": number, "final": final, "finish_reason": response.choices[0].finish_reason,
                              "model": response.model, "usage": raw.get("usage"), **transition})
                if episode.done:
                    break
                observation = transition["observation"]
                feedback = (episode.observation_message(observation) if hasattr(episode, "observation_message")
                            else "Observation:\n" + json.dumps(observation, ensure_ascii=False))
                messages.extend([{"role": "assistant", "content": final}, {"role": "user", "content": feedback}])
            if not episode.done:
                raise RuntimeError(f"Episode exceeded its call budget: {question['id']}")
            grade = episode.grade()
            passed = grade["task_success"] if args.env == "workflow" else grade["success"]
            row = {"id": question["id"], "tested": True, "success": passed, "grade": grade, "model_calls": len(steps),
                   "format_errors": sum(step["parse_error"] is not None for step in steps)}
            case = stage / "cases" / question["id"]
            write_json(case / "episode.json", {"initial_messages": initial, "steps": steps, "result": row})
            results.append(row)
            print(f"eval {instance} {question['id']} {len(results)}/{len(questions)} success={passed}", flush=True)
        correct = sum(r["success"] for r in results)
        metrics = {"correct": correct, "accuracy": correct / len(results),
                   "test_model_calls": sum(row["model_calls"] for row in results)}
        fields = {"pr": ("report_partial_score", "process_rate"),
                  "workflow": ("success_and_optimal", "necessary_output_process_score", "qualified_call_efficiency")}
        for field in fields.get(args.env, ()):
            metrics["mean_" + field] = sum(r["grade"][field] for r in results) / len(results)
        if args.env == "workflow":
            metrics["success_and_optimal"] = sum(r["grade"]["success_and_optimal"] for r in results)
        write_json(stage / "metrics.json", {**run_info, **metrics, "total": len(results), "cases": results,
                   "format_errors": sum(row["format_errors"] for row in results)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["prepare", "train", "eval"])
    parser.add_argument("env", choices=DATA)
    parser.add_argument("--instance", help="Default: all instances of this environment")
    parser.add_argument("--data", type=Path, help="Override this environment's dataset root")
    parser.add_argument("--out", type=Path, help="Output root (separate defaults for single and sequential training)")
    parser.add_argument("--base-url", default=os.getenv("OPENAI_COMPATIBLE_BASE_URL"))
    parser.add_argument("--model", default=os.getenv("OPENAI_COMPATIBLE_MODEL", "Qwen3-4B"))
    parser.add_argument("--minibatch", type=int, default=4)
    parser.add_argument("--edit-budget", type=int, default=4)
    parser.add_argument("--rounds", type=int, default=1, help="Number of disjoint sequential training batches")
    parser.add_argument("--min-edit-budget", type=int, default=2, help="Final cosine budget for sequential training")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if not 1 <= args.rounds <= 20:
        parser.error("rounds must be between 1 and 20")
    if args.rounds > 1 and not 1 <= args.min_edit_budget <= args.edit_budget:
        parser.error("min-edit-budget must be between 1 and edit-budget for sequential training")
    if args.out is None:
        args.out = ROOT / "outputs" / ("skillopt_sequential" if args.rounds > 1 else "skillopt_offline")
    if args.stage != "prepare" and not args.base_url:
        parser.error("Supply the benchmark model endpoint with --base-url or OPENAI_COMPATIBLE_BASE_URL.")
    if min(args.minibatch, args.edit_budget, args.workers) < 1:
        parser.error("minibatch, edit-budget and workers must be positive")
    if args.stage == "train":
        checkout = ROOT / ".deps/SkillOpt"
        if (checkout / "skillopt").is_dir():
            sys.path.insert(0, str(checkout))
    adapter = load_adapter(args.env, args.data or DATA[args.env])
    instances = adapter.instances()
    if args.instance and args.instance not in instances:
        parser.error(f"Unknown instance: {args.instance}")
    for instance in ([args.instance] if args.instance else instances):
        folder = args.out / args.env / instance
        if args.stage == "eval":
            evaluate(args, adapter, instance, folder)
        else:
            fingerprint = prepare(args.env, adapter, instance, folder / "prepared")
            if args.stage == "train":
                train(args, folder / "prepared", folder / "frozen", fingerprint,
                      rounds=args.rounds, min_edit_budget=args.min_edit_budget, public_rules=skill_rules(adapter, instance))
        print(f"{args.stage} {args.env}/{instance} OK", flush=True)


if __name__ == "__main__":
    main()
