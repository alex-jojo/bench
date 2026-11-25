"""Run two independent, paired conditions and save complete model transcripts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import urllib.request

from skill_experiments.model import split_response
from .installation import Episode, messages
from .install_dataset import cases_for
from .install_profiles import INSTANCES

SETTINGS = dict(model="Qwen3-4B", temperature=0.6, top_p=0.95, top_k=20, stream=False,
                chat_template_kwargs={"enable_thinking": True}, max_tokens=4096)


def write(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def run_episode(job):
    url, out, case, condition = job
    folder = out / condition / case["work_order_id"]
    folder.mkdir(parents=True)
    ep = Episode(case)
    history = messages(case, condition)
    turns = []
    while not ep.done:
        number = len(turns) + 1
        body = dict(SETTINGS, messages=history)
        write(folder / f"request-{number}.json", body)
        req = urllib.request.Request(url + "/v1/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=7200) as reply:
            raw = json.load(reply)
        write(folder / f"response-{number}.json", raw)
        if raw["model"] != SETTINGS["model"]:
            raise RuntimeError("Unexpected model")
        _, final, closed = split_response(raw)
        finish = raw["choices"][0]["finish_reason"]
        output = final if closed and finish == "stop" else ""
        observation = ep.step(output)
        turns.append({"model_action": output, "finish": finish, "closed": closed, "observation": observation})
        write(folder / "turns.json", turns)
        history.extend([{"role": "assistant", "content": output},
                        {"role": "user", "content": json.dumps(observation)}])
    row = dict(condition=condition, case=case["work_order_id"], calls=len(turns), **ep.grade)
    write(folder / "grade.json", row)
    print(condition, case["work_order_id"], row["terminal_cause"] or "accepted", len(turns), flush=True)
    return row


def paired_jobs(url, out, instances):
    return [(url, out, case, mode) for index, case in enumerate(cases_for(instances))
            for mode in (("direct", "given_rules") if index % 2 == 0 else ("given_rules", "direct"))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--instances", nargs="+", choices=INSTANCES, default=INSTANCES)
    args = parser.parse_args()
    with urllib.request.urlopen(args.url + "/health", timeout=15) as r:
        health = json.load(r)
    if health.get("model") != SETTINGS["model"] or health.get("status") != "ready":
        raise RuntimeError(f"Unexpected endpoint: {health}")
    jobs = paired_jobs(args.url, args.out, args.instances)
    args.out.mkdir(parents=True, exist_ok=False)
    files = sorted(Path(__file__).parent.glob("*.py"))
    write(args.out / "run.json", {"instances": args.instances, "settings": SETTINGS, "health": health, "workers": args.workers,
                                  "endpoint": args.url, "source_sha256": {
                                      p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}})
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(run_episode, jobs))
    write(args.out / "results.json", rows)


if __name__ == "__main__":
    main()
