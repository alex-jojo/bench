"""Merge twenty frozen per-trajectory skills with one Qwen call, then evaluate."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import tempfile
from threading import Event, Thread
from time import monotonic

from offline_skill_pyramid.mail import CONFIG as MAIL_CONFIG, PREPARED as MAIL_PREPARED, current_adapter, mail_groups
from .__main__ import load_config
from .adapters import create_adapter, read
from .model import ContextLimit, HttpTransport, IncompleteSkill, Settings, save
from .pipeline import Pipeline
from .tokenization import input_tokens


CONDITION = "qwen_merge20"
MEDIA = (Path(__file__).resolve().parents[1] / "storage").resolve()
RESULTS = MEDIA / "bench_runs"
PYRAMID = MEDIA / "skill_pyramid"
ENGLISH_SEEDS = PYRAMID / "english_seeds_v1"
MODEL_PATH = MEDIA / "models/Qwen3-4B"
PROMPT = Path(__file__).with_name("qwen_merge20_prompt.txt")
ENVIRONMENTS = {
    "mail_mixed": "MX01",
    "puzzle": "P01",
    "pr01_suite": "PR01",
    "workflow_dependency": "W01",
}
GPU8 = {
    "base_url": "http://127.0.0.1:18008/v1",
    "gpu_index": 8,
    "gpu_uuid": "GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8",
}


def log(message):
    print(message, flush=True)


def digest(body):
    return hashlib.sha256(body).hexdigest()


def select_groups(prepared, environment, *, selection=None):
    receipt = read(prepared / "PREPARED.json")
    if receipt["schema"] != "offline_skill_pyramid_prepared_v1":
        raise ValueError("Unsupported frozen skill receipt")
    environments = ENVIRONMENTS if environment == "all" else (environment,)
    groups = []
    for name in environments:
        matches = [group for group in receipt["groups"] if group["environment"] == name]
        if selection is not None:
            keys = receipt["merge20_selections"][selection]
            matches = [group for group in matches if group["key"] in keys]
        ready = [group for group in matches if group["status"] == "ready"]
        skipped = [group["instance"] for group in matches if group["status"] != "ready"]
        if skipped:
            log(f"[SOURCE] {name} excluded by receipt: {', '.join(skipped)}")
        if not ready:
            raise ValueError(f"No ready frozen skill set for {name}")
        groups.extend(sorted(ready, key=lambda group: group["instance"]))
    return groups, receipt["prepared_hashes"]


def merge_input(prepared, hashes, group, system):
    env, instance = group["environment"], group["instance"]
    key = f"{env}/{instance}"
    if group["key"] != key or group["group_path"] != f"groups/{key}" or group["skill_count"] != 20:
        raise ValueError(f"Invalid frozen source group: {key}")
    skill_text_dir = group.get("skill_text_dir", "originals")
    if skill_text_dir not in {"originals", "english"} or (skill_text_dir == "english" and env != "mail_mixed"):
        raise ValueError(f"Invalid frozen skill directory for {key}")
    originals = prepared / group["group_path"] / skill_text_dir
    prefix = "R" if env in {"pr01_suite", "workflow_dependency"} else "H"
    names = [f"{prefix}{n:02}.md" for n in range(1, 21)]
    if sorted(path.name for path in originals.glob("*.md")) != names:
        raise ValueError(f"Expected exactly twenty original skills: {key}")

    parts, sources = [], []
    for name in names:
        path = originals / name
        body = path.read_bytes()
        sha = digest(body)
        relative = path.relative_to(prepared).as_posix()
        if sha != hashes.get(relative) or not body.strip():
            raise ValueError(f"Frozen skill is empty or differs from its receipt: {path}")
        parts.append((path.stem, body.decode("utf-8")))
        sources.append({"id": path.stem, "path": str(path), "sha256": sha})
    # Retrieval uses only the verified source paths and never sends this message.
    public = frozen_group_context(group) if system else ""
    return merge_messages(key, parts, system, public_context=public), sources


def frozen_group_context(group):
    from . import bool_protocol
    env, instance = group["environment"], group["instance"]
    if env == "order_checkout":
        from order_checkout_env.environment import LABELS
        return bool_protocol.learning_context("OD", options=LABELS)
    adapter = evaluation_adapter(group)
    if env == "mail_mixed":
        if adapter.bool_protocol:
            return bool_protocol.learning_context("MX", options=bool_protocol.PRIORITIES)
        return adapter.text("test_system_direct.txt").split("# Shared public task structure and feedback semantics", 1)[1].strip()
    if env == "puzzle":
        from state_prediction_env.puzzle_prompts import merge_context
        return merge_context(adapter.root(instance))
    if env == "workflow_dependency":
        return json.dumps(adapter.public_interface(), ensure_ascii=False, indent=2)
    if env == "pr01_suite":
        return adapter.prompts.EXECUTION_INTERFACE
    raise ValueError(f"Unknown frozen group: {env}")


def merge_messages(key, parts, system, *, public_context):
    if public_context:
        system = (system.rstrip() + "\n\n### Public task rules\n\n" + public_context
                  + "\n\nThese rules describe the task the skill will guide. Return one Markdown skill.")
    sections = [f"## Source {ident}\n\n{text}" for ident, text in parts]
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": f"Instance: {key}\n\n" + "\n\n".join(sections)},
    ]


def evaluation_adapter(group):
    env, instance = group["environment"], group["instance"]
    if env == "mail_mixed":
        config = load_config(MAIL_CONFIG)
        return create_adapter(env, config["data"], config.get("prompt_dir"))
    if env == "pr01_suite":
        if group["version"] != "approved_AF_10success_10failure_short_ids_20261109":
            raise ValueError("PR seeds must match the A–F native-ID twelve-instance suite")
        config = load_config(Path(__file__).with_name("configs") / "pr01_af_twelve.example.json")
        adapter = create_adapter(env, config["data"], config.get("prompt_dir"))
        if instance not in adapter.instances():
            raise ValueError(f"PR seed instance is absent from the current suite: {instance}")
        return adapter
    if env == "puzzle":
        config = load_config(Path(__file__).with_name("configs") / "puzzle.json")
        return create_adapter(env, config["data"], config.get("prompt_dir"))
    if env == "workflow_dependency":
        from workflow_dependency_env.adapter import SuiteAdapter

        return SuiteAdapter(MEDIA / "workshop/suites/w01_suite12_four_gpu6_20261109_v1/data")
    raise ValueError(f"Unsupported merge environment: {env}")


class TerminalTransport:
    def __init__(self, http, key):
        self.http, self.key = http, key
        self.cases = {}

    def __call__(self, payload, metadata):
        case = metadata.get("case")
        label = f"{self.key} {metadata['phase']}"
        if case:
            label += f" {self.cases[case]}/{len(self.cases)} {case} step={metadata['step']}"
        started = monotonic()
        finished = Event()

        def heartbeat():
            while not finished.wait(15):
                log(f"[WAIT] {label} {monotonic() - started:.0f}s")

        log(f"[CALL] {label}")
        thread = Thread(target=heartbeat, daemon=True)
        thread.start()
        try:
            response = self.http(payload, metadata)
        finally:
            finished.set()
            thread.join()
        log(f"[RESPONSE] {label} {monotonic() - started:.1f}s")
        return response


def run_instance(group, folder, messages, sources, settings, counter, http):
    env, instance = group["environment"], group["instance"]
    adapter = evaluation_adapter(group)
    transport = TerminalTransport(http, group["key"])
    evaluator = Pipeline(adapter, folder, settings, counter, transport,
                         instances=(instance,), actual=True, endpoints=http.endpoints)
    model = evaluator.model
    save(folder / "SOURCE_SKILLS.json", {"source_run": group["source_run"], "skills": sources})
    if env == "mail_mixed":
        save(folder / "EVALUATION_INPUT.json", {"data": str(adapter.data), "split": "test12",
            "questions_sha256": digest((adapter.root(instance) / "test12/public/questions.jsonl").read_bytes())})
    try:
        generated = model.generate(messages, settings.extraction_tokens, {
            "endpoint": "extraction", "condition": CONDITION, "instance": instance, "phase": "merge",
        })
        try:
            skill = generated.skill()
        except IncompleteSkill as exc:
            return {"status": "skipped_incomplete_merge", "reason": str(exc)}
        save(folder / "SKILL.md", skill)
        save(folder / "FROZEN.json", {"sha256": digest(skill.encode("utf-8")), "merge_model_calls": 1})
        log(f"[SKILL] {folder / 'SKILL.md'}")

        questions = adapter.questions(instance)
        transport.cases = {question["id"]: n for n, question in enumerate(questions, 1)}
        try:
            for question in questions:
                model.preflight(adapter.session(instance, question).messages("skill", skill),
                                settings.test_tokens)
        except ContextLimit as exc:
            return {"status": "skipped_context_limit", "reason": str(exc), "planned": len(questions)}

        if env == "workflow_dependency":
            from workflow_dependency_env.runner import Runner

            workflow = Runner(adapter, model, folder, {
                "instances": (instance,), "conditions": (CONDITION,),
            })
            metrics = workflow.evaluate(instance, CONDITION, folder, "skill", skill)
            workflow.results[instance] = {CONDITION: metrics}
            workflow.aggregate()
        else:
            metrics = evaluator.evaluate(instance, CONDITION, folder, "skill", skill)
        if (folder / "SKILL.md").read_bytes() != skill.encode("utf-8"):
            raise RuntimeError("Frozen skill changed during evaluation")
        return metrics
    finally:
        save(folder / "CALL_LEDGER.json", model.calls)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("environment", choices=("all", *ENVIRONMENTS))
    parser.add_argument("--all-ready", action="store_true",
                        help="use all ready instances in the frozen source receipt")
    parser.add_argument("--check-only", action="store_true",
                        help="check source hashes, token budgets, evaluation inputs and service health")
    parser.add_argument("--offline-check", action="store_true",
                        help="verify sources and tokenizer budgets without contacting the service")
    parser.add_argument("--mail-prepared", type=Path, default=MAIL_PREPARED,
                        help="verified core12 training skill collection for all twelve MX instances")
    parser.add_argument("--endpoint-config", type=Path,
                        help="JSON with base_url, gpu_index and gpu_uuid for the shared local service")
    args = parser.parse_args()

    inputs = []
    for env in (ENVIRONMENTS if args.environment == "all" else (args.environment,)):
        if env == "mail_mixed":
            root = args.mail_prepared.resolve()
            groups, hashes = mail_groups(current_adapter(load_config(MAIL_CONFIG)), root)
        else:
            root = ENGLISH_SEEDS / env / "prepared"
            groups, hashes = select_groups(root, env, selection="all_ready" if args.all_ready else "first")
        inputs.extend((group, root, hashes) for group in groups)
    checking = args.check_only or args.offline_check
    settings = Settings(timeout=7200)
    endpoint = read(args.endpoint_config) if args.endpoint_config else GPU8
    endpoints = {phase: endpoint for phase in ("extraction", "test")}
    http = HttpTransport(endpoints, settings)
    log("[PREFLIGHT] Loading the local Qwen tokenizer")
    if not args.offline_check:
        http.check(endpoints, {"extraction": settings.extraction_tokens, "test": settings.test_tokens})
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True, trust_remote_code=False)

    def counter(messages):
        return input_tokens(tokenizer, messages)

    system = PROMPT.read_text(encoding="utf-8")
    requests = []
    for group, root, hashes in inputs:
        messages, sources = merge_input(root, hashes, group, system)
        tokens = counter(messages)
        if tokens + settings.extraction_tokens > settings.context_window:
            raise ContextLimit(f"{group['key']}: {tokens}+{settings.extraction_tokens}>{settings.context_window}")
        log(f"[SOURCE] {group['key']} 20 skills, {tokens} merge input tokens")
        requests.append((group, messages, sources))
        if checking:
            instance = group["instance"]
            adapter = evaluation_adapter(group)
            questions = adapter.questions(instance)
            for question in questions:
                test_tokens = counter(adapter.session(instance, question).messages("none", ""))
                if test_tokens + settings.test_tokens > settings.context_window:
                    raise ContextLimit(f"{group['key']}/{question['id']}: initial test input exceeds context")
            log(f"[CHECK] {group['key']} {len(questions)} test cases")
    if checking:
        log(f"[CHECK COMPLETE] {len(requests)} instances; zero model calls")
        return

    root = Path(tempfile.mkdtemp(prefix=f"{CONDITION}_{args.environment}_", dir=RESULTS))
    log(f"[OUTPUT] {root}")
    save(root / "RUN_MANIFEST.json", {
        "condition": CONDITION,
        "settings": asdict(settings),
        "endpoint": endpoint,
        "prepared_by_environment": {group["environment"]: str(root) for group, root, _ in inputs},
        "groups": [group["key"] for group, _, _ in inputs],
    })
    results = {}
    for number, (group, messages, sources) in enumerate(requests, 1):
        key = group["key"]
        folder = root / key
        log(f"[INSTANCE] {number}/{len(requests)} {key}")
        save(root / "progress.json", {"status": "running", "current": key,
                                      "complete": len(results), "total": len(requests)})
        try:
            result = run_instance(group, folder, messages, sources, settings, counter, http)
        except (Exception, KeyboardInterrupt) as exc:
            save(root / "progress.json", {"status": "interrupted" if isinstance(exc, KeyboardInterrupt) else "failed",
                                           "current": key, "error": str(exc)})
            raise
        results[key] = result
        save(folder / "RESULT.json", result)
        save(root / "RESULTS.json", results)
        log(f"[RESULT] {key} {json.dumps(result, ensure_ascii=False)}")
    complete = sum(result["status"] == "complete" for result in results.values())
    status = "complete" if complete == len(results) else "complete_with_skips"
    save(root / "progress.json", {"status": status, "complete": complete, "total": len(results)})
    log(f"[{status.upper()}] {complete}/{len(results)} instances | {root / 'RESULTS.json'}")


if __name__ == "__main__":
    main()
