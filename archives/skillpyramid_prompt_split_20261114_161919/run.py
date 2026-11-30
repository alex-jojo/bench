"""Run one official offline SkillPyramid suite on its assigned GPU."""
import argparse
from datetime import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import traceback
from zoneinfo import ZoneInfo

import english_driver as driver
from creation_inputs import AUTHORING_PROTOCOL, authoring_rules
from offline_skill_pyramid import english_inputs
from offline_skill_pyramid import UPSTREAM_COMMIT as REVISION
from offline_skill_pyramid.bridge import BUILD_PROTOCOL, build, build_summary, verify_build
from offline_skill_pyramid.core import upstream

BENCH = driver.ROOT
UPSTREAM = BENCH / "baselines/upstream/skill_pyramid"
WEIGHTS = Path(os.environ.get("BENCH_MODEL_PATH", BENCH / "storage/models/Qwen3-4B"))
SUITES = {
    "puzzle": ("P", 3),
    "pr01_suite": ("PR", 6),
    "workflow_dependency": ("W", 8),
}


def read(path):
    return json.loads(path.read_bytes())


def write(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    os.replace(tmp, path)


def now():
    return datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds")


def progress(root, phase, **fields):
    entry = {"at": now(), "pid": os.getpid(), "phase": phase, **fields}
    write(root / "state.json", entry)
    print(json.dumps(entry, ensure_ascii=False), flush=True)


def reuse_build(previous, folder, task):
    """Reuse only the independent, completed training-skill tree of this instance."""
    source = previous / "groups" / task["item"]["instance"] / "build"
    receipt_path = source / "BUILD_RECEIPT.json"
    if not receipt_path.is_file():
        return None
    receipt = read(receipt_path)
    verify_build(receipt, task["item"]["instance"], task["seed"], source)
    pyramid = Path(receipt["pyramid_dir"])
    write(folder / "REUSED_BUILD.json", {"receipt": str(receipt_path), "pyramid": str(pyramid),
                                        "receipt_sha256": hashlib.sha256(receipt_path.read_bytes()).hexdigest()})
    return receipt


def inputs(env, *, check_gpu=True, gpu=None):
    prefix, default_gpu = SUITES[env]
    gpu = default_gpu if gpu is None else gpu
    if check_gpu:
        actual = subprocess.check_output(["nvidia-smi", "-i", str(gpu), "--query-gpu=uuid", "--format=csv,noheader"], text=True).strip()
        if not actual.startswith("GPU-") or os.environ.get("CUDA_VISIBLE_DEVICES") != actual:
            raise RuntimeError(f"Unexpected GPU binding for {env}: {actual}")
    pin = subprocess.check_output(["git", "-C", str(UPSTREAM), "rev-parse", "HEAD"], text=True).strip()
    if pin != REVISION:
        raise RuntimeError(f"Unexpected upstream revision {pin}")
    tasks = []
    for n in range(1, 13):
        iid = f"{prefix}{n:02}"
        item = driver.item_for(env,iid)
        seed = driver.seed(env,iid)
        adapter = driver.adapter_for(item)
        questions = list(adapter.questions(iid))
        form = 'Q' if env=='pr01_suite' else 'T'
        ids = [f'{form}{q:02}' for q in range(1,13)]
        if sorted(q['id'] for q in questions)!=ids:
            raise ValueError(f'{env}/{iid}: expected 12 formal questions')
        for question in questions:
            driver.verified_public(adapter,item,question)
        tasks.append({'item':item,'seed':str(seed),'question_ids':ids,
                      'seed_status':'ready_legacy' if iid=='W12' else 'ready'})
    return tasks


def checked_run(path, env):
    manifest = read(Path(path) / 'MANIFEST.json')
    if any(manifest.get(k) != v for k, v in BUILD_PROTOCOL.items()):
        raise ValueError(f"Incompatible SkillPyramid build protocol at {path}. Use a fresh run directory.")
    if (manifest.get('input_protocol') != driver.PROTOCOL or manifest.get('environment') != env
            or (env == 'pr01_suite' and manifest.get('authoring_protocol') != AUTHORING_PROTOCOL)
            or manifest.get('public_snapshot_sha256') != driver.PUBLIC_SHA or manifest.get('seed_index_sha256') != driver.SEED_SHA):
        raise ValueError(f'Resuming or reusing builds requires a matching English-edition run: {path}')


def main(args):
    root = args.output.resolve(strict=True)
    lock = (root / "run.lock").open("a")
    fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    gpu = SUITES[args.env][1] if args.gpu is None else args.gpu
    uuid = os.environ.get("CUDA_VISIBLE_DEVICES")
    if (root / 'MANIFEST.json').exists():
        checked_run(root, args.env)
    elif (root / 'groups').exists():
        raise ValueError('An existing run without an English input manifest cannot be resumed')
    if args.builds_from:
        checked_run(args.builds_from, args.env)
    tasks = inputs(args.env, check_gpu=not args.check, gpu=gpu)
    progress(root, "preflight_passed", gpu=gpu, instances=len(tasks), seeds=240, tests=144)
    write(root / "MANIFEST.json", {"environment": args.env, "gpu": gpu, "gpu_uuid": uuid,
          "weights": str(WEIGHTS), "upstream": str(UPSTREAM), "revision": REVISION, **BUILD_PROTOCOL,
          "model_transport": "in_process_transformers", "model_api_calls": False,
          "language": "en", "authoring_protocol": AUTHORING_PROTOCOL,
          "creation_prompt": "English public domain context and observation, frozen retrieval query and action space",
          "settings": {"context": 32768, "build_create_tokens": 16384, "answer_tokens": 4096,
                       "temperature": 0.6, "top_p": 0.95, "top_k": 20, "thinking": True},
          "planned": 144, "tasks": tasks, "driver": str(Path(driver.__file__).resolve()),
          "input_protocol": driver.PROTOCOL, "public_snapshot_sha256": driver.PUBLIC_SHA, "seed_index_sha256": driver.SEED_SHA,
          "gpu_binding_checked": not args.check,
          "prior_build_source": str(args.builds_from) if args.builds_from else None,
          "source_hashes": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (*Path(__file__).parent.glob("*.py"), Path(english_inputs.__file__))}})
    if args.check:
        return
    api = upstream(UPSTREAM)
    from evaluate_native import evaluate_instance
    from local_inference import LocalModel
    progress(root, "loading_local_model", gpu=gpu)
    model = LocalModel(WEIGHTS, root, gpu, uuid)
    results = {}
    for task in tasks:
        iid = task["item"]["instance"]
        adapter = driver.adapter_for(task["item"])
        model.public_rules = adapter.public_rules(iid)
        model.authoring_rules = authoring_rules(adapter, task["item"])
        folder = root / "groups" / iid
        folder.mkdir(parents=True, exist_ok=True)
        receipt_path = folder / "build" / "BUILD_RECEIPT.json"
        reused_path = folder / "REUSED_BUILD.json"
        if receipt_path.is_file():
            receipt = verify_build(read(receipt_path), iid, task["seed"], receipt_path.parent)
        elif reused_path.is_file():
            record = read(reused_path)
            path = Path(record["receipt"])
            if hashlib.sha256(path.read_bytes()).hexdigest() != record["receipt_sha256"]:
                raise ValueError(f"{iid}: reused build receipt changed")
            receipt = verify_build(read(path), iid, task["seed"], path.parent)
        else:
            if (folder / "cases").exists() or (folder / "INSTANCE_RESULT.json").exists():
                raise ValueError(f"{iid}: cached evaluation has no completed build receipt")
            receipt = reuse_build(args.builds_from, folder, task) if args.builds_from else None
            if receipt is None:
                progress(root, "building", instance=iid, completed_groups=len(results), gpu=gpu)
                receipt = build(iid, task["seed"], folder, model, UPSTREAM)
        progress(root, "evaluating", instance=iid, completed_groups=len(results), gpu=gpu)
        result = evaluate_instance(item=task["item"], api=api, pyramid=receipt["pyramid_dir"],
                      native_config=receipt["config_path"], local_model=model, output=folder)
        results[iid] = {k:v for k,v in result.items() if k != "cases"}
        results[iid]["pyramid_build"] = build_summary(receipt)
        write(root / "RESULTS.json", results)
    tested = sum(s["tested"] for s in results.values())
    correct = sum(s["correct"] for s in results.values())
    skipped = sum(s["skipped"] for s in results.values())
    if tested + skipped != 144:
        raise RuntimeError("Missing case records")
    summary = dict(tested=tested, correct=correct, accuracy=correct/tested if tested else None, skipped=skipped, planned=144)
    for name in ("mean_report_partial_score", "mean_necessary_output_process_score"):
        if any(name in v for v in results.values()) and tested:
            summary[name] = sum(v[name]*v["tested"] for v in results.values() if v["tested"])/tested
    if args.env == "workflow_dependency":
        summary["success_and_optimal"] = sum(v["success_and_optimal"] for v in results.values())
    write(root / ("PARTIAL.json" if skipped else "COMPLETE.json"), summary)
    progress(root, "partial" if skipped else "complete", **summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("env", choices=SUITES)
    parser.add_argument("output", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--gpu", type=int, help="Physical GPU index for the device exposed by CUDA_VISIBLE_DEVICES")
    parser.add_argument("--builds-from", type=Path)
    args = parser.parse_args()
    try:
        main(args)
    except Exception as exc:
        progress(args.output, "failed", error=repr(exc), traceback=traceback.format_exc())
        raise
