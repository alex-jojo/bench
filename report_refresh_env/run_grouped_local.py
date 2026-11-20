"""Grade grouped work orders locally, using an SSH inference-only worker."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import shlex
import subprocess

from .grouped import GroupedSuite
from .run_direct import save, summary, turn_batches


def run(args):
    suite = GroupedSuite()
    questions = suite.questions(args.instance)
    episodes = {q["id"]: suite.session(args.instance, q) for q in questions}
    reference = ("rules", suite.reference(args.instance, "workshop")) if args.condition == "given_rules" else ()
    histories = {case: ep.messages(*reference) for case, ep in episodes.items()}
    args.out.mkdir(parents=True, exist_ok=False)
    if reference:
        save(args.out / "rules.json", {"kind": reference[0], "content": reference[1]})
    save(args.out / "progress.json", summary(episodes))
    bench = args.bench.rstrip("/")
    remote = ["env", "PYTHONPATH=" + bench, "PYTHONDONTWRITEBYTECODE=1",
              "PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True", bench + "/.venv/bin/python",
              "-B", "-u", args.worker, "--model", bench + "/storage/models/Qwen3-4B", "--settings",
              bench + "/workflow_dependency_env/configs/run.example.json", "--gpu", str(args.gpu),
              "--seed", str(args.seed)]
    ssh = ["ssh", "-T", "-p", str(args.port), "-o", "BatchMode=yes", "-o", "ServerAliveInterval=20",
           "-o", "ServerAliveCountMax=6", args.host, shlex.join(remote)]
    with (args.out / "worker.log").open("w", encoding="utf-8") as log:
        proc = subprocess.Popen(ssh, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log,
                                encoding="utf-8")
        try:
            header = proc.stdout.readline()
            if not header:
                raise RuntimeError("Worker failed to initialize. See worker.log")
            manifest = json.loads(header)
            inputs = suite.artifacts() + [Path(__file__), Path(__file__).with_name("model_worker.py")]
            manifest.update(order_set=suite.order_set(args.instance), instance=args.instance,
                            condition=args.condition, batch_size=args.batch_size,
                            fixture_hashes={str(p.relative_to(Path(__file__).parent)): sha256(p.read_bytes()).hexdigest()
                                            for p in inputs})
            save(args.out / "manifest.json", manifest)
            for turn, pending in turn_batches(episodes, args.batch_size):
                for case in pending:
                    save(args.out / case / f"request-{turn:02}.json", histories[case])
                # Send only actor-visible messages. Transitions, grades and reference plans remain local.
                proc.stdin.write(json.dumps([histories[c] for c in pending], ensure_ascii=True) + "\n")
                proc.stdin.flush()
                line = proc.stdout.readline()
                if not line:
                    raise RuntimeError("Worker exited during generation. See worker.log")
                records = json.loads(line)
                if len(records) != len(pending):
                    raise RuntimeError("Worker returned a different batch size")
                for case, rec in zip(pending, records):
                    ep = episodes[case]
                    detail = ep.step(rec["final"], usable=rec["usable"])
                    save(args.out / case / f"step-{turn:02}.json", {**rec, "transition": detail})
                    histories[case].extend([{"role": "assistant", "content": rec["final"]},
                        {"role": "user", "content": ep.observation_message(detail["observation"])}])
                save(args.out / "progress.json", summary(episodes))
                print(f"Round {turn}: {len(pending)} responses", flush=True)
        finally:
            proc.stdin.close()
            proc.stdout.close()
            code = proc.wait()
    if code:
        raise RuntimeError(f"SSH worker exited with code {code}")

    finish(args.out, suite, args.instance, questions, episodes, reference)


def finish(directory_root, suite, instance, questions, episodes, reference):
    statuses = Counter()
    for q in questions:
        case = q["id"]
        directory = directory_root / case
        replay = suite.session(instance, q)
        history = replay.messages(*reference)
        for index, path in enumerate(sorted(directory.glob("step-*.json")), 1):
            if history != json.loads((directory / f"request-{index:02}.json").read_bytes()):
                raise ValueError(f"Prompt replay mismatch on {case}, call {index}")
            rec = json.loads(path.read_bytes())
            step = replay.step(rec["final"], usable=rec["usable"])
            if rec["transition"] != step:
                raise ValueError(f"Action replay mismatch on {case}, call {index}")
            statuses[step["observation"]["operation"]["status"]] += 1
            history.extend([{"role": "assistant", "content": rec["final"]},
                            {"role": "user", "content": replay.observation_message(step["observation"])}])
        if replay.grade() != episodes[case].grade():
            raise ValueError(f"Grade replay mismatch on {case}")
        save(directory / "grade.json", replay.grade())
    result = summary(episodes)
    result.update(status="complete", order_set=suite.order_set(instance), instance=instance,
                  replay_verified=True, model_calls=sum(statuses.values()), action_statuses=dict(statuses))
    save(directory_root / "results.json", result)
    print(f"Complete: {result['successful']}/{result['total']}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, default=22)
    parser.add_argument("--bench", required=True)
    parser.add_argument("--worker", required=True)
    parser.add_argument("--gpu", required=True, type=int)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--instance", default="R01")
    parser.add_argument("--condition", required=True, choices=("direct", "given_rules"))
    parser.add_argument("--seed", type=int, default=20261117)
    parser.add_argument("--batch-size", type=int, default=12)
    run(parser.parse_args())
