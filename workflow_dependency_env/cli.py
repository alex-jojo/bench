"""Explicit preflight/run/audit entry points for the current native environment."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import re
import sys
import zipfile
from urllib.parse import urlparse

from skill_experiments.model import HttpTransport, RecordedModel, Settings, save
from .adapter import SuiteAdapter
from .instances import instances as available_instances
from .runner import CONDITIONS, Runner, audit_run, correct_rules, now, read, require, sha

POLICY = {"allow_foreign_processes": True, "minimum_free_with_foreign_mib": 4096,
          "sole_service_cache_floor_mib": 3072, "post_response_yield_seconds": 2,
          "wait_seconds": 15, "max_resource_wait_seconds": 3600}


def phases(config):
    return ["test"] + (["extraction"] if any(c.startswith("qwen_") or c == "trace2skill" for c in config["conditions"]) else [])


def load_config(path):
    path = Path(path).resolve()
    config = read(path)
    allowed = {"data", "out", "model_path", "endpoints", "settings", "instances", "conditions", "resource_policy",
               "upstream", "trace_max_calls"}
    require(not set(config) - allowed, "Unknown configuration keys: " + str(set(config) - allowed))
    for key in ("data", "out", "model_path"):
        require(isinstance(config.get(key), str) and config[key], "Configure an explicit " + key)
        config[key] = str((path.parent / config[key]).resolve())
    settings = Settings(**config.get("settings", {}))
    require(settings.enable_thinking, "This runner requires native Thinking boundaries")
    require(max(settings.test_tokens, settings.individual_tokens, settings.extraction_cap(["trace2skill"])) < settings.context_window,
            "Output budgets must leave input context space")
    config["settings"] = asdict(settings)
    for name, known in (("instances", available_instances()), ("conditions", CONDITIONS)):
        values = config.get(name, list(known))
        require(isinstance(values, list) and values and len(set(values)) == len(values) and set(values) <= set(known),
                "Invalid selected " + name)
        # Always retain the established instance/condition order, even for a subset.
        config[name] = [v for v in known if v in values]
    if "trace2skill" in config["conditions"] or "upstream" in config:
        require(isinstance(config.get("upstream"), str) and config["upstream"], "Configure the pinned Trace2Skill upstream path")
        config["upstream"] = str((path.parent / config["upstream"]).resolve())
    config.setdefault("trace_max_calls", 200)
    require(type(config["trace_max_calls"]) is int and config["trace_max_calls"] > 0, "trace_max_calls must be a positive integer")
    policy = config.get("resource_policy", {})
    require(not set(policy) - POLICY.keys(), "Unknown resource policy")
    config["resource_policy"] = {**POLICY, **policy}
    for key, value in config["resource_policy"].items():
        if key == "allow_foreign_processes":
            require(type(value) is bool, "allow_foreign_processes must be boolean")
        else:
            require(type(value) in (int, float) and value >= 0, "Invalid resource policy: " + key)
    require(config["resource_policy"]["wait_seconds"] > 0, "Resource polling interval must be positive")
    for phase in phases(config):
        endpoint = config.get("endpoints", {}).get(phase, {})
        require(set(endpoint) == {"base_url", "gpu_index", "gpu_uuid", "service_source"}, "Configure endpoint " + phase)
        url = urlparse(endpoint["base_url"])
        require(url.scheme == "http" and url.hostname in ("localhost", "127.0.0.1", "::1") and url.port
                and url.username is None and not url.query and not url.fragment and url.path.rstrip("/") == "/v1",
                "Use an explicit local /v1 model service URL")
        require(type(endpoint["gpu_index"]) is int and endpoint["gpu_index"] >= 0 and endpoint["gpu_uuid"].startswith("GPU-"),
                "Configure the physical GPU index and UUID")
        endpoint["service_source"] = str((path.parent / endpoint["service_source"]).resolve())
    out, data = Path(config["out"]), Path(config["data"])
    require(not out.is_relative_to(data) and not data.is_relative_to(out), "Output and dataset directories must be separate")
    require(not out.is_relative_to(Path(__file__).resolve().parent), "Output cannot be inside environment source")
    return config


def validate_data(config):
    adapter, files = SuiteAdapter(config["data"]), []
    data = adapter.data
    require(set(config["instances"]) <= set(adapter.instances()), "Dataset lacks selected instances")
    files += [data / "public/INDEX.json", data / "public/TRAINING_SHARED.json"]
    counts = {}
    for iid in config["instances"]:
        rows, questions = adapter.training(iid), adapter.questions(iid)
        directory = data / "public/instances" / iid
        require(sha(directory / "TRAINING20.jsonl") == read(directory / "TRAINING_CONTRACT.json")["trajectory_sha256"]
                and len(rows) == 20 and sum(adapter.success(r) for r in rows) == 10, "Invalid training contract")
        ids = [r["id"] for r in rows]
        qids = [q["id"] for q in questions]
        task_ids = [t["id"] for t in read(data / "private" / iid / "TEST_TASKS.json")]
        require(len(task_ids) == len(set(task_ids)) and set(task_ids) == set(qids), "Test task/question IDs differ")
        for values in (ids, qids):
            require(values and len(values) == len(set(values)) and all(re.fullmatch(r"[A-Za-z0-9_-]+", v) for v in values),
                    "Dataset IDs must be unique safe filenames")
        for q in questions:
            adapter.session(iid, q)  # Validates current mechanism before any service/model request.
        files += [data / "public/instances" / iid / name for name in ("TRAINING20.jsonl", "TRAINING_CONTRACT.json")]
        files += [data / "evaluation" / iid / "QUESTIONS_12.json"]
        files += [data / "private" / iid / name for name in ("MECHANISM.json", "TEST_TASKS.json")]
        key = data / "private" / iid / "ANSWER_KEY.json"
        if key.exists():
            files.append(key)
        counts[iid] = {"training": len(rows), "questions": len(questions)}
    return adapter, files, counts


def manifest(config, config_path, data_files):
    import skill_experiments.model as model
    import skill_experiments.tokenization as tokenization
    package = Path(__file__).resolve().parent
    files = list(package.glob("*.py")) + list((package / "configs").glob("*.json"))
    from skill_experiments import induction_prompts
    files.append(Path(induction_prompts.__file__))
    files += [Path(model.__file__), Path(tokenization.__file__), Path(model.__file__).parent / "__init__.py", Path(config_path)]
    if "trace2skill" in config["conditions"]:
        from .trace2skill import runtime_sources
        files += runtime_sources(config)
    model_root = Path(config["model_path"])
    # Tokenizer assets only; no model weight copies or hashing on every call.
    files += [p for p in model_root.iterdir() if p.is_file() and
              (p.name.startswith(("tokenizer", "vocab", "merges", "special_tokens", "added_tokens", "chat_template"))
               or p.name == "config.json")]
    # Keep file symlink paths so retargeting a dataset link is also detected.
    return {str(p.absolute()): sha(p) for p in sorted(set(files + data_files))}


def verify_manifest(frozen):
    for path, digest in frozen.items():
        require(sha(path) == digest, "Preflight source/data/tokenizer changed: " + path)


def real_counter(model_path):
    from transformers import AutoTokenizer
    from skill_experiments.tokenization import input_tokens
    tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
    return lambda messages: input_tokens(tokenizer, messages)


def token_checks(adapter, config, counter):
    from skill_experiments.public_rules import with_public_rules
    settings, report = config["settings"], {}
    trace_settings = Settings(**settings)
    def record(kind, messages, budget):
        count = counter(messages)
        require(type(count) is int and count > 0 and count + budget <= settings["context_window"], "Context overflow: " + kind)
        report.setdefault(kind, []).append(count)
    for iid in config["instances"]:
        if "trace2skill" in config["conditions"]:
            for row in adapter.training(iid):
                record("trace2skill_analysis", with_public_rules(adapter.analysis_messages(row), adapter.public_rules(iid)),
                       trace_settings.trace_budget("analysis/" + adapter.training_id(row)))
        if "qwen_one" in config["conditions"]:
            record("whole_induction", adapter.induction_messages(iid), settings["extraction_tokens"])
        if "qwen_twenty" in config["conditions"]:
            for row in adapter.training(iid):
                record("individual_induction", adapter.induction_messages(iid, row["id"]), settings["individual_tokens"])
        for condition, kind, context in (("none", "none", ""), ("given_rules", "rules", correct_rules(adapter, iid))):
            if condition not in config["conditions"]:
                continue
            for q in adapter.questions(iid):
                ep = adapter.session(iid, q)
                messages = ep.messages(kind, context)
                record(condition, messages, settings["test_tokens"])
                for _ in range(ep.max_calls - 1):
                    final = json.dumps({"action": {"name": "inspect", "arguments": {"work_order_id": ep.task["work_order_id"]}}})
                    result = ep.step(final)
                    messages.extend([{"role": "assistant", "content": final},
                                     {"role": "user", "content": ep.observation_message(result["observation"])}])
                    if ep.done:
                        break
                record(condition + "_inspect_history", messages, settings["test_tokens"])
    return {"summary": {kind: {"count": len(rows), "min_input": min(rows), "max_input": max(rows)} for kind, rows in report.items()},
            "generated_skill_contexts_checked_at_runtime": True, "all_runtime_histories_checked_before_every_request": True}


def preflight(config_path, receipt_path):
    from .runtime_guard import snapshot
    config = load_config(config_path)
    require(not Path(config["out"]).exists(), "Choose a new output directory; no resume or overwrite")
    require(not Path(receipt_path).resolve().is_relative_to(Path(config["out"])), "Keep preflight receipt outside output")
    adapter, files, counts = validate_data(config)
    frozen = manifest(config, config_path, files)
    require(str(Path(receipt_path).resolve()) not in frozen, "Preflight receipt cannot overwrite an input")
    for root in (config["data"], config["model_path"], Path(__file__).resolve().parent):
        require(not Path(receipt_path).resolve().is_relative_to(Path(root)), "Keep preflight receipt outside data/model/source")
    counter = real_counter(config["model_path"])
    tokens = token_checks(adapter, config, counter)
    snapshots = {phase: snapshot(config, phase) for phase in phases(config)}
    verify_manifest(frozen)
    result = {"passed": True, "at": now(), "new_model_calls": 0, "config_path": str(Path(config_path).resolve()),
              "config": config, "frozen_inputs": frozen, "dataset_counts": counts, "tokenizer_checks": tokens,
              "service_pins": {p: s["identity"] for p, s in snapshots.items()}, "service_snapshots": snapshots}
    save(receipt_path, result)
    return {"passed": True, "new_model_calls": 0, "receipt": str(Path(receipt_path).resolve()), "dataset_counts": counts, **tokens}


def execute(config_path, receipt_path):
    from .runtime_guard import GuardedTransport, snapshot
    config, receipt = load_config(config_path), read(receipt_path)
    require(receipt["passed"] is True and receipt["config"] == config and
            receipt["config_path"] == str(Path(config_path).resolve()), "Run needs a matching passed preflight receipt")
    verify_manifest(receipt["frozen_inputs"])
    adapter, _, _ = validate_data(config)
    for phase in phases(config):
        snapshot(config, phase, receipt["service_pins"][phase])
    counter, out = real_counter(config["model_path"]), Path(config["out"])
    # Atomic directory creation is the run lock. A failed/uncertain run remains for inspection.
    out.mkdir(parents=True, exist_ok=False)
    save(out / "CONFIG.json", config)
    save(out / "PREFLIGHT.json", receipt)
    save(out / "RUN_STATE.json", {"state": "running", "started_at": now(), "no_resume_or_generation_retry": True})
    try:
        verify = lambda: verify_manifest(receipt["frozen_inputs"])
        transport = GuardedTransport(HttpTransport(config["endpoints"], Settings(**config["settings"])),
                                     config, receipt["service_pins"], out, verify)
        model = RecordedModel(out, Settings(**config["settings"]), counter, transport, actual=True, endpoints=config["endpoints"])
        model.before_generate = verify
        Runner(adapter, model, out, config).run()
        verify()
        audit = audit_run(adapter, out, config)
        archive = out / "evidence.zip"
        with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as target:
            for file in sorted(out.rglob("*")):
                if file.is_file() and file != archive and file.name != "RUN_STATE.json":
                    target.write(file, file.relative_to(out).as_posix())
        save(out / "RUN_STATE.json", {"state": "complete", "finished_at": now(), "audit": audit,
                                     "archive_sha256": sha(archive), "no_resume_or_generation_retry": True})
        return audit
    except BaseException as exc:
        save(out / "FATAL.json", {"at": now(), "error": type(exc).__name__ + ": " + str(exc),
                                   "no_retry_or_resume": True, "preserved_first_responses": True})
        save(out / "RUN_STATE.json", {"state": "failed_or_uncertain_no_retry", "at": now()})
        raise


def audit_output(out):
    out = Path(out)
    state = read(out / "RUN_STATE.json")
    require(state["state"] == "complete", "Only a completed run can pass the final audit")
    require(sha(out / "evidence.zip") == state["archive_sha256"], "Evidence archive changed")
    receipt, config = read(out / "PREFLIGHT.json"), read(out / "CONFIG.json")
    require(receipt["config"] == config, "Saved configuration changed")
    verify_manifest(receipt["frozen_inputs"])
    return audit_run(SuiteAdapter(config["data"]), out, config)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("preflight", "run"):
        child = sub.add_parser(command)
        child.add_argument("--config", required=True, type=Path)
        child.add_argument("--receipt", required=True, type=Path)
    child = sub.add_parser("audit")
    child.add_argument("--out", required=True, type=Path)
    training = sub.add_parser("build-training", help="Export runner-native scripted training logs")
    training.add_argument("--out", required=True, type=Path, help="Destination ZIP file")
    training.add_argument("--edition", choices=("released", "revised-w12"), default="released")
    args = parser.parse_args(argv)
    try:
        if args.command == "build-training":
            from dependency_trajectories.release import FAMILIES, generate
            family = "workshop" if args.edition == "released" else "workshop_revised"
            content = generate(family, FAMILIES[family])
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("xb") as archive:
                archive.write(content)
            result = {"file": str(args.out), "instances": FAMILIES[family]}
        elif args.command == "audit":
            result = audit_output(args.out)
        elif args.command == "preflight":
            result = preflight(args.config, args.receipt)
        else:
            result = execute(args.config, args.receipt)
        print(json.dumps(result, ensure_ascii=False), flush=True)
        return 0
    except Exception as exc:
        print(type(exc).__name__ + ": " + str(exc), file=sys.stderr, flush=True)
        return 1
