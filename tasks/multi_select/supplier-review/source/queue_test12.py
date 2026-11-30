"""Wait for idle GPU2, then launch exactly one frozen test12 budget run."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback

from .core import Session
from .run_qwen import exchange, idle_guard, initial_messages, validate_health, write
from .run_test12 import compare_initial_requests, counter_from_tokenizer, read


def wait_for_idle(health, starttime, publish, *, transport=exchange, guard=idle_guard,
                  sleeper=time.sleep, starttime_reader=None):
    pid = health["pid"]
    starttime_reader = starttime_reader or (lambda ident: (Path("/proc") / str(ident) / "stat").read_text().split()[21])
    while True:
        status, body = transport("/health")
        current = json.loads(body)
        validate_health(current)
        if status != 200 or current["pid"] != pid or starttime_reader(pid) != starttime:
            raise RuntimeError("resident service changed; manual inspection required")
        try:
            return guard(current)
        except RuntimeError as exc:
            if str(exc) not in ("GPU2 has a foreign process or resident service is absent", "GPU2 service has an established inference connection"):
                raise
            publish("waiting_for_gpu", reason=str(exc), service_pid=pid, service_starttime=starttime)
            sleeper(30)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--compare-to", type=Path, required=True)
    parser.add_argument("--receipt-dir", type=Path, required=True)
    parser.add_argument("--max-steps", type=int, default=12)
    args = parser.parse_args()
    data, out, baseline, receipt = (getattr(args, key).resolve() for key in ("data", "out", "compare_to", "receipt_dir"))
    storage = Path("/media/chenzhipeng/cll/email_classification_env").resolve()
    if not out.is_relative_to(storage) or not receipt.is_relative_to(storage):
        raise ValueError("run and queue records must stay under the media experiment directory")
    if out.exists() or receipt.exists():
        raise FileExistsError("fresh run and queue record directories required; no automatic resume")
    receipt.mkdir(parents=True)
    state = {"pid": os.getpid(), "status": "cpu_preflight", "actual_model_calls": 0,
             "tool_call_budget": args.max_steps, "out": str(out), "data": str(data), "retry": False}

    def publish(status, **fields):
        state.update(status=status, checked_utc=datetime.now(timezone.utc).isoformat(), **fields)
        write(receipt / "QUEUE_STATE.json", state)

    publish("cpu_preflight")
    try:
        status, body = exchange("/health")
        if status != 200:
            raise RuntimeError("GPU2 service health unavailable")
        health = json.loads(body)
        validate_health(health)
        pid = health["pid"]
        starttime = (Path("/proc") / str(pid) / "stat").read_text().split()[21]
        write(receipt / "service_health.json", health)
        write(receipt / "BUDGET_COMPARISON.json", compare_initial_requests(data, baseline, args.max_steps))
        counter = counter_from_tokenizer()
        preflight = []
        rows = [json.loads(x) for x in (data / "public/test/questions.jsonl").read_bytes().splitlines()]
        for row in rows:
            case = read(data / "private/cases" / (row["id"] + ".json"))
            count = counter(initial_messages(Session(case, budget=args.max_steps), "given"))
            if count + 4096 > health["max_model_len"]:
                raise ValueError("context budget exceeded for " + row["id"])
            preflight.append({"id": row["id"], "input_tokens": count, "output_budget": 4096, "fits": True})
        write(receipt / "CPU_PREFLIGHT.json", {"passed": True, "cases": preflight, "model_calls": 0})
        gate = wait_for_idle(health, starttime, publish)
        if out.exists():
            raise FileExistsError("result appeared while queued; do not duplicate it")
        command = [sys.executable, "-u", "-B", "-m", "parallel_review_env.run_test12", "--data", str(data),
                   "--out", str(out), "--max-steps", str(args.max_steps), "--compare-to", str(baseline)]
        publish("starting_child", reason=None)
        with (receipt / "driver.log").open("xb") as log:
            child = subprocess.Popen(command, cwd=Path(__file__).resolve().parent.parents[3],
                                     env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"},
                                     stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
        write(receipt / "CHILD_LAUNCH.json", {"pid": child.pid, "argv": command, "idle_guard": gate,
                                             "created_utc": datetime.now(timezone.utc).isoformat(), "retries": 0})
        publish("running", child_pid=child.pid)
        returncode = child.wait()
        if returncode != 0 or not (out / "ARCHIVE.json").exists():
            publish("child_failed_no_retry", child_returncode=returncode)
            raise RuntimeError("child failed; inspect raw artifacts without retry")
        completion = read(out / "COMPLETE.json")
        publish("complete", child_returncode=returncode, completion=completion)
    except Exception:
        write(receipt / "FATAL.json", {"error": traceback.format_exc(), "retry": False})
        if state["status"] != "child_failed_no_retry":
            publish("fatal_no_retry")
        raise


if __name__ == "__main__":
    main()
