"""Reproduce the original and next-action Floor Plan evaluation on a local vLLM service."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request
from zipfile import ZipFile

from .protocol import OFFICES, ProtocolOrder
from .repro_service import LOCAL_HTTP, historical_service
from skill_experiments.model import save, split_response

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "evaluations" / "complete_stock"
PROFILE = json.loads((DATA.parent / "v3_complete_stock.json").read_bytes())
SOURCE = json.loads((DATA / "provenance.json").read_bytes())
ERROR_STATUSES = {"invalid_action_format", "invalid_arguments", "unavailable_tool"}


def digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def opening(job):
    variant, office, condition, case = job
    episode = ProtocolOrder(office, case)
    args = ("rules", episode.reference()) if condition == "given_rules" else ()
    messages = episode.messages(*args)
    if variant == "next_action":
        messages[0]["content"] += "\n" + SOURCE["next_action_instruction"]
    return episode, messages


def schedule():
    path = DATA / "schedule.json"
    if sha256(path.read_bytes()).hexdigest() != SOURCE["schedule_sha256"]:
        raise ValueError("Historical schedule checksum mismatch")
    jobs = json.loads(path.read_bytes())
    for variant in ("original", "next_action"):
        openings = []
        for office in OFFICES:
            orders = json.loads((ROOT / "data/evaluation" / office / "QUESTIONS_12.json").read_bytes())
            for q in orders:
                for condition in ("direct", "given_rules"):
                    _, messages = opening((variant, office, condition, q["id"]))
                    body = json.loads(messages[1]["content"])
                    body.pop("tools")
                    body.pop("reference_context", None)
                    if body != q["initial"]:
                        raise ValueError(f"Opening differs from the public work order: {office}/{q['id']}")
                    openings.append([office, condition, q["id"], messages])
        raw = json.dumps(openings, ensure_ascii=False, separators=(",", ":")).encode()
        if sha256(raw).hexdigest() != SOURCE["opening_sha256"][variant]:
            raise ValueError(f"Opening checksum mismatch: {variant}")
    return jobs


def payload(messages, case, turn):
    return dict(PROFILE["request_settings"], messages=messages,
                seed=SOURCE["request_seed_base"] + 100 * int(case[1:]) + turn)


def advance(episode, messages, final, closed, finish):
    receipt = episode.step(final, usable=closed and finish == "stop")["observation"]
    messages.extend([{"role": "assistant", "content": final},
                     {"role": "user", "content": episode.observation_message(receipt)}])
    return receipt


def verify(jobs):
    archive = DATA / "reference.zip"
    if sha256(archive.read_bytes()).hexdigest() != SOURCE["reference_archive_sha256"]:
        raise ValueError("Reference archive checksum mismatch")
    with ZipFile(archive) as z:
        rows = [json.loads(line) for line in z.read("episodes.jsonl").splitlines()]
        writes = [json.loads(line) for line in z.read("request_write_order.jsonl").splitlines()]
    if [r["job"] for r in rows] != jobs:
        raise ValueError("Reference episodes differ from the historical schedule")
    turns = [(idx, n) for idx, row in enumerate(rows) for n in range(1, len(row["turns"]) + 1)]
    if writes != sorted(writes) or sorted((idx, n) for _, idx, n in writes) != turns:
        raise ValueError("Historical request timestamps do not cover all turns")
    counts = Counter()
    groups = {}
    errors = {}
    for r in rows:
        job = r["job"]
        group = groups.setdefault(job[0], {}).setdefault(job[2], Counter())
        episode, messages = opening(job)
        case_counts = Counter()
        for n, t in enumerate(r["turns"], 1):
            if digest(payload(messages, job[3], n)) != t["request_sha256"]:
                raise ValueError(f"Request mismatch at {job} turn {n}")
            counts["requests"] += 1
            if "error" in t:
                if n != len(r["turns"]) or r["grade"] is not None:
                    raise ValueError(f"Unexpected error placement at {job}/{n}")
                errors["/".join(job)] = t["error"]
                continue
            receipt = advance(episode, messages, t["final"], t["closed"], t["finish"])
            if digest(receipt) != t["receipt_sha256"]:
                raise ValueError(f"Receipt mismatch at {job} turn {n}")
            counts["responses"] += 1
            case_counts["calls"] += 1
            case_counts["length_limited_turns"] += t["finish"] == "length"
            case_counts["empty_final_turns"] += not t["final"].strip()
            case_counts["protocol_error_turns"] += receipt["operation"]["status"] in ERROR_STATUSES
        if r["grade"] is not None:
            if not episode.done or episode.grade() != r["grade"]:
                raise ValueError(f"Grade mismatch at {job}")
            counts["graded"] += 1
            group.update(case_counts)
            group.update(completed=1, passed=int(r["grade"]["task_success"]),
                         cases_with_empty_final=int(case_counts["empty_final_turns"] > 0),
                         cases_with_protocol_error=int(case_counts["protocol_error_turns"] > 0))
    ref = SOURCE["reference_results"]
    if groups != ref["groups"] or errors != ref["errors"] or counts["graded"] != ref["completed"]:
        raise ValueError("Replay differs from historical outcome totals")
    return dict(counts, planned=len(jobs), errors=errors)


def play(job, endpoint, out, dispatch):
    variant, office, condition, case = job
    folder = out / variant / "cases" / office / condition / case
    episode, messages = opening(job)
    truncated = 0
    turn = 0
    while not episode.done:
        turn += 1
        body = payload(messages, case, turn)
        save(folder / f"request-{turn:02}.json", body)
        req = Request(endpoint + "/v1/chat/completions", data=json.dumps(body).encode(),
                      headers={"Content-Type": "application/json"})
        for attempt in range(1, 5):
            dispatch(job, turn, attempt)
            try:
                with LOCAL_HTTP.open(req, timeout=1800) as resp:
                    raw = json.load(resp)
                break
            except URLError as exc:
                retry = not isinstance(exc, HTTPError) or exc.code in (429, 502, 503, 504)
                if not retry or attempt == 4:
                    raise
                time.sleep(3 * attempt)
        save(folder / f"response-{turn:02}.json", raw)
        _, final, closed = split_response(raw)
        finish = raw["choices"][0]["finish_reason"]
        receipt = advance(episode, messages, final, closed, finish)
        truncated += finish == "length"
        save(folder / f"step-{turn:02}.json", dict(final=final, closed=closed, finish=finish, receipt=receipt))
    grade = episode.grade()
    save(folder / "grade.json", grade)
    return dict(graded=1, successful=int(grade["task_success"]), optimal=int(grade["success_and_optimal"]),
                calls=turn, truncated=truncated)


def evaluate(jobs, endpoint, out):
    groups, errors = {}, {}
    lock = threading.Lock()
    completed = 0
    with (out / "dispatch.jsonl").open("x", encoding="utf-8", buffering=1) as journal:
        def dispatch(job, turn, attempt):
            with lock:
                journal.write(json.dumps(dict(time_ns=time.time_ns(), job=job, turn=turn, attempt=attempt)) + "\n")

        with ThreadPoolExecutor(max_workers=PROFILE["historical_client_concurrency"]) as pool:
            futures = {pool.submit(play, job, endpoint, out, dispatch): job for job in jobs}
            for future in as_completed(futures):
                job = futures[future]
                g = groups.setdefault("/".join([job[0], job[2]]), Counter())
                try:
                    g.update(future.result())
                except Exception as exc:
                    errors["/".join(job)] = repr(exc)
                completed += 1
                save(out / "progress.json", dict(planned=len(jobs), finished=completed, groups=groups, errors=errors))
    return dict(planned=len(jobs), graded=completed-len(errors), groups=groups, errors=errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--verify", action="store_true", help="Replay all archived outputs on CPU")
    action.add_argument("--smoke", action="store_true", help="Run the first original/next-action pair")
    parser.add_argument("--gpu", default="0", help="Physical NVIDIA GPU index or UUID")
    parser.add_argument("--model", type=Path, help="Historical local Qwen3-4B checkpoint directory")
    parser.add_argument("--port", type=int, help="Listening port (default: a free loopback port)")
    parser.add_argument("--attach-pid", type=int, help="Reuse a matching local vLLM service")
    parser.add_argument("--out", type=Path, help="New output directory")
    args = parser.parse_args()
    jobs = schedule()
    if args.verify:
        print(json.dumps(verify(jobs), indent=2))
        return
    if args.smoke:
        jobs = jobs[:2]
    out = (args.out or Path("results") / datetime.now(timezone.utc).strftime("floor-plan-%Y%m%dT%H%M%S%fZ")).resolve()
    out.mkdir(parents=True, exist_ok=False)
    git = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    manifest = dict(started_utc=datetime.now(timezone.utc).isoformat(), git_commit=git.stdout.strip() or None,
                    profile=PROFILE, reference_run=SOURCE["reference_run"], opening_sha256=SOURCE["opening_sha256"],
                    schedule_sha256=digest(jobs), reference_schedule_file_sha256=SOURCE["schedule_sha256"],
                    workers=PROFILE["historical_client_concurrency"],
                    mode="smoke" if args.smoke else "full", output=str(out))
    save(out / "schedule.json", jobs)
    save(out / "manifest.json", manifest)
    print(out, flush=True)
    with historical_service(args, PROFILE, SOURCE, out) as service:
        manifest["service"] = service
        save(out / "manifest.json", manifest)
        result = evaluate(jobs, service["endpoint"], out)
    result["finished_utc"] = datetime.now(timezone.utc).isoformat()
    save(out / "summary.json", result)
    print(json.dumps(result, indent=2))
    if result["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
