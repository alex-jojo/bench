"""Run the company-specific paired baselines and independently replay the saved model responses."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path

from experiments.process_rewards import ProcessScore, save_jsonl
from meeting_room_env.run_pair import CONDITIONS, SETTINGS, apply_response, request, save
from .core import COMPANIES, data_for, Letter, grade, messages, read_rows


def episode(output, case, condition, url, company="OL01"):
    path = output / condition / (case["id"] + ".jsonl")
    path.parent.mkdir(exist_ok=True, parents=True)
    records = read_rows(path) if path.exists() else []
    archived_count = len(records)
    upgrade = False
    scorer = ProcessScore.for_case(company, case, data_for(company))
    conversation = messages(case, condition, company)
    letter = Letter()
    invalid = truncated = 0
    while letter.status == "open":
        turn = letter.calls
        payload = {**SETTINGS, "seed": 180000 + 100 * int(case["id"][1:]) + turn,
                   "messages": list(conversation)}
        if turn < archived_count:
            saved = records[turn]
            assert saved["request"] == payload
            response = saved["response"]
        elif url is None:
            raise ValueError(f"Incomplete replay in {path} at turn {turn+1}")
        else:
            response = request(url + "/v1/chat/completions", payload)
        assert response["model"] == SETTINGS["model"]
        event = apply_response(letter, conversation, response)
        if turn < archived_count:
            assert event == saved["event"]
            scored = scorer.annotate(saved)
            upgrade |= scored != saved
            records[turn] = scored
        else:
            scored = scorer.annotate(dict(request=payload, response=response, event=event))
            with path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(scored) + "\n")
            records.append(scored)
        invalid += not event["ok"]
        truncated += response["choices"][0]["finish_reason"] == "length"
    assert letter.calls == len(records)
    if upgrade:
        save_jsonl(path, records)
    return letter, dict(id=case["id"], condition=condition, status=letter.status, calls=letter.calls,
                        invalid_calls=invalid, truncated_calls=truncated, sections=letter.draft,
                        letter=letter.render(), **scorer.summary())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--url")
    mode.add_argument("--score", action="store_true")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--company", choices=COMPANIES, default="OL01")
    args = parser.parse_args()
    data = data_for(args.company)
    output = args.output
    output.mkdir(parents=True, exist_ok=True)
    config = output / "config.json"
    if config.exists() and json.loads(config.read_text(encoding="utf-8"))["company"] != args.company:
        parser.error("Output directory belongs to another company.")
    jobs = [(case, cond) for case in read_rows(data / "public/test/questions.jsonl") for cond in CONDITIONS]
    if args.url:
        models = request(args.url + "/v1/models")["data"]
        assert any(m["id"] == SETTINGS["model"] for m in models)
        save(output / "config.json", dict(company=args.company, settings=SETTINGS, workers=args.workers,
                                          endpoint=args.url, models=models))
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            tasks = [pool.submit(episode, output, case, cond, args.url, args.company) for case, cond in jobs]
            for task in as_completed(tasks):
                _, row = task.result()
                print(row["condition"], row["id"], row["status"], row["calls"], flush=True)
        return
    answers = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
    results = []
    for case, cond in jobs:
        letter, row = episode(output, case, cond, None, args.company)
        results.append({**row, **grade(letter, answers[case["id"]])})
    summary = {}
    for cond in CONDITIONS:
        group = [r for r in results if r["condition"] == cond]
        summary[cond] = dict(tested=len(group), exact=sum(r["task_success"] for r in group),
                             selection_exact=sum(r["selection_exact"] for r in group),
                             mean_partial=sum(r["partial_score"] for r in group)/len(group),
                             invalid_calls=sum(r["invalid_calls"] for r in group))
    save(output / "RESULTS.json", dict(company=args.company, model=SETTINGS["model"], replays_verified=len(results),
                                       summary=summary, episodes=results))
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
