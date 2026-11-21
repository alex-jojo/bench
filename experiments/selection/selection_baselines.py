"""Run the paired single-response baselines on three local vLLM replicas."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import ExitStack
import fcntl
import json
import os
import traceback

from experiment import Env, FAMILIES, Model, NAMES, PORTS, PROTOCOL, ROOT, save
from progress import print_summary, summarize


METHODS = ("direct", "given_rules")


def run():
    if PROTOCOL != "selected_ids_v1":
        raise ValueError("This run requires the single-response evaluator")
    logs = ROOT / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    with (logs / "baselines.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        (logs / "selection_baselines.pid").write_text(str(os.getpid()))
        plan = dict(methods=list(METHODS), planned=len(NAMES)*12*len(METHODS), workers=1)
        save(ROOT / "run-plan.json", plan)
        envs = {i: Env(i) for i in NAMES}
        rules = {i: e.rules() for i, e in envs.items()}
        for i, e in envs.items():
            assert rules[i] and len({q["id"] for q in e.tests}) == 12
            for q in e.tests:
                direct = e.messages(q, "direct", "")
                given = e.messages(q, "given_rules", rules[i])
                assert direct[0] == given[0] and json.loads(direct[1]["content"]) == e.question(q)
                assert given[1]["content"].endswith(direct[1]["content"]) and rules[i] in given[1]["content"]
        print("Preflight complete for all 576 paired questions.", flush=True)
        models = {}
        counts = Counter()
        results = []
        failed = []
        with ExitStack() as stack:
            pools = {p:stack.enter_context(ThreadPoolExecutor(max_workers=16)) for p in set(PORTS.values())}
            tasks = {}
            for case in range(12):
                for n in range(1,13):
                    for family in FAMILIES:
                        i = f"{family}{n:02d}"
                        env = envs[i]
                        if i not in models:
                            models[i] = Model(i, env.base)
                        q = env.tests[case]
                        for method in METHODS:
                            context = rules[i] if method == "given_rules" else ""
                            future = pools[PORTS[i]].submit(env.play, method, q, context, models[i])
                            tasks[future] = (i, q["id"], method)
            for future in as_completed(tasks):
                i, case, method = tasks[future]
                try:
                    result = future.result()
                    assert result["protocol"] == PROTOCOL and result["calls"] == 1
                    counts[i[:2]+"/"+method] += 1
                    results.append(result)
                except Exception:
                    failed.append(dict(instance=i, case=case, method=method, error=traceback.format_exc()))
                    save(logs/"baseline-errors.json", failed)
        summary = summarize(results)
        save(logs/"baseline-completion.json", dict(completed=dict(counts), summary=summary, errors=failed))
        print_summary(summary)
        print("Completed", sum(counts.values()), "/", plan["planned"], "errors", len(failed), flush=True)
        if failed or any(counts[f+"/"+m] != 144 for f in FAMILIES for m in METHODS):
            raise SystemExit(1)


if __name__ == "__main__":
    run()
