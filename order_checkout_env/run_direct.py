"""Submit every OD test order independently to the idle local Qwen endpoints."""
import argparse
import json
import os
import subprocess
import threading
import traceback
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
from order_checkout_env import OrderEnvironment, list_instances
from order_checkout_env.environment import DATA_DIR, SYSTEM
from skill_experiments.model import HttpTransport, RecordedModel, Settings, hashes, save
from skill_experiments.tokenization import input_tokens
from transformers import AutoTokenizer

SETTINGS = Settings(**json.loads((ROOT / "skill_experiments/configs/mail_mixed.json").read_bytes())["settings"])
results = {}
lock = threading.Lock()

def now():
    return datetime.now(timezone.utc).isoformat()

def summary(status):
    scores = {s: {"completed": 0, "correct": 0, "invalid": 0} for s in list_instances()}
    for (s, _), r in results.items():
        scores[s]["completed"] += 1
        scores[s]["correct"] += int(r["correct"])
        scores[s]["invalid"] += int(r["error"] is not None)
    correct = sum(v["correct"] for v in scores.values())
    return {"status": status, "updated_at": now(), "total": 144, "completed": len(results), "correct": correct,
            "invalid": sum(v["invalid"] for v in scores.values()), "per_instance": scores,
            "accuracy": correct / len(results) if results else None}

def prepare(sid, qid):
    session = OrderEnvironment(sid, qid, "direct")
    obs = session.observation()
    assert set(obs) == {"task", "order", "options"}
    return session, obs, session.messages()

def main(out, endpoints):
    cases = [(s, json.loads(line)["id"]) for s in list_instances() for line in
             (DATA_DIR / "instances" / s / "public" / "test12.jsonl").read_bytes().splitlines()]
    assert len(set(cases)) == len(cases) == 144
    tok = AutoTokenizer.from_pretrained(str(ROOT / "storage/models/Qwen3-4B"), local_files_only=True, trust_remote_code=False)
    counts = {}
    for s, q in cases:
        _, _, ms = prepare(s,q)
        key = ms[1]["content"]
        if key not in counts:
            counts[key] = input_tokens(tok, ms)
    assert len(counts) == json.loads((DATA_DIR / "suite.json").read_bytes())["distinct_test_inputs"]
    transports = []
    for ep in endpoints:
        t = HttpTransport({"test":ep}, SETTINGS)
        health = t.check(["test"], {"test":SETTINGS.test_tokens})["test"]
        assert health["model"] == SETTINGS.model
        transports.append(t)
    save(out / "manifest.json", {"condition":"direct", "started_at":now(), "pid":os.getpid(), "system":SYSTEM,
         "settings":asdict(SETTINGS), "dataset_sha256":hashes(DATA_DIR), "endpoints":endpoints,
         "service_health":[t.health for t in transports], "requests":144, "unique_visible_orders":len(counts),
         "grading":"Exact option text in final answer; incomplete or invalid final is wrong."})
    save(out / "summary.json",summary("running"))

    def lane(index):
        ep = endpoints[index]
        for s,q in cases[index::len(endpoints)]:
            session,obs,ms = prepare(s,q)
            episode = out / "episodes" / s / q
            engine = RecordedModel(episode, SETTINGS, lambda m:counts[m[1]["content"]], transports[index],
                                   actual=True, endpoints={"test":ep})
            g = engine.generate(ms, SETTINGS.test_tokens, {"endpoint":"test","condition":"direct","instance":s,"case":q})
            pred = g.final.strip()
            error = None
            if not g.closed or g.finish != "stop":
                error = "incomplete_output"
            elif pred not in obs["options"]:
                error = "invalid_option"
            correct = session.submit(pred)["label_correct"] if error is None else False
            row = {"instance":s,"case":q,"condition":"direct","predicted":pred if error is None else None,
                   "correct":correct,"error":error,"gpu":ep["gpu_index"],"completion_tokens":g.raw["usage"]["completion_tokens"],
                   "finished_at":now()}
            save(episode / "score.json",row)
            with lock:
                results[s,q] = row
                save(out / "summary.json",summary("running"))

    with ThreadPoolExecutor(max_workers=len(endpoints)) as executor:
        lanes = [executor.submit(lane,k) for k in range(len(endpoints))]
        for f in lanes:
            f.result()
    assert len(results) == 144
    save(out / "scores.jsonl","".join(json.dumps(results[k],ensure_ascii=False)+"\n" for k in cases))
    save(out / "summary.json",summary("complete"))
    print(json.dumps(summary("complete"),ensure_ascii=False),flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="new directory for this English evaluation")
    parser.add_argument("--endpoints", type=Path, default=os.environ.get("BENCH_ORDER_ENDPOINTS"),
                        help="Local JSON file with an array of base_url, gpu_index and gpu_uuid records")
    args = parser.parse_args()
    if args.endpoints:
        endpoints = json.loads(args.endpoints.read_bytes())
    else:
        endpoints = []
        for gpu in (3, 8):
            uuid = subprocess.check_output(["nvidia-smi", "-i", str(gpu), "--query-gpu=uuid",
                                            "--format=csv,noheader"], text=True).strip()
            endpoints.append({"gpu_index": gpu, "gpu_uuid": uuid,
                              "base_url": f"http://127.0.0.1:{18000 + gpu}/v1"})
    if not isinstance(endpoints, list) or not endpoints:
        parser.error("The endpoint file must contain at least one endpoint")
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    try:
        main(out, endpoints)
    except BaseException:
        save(out / "failure.txt",traceback.format_exc())
        save(out / "summary.json",summary("failed"))
        raise
