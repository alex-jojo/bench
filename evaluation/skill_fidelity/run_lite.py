"""Prepare, run or recheck a findings-only skill fidelity batch."""
import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
from uuid import uuid4

from .lite import EFFORT, PROTOCOL, score
from .lite_batch import MODEL, encode, identity, load, prepare, report, request_for, verified, write
from .prepare import digest


def judge(request, cwd):
    """Use the same isolated, text-only Codex transport as the frozen v3 run."""
    cmd = [os.environ.get("CODEX_APP_RUNTIME_CLI_PATH") or "codex", "exec", "--ignore-user-config",
           "--ephemeral", "--skip-git-repo-check", "-m", MODEL, "-s", "read-only"]
    for option in (f'model_reasoning_effort="{EFFORT}"', 'forced_login_method="chatgpt"',
                   "project_doc_max_bytes=0", "features.shell_tool=false", "features.apps=false",
                   "features.plugins=false", "features.multi_agent=false", 'web_search="disabled"'):
        cmd.extend(["-c", option])
    env = {k: v for k, v in os.environ.items() if k not in {
        "OPENAI_API_KEY", "CODEX_API_KEY", "OPENAI_BASE_URL", "CODEX_THREAD_ID", "CODEX_SESSION_ID"}}
    proc = subprocess.run([*cmd, "--json", "-"], cwd=cwd, env=env, input=request,
                          capture_output=True, timeout=2400)
    thread, usage, message, error, finished = None, None, None, None, False
    for line in proc.stdout.splitlines():
        if not line.strip():
            continue
        event = json.loads(line)
        kind = event["type"]
        if kind == "thread.started":
            thread = event["thread_id"]
        elif kind == "turn.completed":
            usage, finished = event.get("usage"), True
        elif kind in ("error", "turn.failed"):
            error = event.get("error") or event.get("message") or kind
        elif kind == "item.completed":
            item = event["item"]
            if item["type"] == "agent_message":
                message = item["text"]
            elif item["type"] != "reasoning":
                raise RuntimeError("Unexpected tool use during review")
    if proc.returncode or error or not finished or not message:
        raise RuntimeError(str(error or proc.stderr.decode(errors="replace")[-600:] or "Missing model response"))
    return message, {"thread_id": thread, "usage": usage}


def review(root, job, prompt, stop, attempts, cwd):
    key = job["key"]
    request = request_for(job, prompt)
    for attempt in range(1, attempts + 1):
        if stop.is_set():
            break
        token = uuid4().hex
        audit = root / "attempts" / key / (token + ".json")
        receipt = {**identity(job, prompt), "attempt": attempt, "attempt_id": token}
        try:
            raw, metadata = judge(request, cwd)
        except (OSError, subprocess.SubprocessError, RuntimeError, ValueError, KeyError) as exc:
            stop.set()  # Do not spend the remaining batch on a transport or provider failure.
            write(audit, {**receipt, "error": str(exc)})
            return None
        receipt.update(metadata, completed=datetime.now(timezone.utc).isoformat())
        write(root / "raw" / key / (token + ".txt"), raw.encode())
        try:
            result = json.loads(raw)
            score(job["case"], result)
        except (TypeError, ValueError, KeyError) as exc:
            write(audit, {**receipt, "error": str(exc)})
            continue
        data = encode(result)
        receipt["result_sha256"] = digest(data)
        write(audit, receipt)
        write(root / "results" / (key + ".json"), data)
        write(root / "receipts" / (key + ".json"), receipt)
        return verified(root, job, prompt)
    return None


def run(root, workers=24, attempts=3, *, offline=False):
    if offline:
        return _run(root, workers, attempts, offline=True)
    # Keep a second launcher from submitting the same pending units. Closing
    # the handle also releases the lock if a batch exits unexpectedly.
    with (root / "batch.lock").open("a+b") as guard:
        try:
            if os.name == "nt":
                import msvcrt
                guard.seek(0)
                msvcrt.locking(guard.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError("Could not lock batch. Check for an active worker.") from exc
        return _run(root, workers, attempts, offline=False)


def _run(root, workers, attempts, *, offline):
    jobs, prompt = load(root)
    done = {key: verified(root, job, prompt) for key, job in jobs.items()
            if (root / "receipts" / (key + ".json")).is_file()}
    if offline:
        report(root, jobs, done)
        print(f"Verified {len(done)}/{len(jobs)} reviews.")
        return len(done) == len(jobs)

    def progress(status):
        info = dict(status=status, model=MODEL, reasoning_effort=EFFORT, review_protocol=PROTOCOL,
                    verified=len(done), total=len(jobs), workers=workers, max_attempts=attempts)
        write(root / "progress.json", info)
        if os.environ.get("CODEX_EXPERIMENT_ID"):
            tracker = Path.home() / ".local/share/codex-experiment-monitor/track.py"
            subprocess.run([sys.executable, str(tracker), "progress", "--done", str(len(done)),
                            "--total", str(len(jobs)), "--detail", f"{MODEL} {EFFORT} / {PROTOCOL} / {status}"],
                           check=True)

    if len(done) == len(jobs):
        report(root, jobs, done)
        progress("complete")
        return True
    stop = Event()
    progress("running")
    with TemporaryDirectory(dir=root) as cwd, ThreadPoolExecutor(max_workers=workers) as pool:
        pending = {pool.submit(review, root, job, prompt, stop, attempts, cwd): key
                   for key, job in jobs.items() if key not in done}
        try:
            for future in as_completed(pending):
                result = future.result()
                if result is not None:
                    done[pending[future]] = result
                    progress("running")
        finally:
            stop.set()
    report(root, jobs, done)
    complete = len(done) == len(jobs)
    progress("complete" if complete else "needs_review")
    return complete


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(required=True, dest="action")
    prep = subs.add_parser("prepare", help="Create a fresh batch offline")
    prep.add_argument("directory", type=Path)
    prep.add_argument("--source", type=Path, help="Existing v3 batch with manifest.json and inputs/")
    prep.add_argument("--key", action="append", default=[], help="Select a unit, repeat for a subset")
    check = subs.add_parser("report", help="Validate saved receipts and rebuild CSVs offline")
    check.add_argument("directory", type=Path)
    execute = subs.add_parser("run", help="Submit pending units to GPT using the signed-in Codex CLI")
    execute.add_argument("directory", type=Path)
    execute.add_argument("--workers", type=int, default=24)
    execute.add_argument("--max-attempts", type=int, default=3)
    args = parser.parse_args()
    if args.action == "prepare":
        count = prepare(args.directory, args.source, args.key)
        print(f"Prepared {count} lite inputs offline. No model requests sent.")
        return 0
    if args.action == "report":
        return 0 if run(args.directory, offline=True) else 1
    if min(args.workers, args.max_attempts) < 1:
        parser.error("Workers and attempts must be positive")
    return 0 if run(args.directory, args.workers, args.max_attempts) else 1


if __name__ == "__main__":
    raise SystemExit(main())
