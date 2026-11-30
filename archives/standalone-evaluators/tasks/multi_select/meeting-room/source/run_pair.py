"""Run and replay the two baselines for a selected meeting venue."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import time
from urllib.request import build_opener, ProxyHandler, Request

from experiments.process_rewards import ProcessScore, response_action, save_jsonl
from .core import INSTANCES, Room, data_for, grade, messages, questions
from .verify import verify


CONDITIONS = ("direct", "given_rules")
SETTINGS = dict(model="Qwen3-4B", temperature=0.6, top_p=0.95, top_k=20, max_tokens=4096,
                chat_template_kwargs={"enable_thinking": True}, n=1)


def request(url, data=None):
    body = None if data is None else json.dumps(data).encode()
    req = Request(url, data=body, headers={"Content-Type": "application/json"})
    with build_opener(ProxyHandler({})).open(req, timeout=1200) as response:
        return json.load(response)


def save(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def apply_response(room, conversation, response):
    final, usable = response_action(response)
    event = room.step(final if usable else None)
    conversation.extend([{"role": "assistant", "content": final},
                         {"role": "user", "content": "Observation\n" + json.dumps(event)}])
    return event


def episode(url, output, condition, case, *, instance="MR01", single_step=True, audit=False):
    case_id = case["id"]
    path = output / condition / (case_id + ".jsonl")
    path.parent.mkdir(exist_ok=True)
    room = Room(case["initial_on"])
    scorer = ProcessScore.for_case(instance, case, data_for(instance))
    conversation = messages(case, condition, instance, single_step=single_step)
    invalid = truncated = 0
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []
    archived_count = len(records)
    upgrade = False
    while room.status == "open":
        payload = {**SETTINGS, "seed": 180000 + 100 * int(case_id[1:]) + room.calls, "messages": list(conversation)}
        turn = room.calls
        if turn < archived_count:
            record = records[turn]
            assert record["request"] == payload
            response = record["response"]
            event = apply_response(room, conversation, response)
            assert event == record["event"]
            scored = scorer.annotate(record)
            upgrade |= scored != record
            records[turn] = scored
        else:
            if audit:
                raise ValueError(f"Incomplete replay: {condition}/{case_id}")
            response = request(url + "/v1/chat/completions", payload)
            assert response["model"] == SETTINGS["model"]
            event = apply_response(room, conversation, response)
            scored = scorer.annotate({"request": payload, "response": response, "event": event})
            with path.open("a", encoding="utf-8") as log:
                log.write(json.dumps(scored) + "\n")
            records.append(scored)
        invalid += not event["ok"]
        truncated += response["choices"][0]["finish_reason"] == "length"
    assert room.calls == len(records)
    if upgrade:
        save_jsonl(path, records)
    return {"id": case_id, "condition": condition, "calls": room.calls, "status": room.status,
            "invalid_calls": invalid, "truncated_calls": truncated, "final_on": sorted(room.on), **scorer.summary()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--instance", choices=INSTANCES, default="MR01")
    parser.add_argument("--audit-only", action="store_true")
    args = parser.parse_args()
    output = args.output
    output.mkdir(parents=True, exist_ok=True)
    instance = args.instance
    checks = verify(instance)
    cases = questions(instance)
    single_step = True
    config_file = output / "config.json"
    if config_file.exists():
        saved = json.loads(config_file.read_text(encoding="utf-8"))
        if saved["instance"] != instance:
            parser.error(f"This output directory already contains episodes for {saved['instance']}.")
        single_step = saved.get("single_step_protocol", False)
    jobs = [(condition, case) for case in cases for condition in CONDITIONS]
    if not args.audit_only:
        models = request(args.url + "/v1/models")["data"]
        assert any(model["id"] == SETTINGS["model"] for model in models)
        config = {"model_service": models, "settings": SETTINGS, "instance": instance, "workers": args.workers,
                  "single_step_protocol": single_step,
                  "seed": "180000 + 100 * case number + zero-based turn", "verification": checks}
        save(output / "config.json", config)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(episode, args.url, output, c, q, instance=instance, single_step=single_step)
                       for c, q in jobs]
            for future in as_completed(futures):
                row = future.result()
                print(time.strftime("%H:%M:%S"), row["condition"], row["id"], row["status"], row["calls"], flush=True)
    answers = json.loads((data_for(instance) / "private/answers.json").read_text())
    results = []
    for cond, case in jobs:
        row = episode(args.url, output, cond, case, instance=instance, single_step=single_step, audit=True)
        room = Room(row["final_on"])
        room.status = row["status"]
        target = answers[row["id"]]
        results.append({**row, "target": target, **grade(room, target)})
    summary = {}
    for cond in CONDITIONS:
        rows = [row for row in results if row["condition"] == cond]
        summary[cond] = {"episodes": len(rows), "exact": sum(r["task_success"] for r in rows),
                         "mean_partial": sum(r["partial_score"] for r in rows) / len(rows),
                         "calls": sum(r["calls"] for r in rows), "invalid_calls": sum(r["invalid_calls"] for r in rows),
                         "truncated_calls": sum(r["truncated_calls"] for r in rows)}
    save(output / "RESULTS.json", {"model": SETTINGS["model"], "instance": instance,
                                  "replays_verified": len(results), "summary": summary, "episodes": results})
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
