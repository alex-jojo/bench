"""Generate queued paired baseline responses on spare replicas for the primary scorer."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from pathlib import Path
from urllib.request import urlopen
import hashlib
import json
import sys

from experiment import Env, Model, NAMES, PORTS, PROTOCOL, ROOT, compact, stable_seed


def cache_case(env, model, question, method):
    phase = f"{PROTOCOL}/{method}/test/{question['id']}"
    messages = env.messages(question, method, env.rules() if method=="given_rules" else "")
    seed = stable_seed(f"{env.inst}/{question['id']}/0")
    key = hashlib.sha256(compact([phase, messages, 4096, seed]).encode()).hexdigest()
    dest = env.base/"calls"/key
    if dest.exists():
        return "primary"
    model.generate(messages,4096,{"phase":phase,"paired_seed":seed})
    staged = model.group/"calls"/key
    # Publish the complete, unedited request-response pair regardless of the
    # answer. If the primary already owns this request, its files take precedence.
    dest.parent.mkdir(parents=True,exist_ok=True)
    try:
        staged.rename(dest)
    except OSError:
        if dest.exists():
            return "overlap"
        raise
    return "cached"


def main():
    from collections import Counter
    ports=(18820,18822)
    instances=[i for i in NAMES if PORTS[i]==18821]
    for p in ports:
        with urlopen(f"http://127.0.0.1:{p}/v1/models",timeout=5) as response:
            assert json.load(response)["data"][0]["id"]=="Qwen3-4B"
    with ExitStack() as stack:
        pools={p:stack.enter_context(ThreadPoolExecutor(max_workers=16)) for p in ports}
        jobs=[]
        for index,i in enumerate(instances):
            e=Env(i)
            model=Model(i,ROOT/"tail-cache"/i)
            model.port=ports[index%2]
            jobs.append((e,model))
        futures=[]
        for qidx in range(11,6,-1):
            for env,model in jobs:
                for method in ("direct","given_rules"):
                    futures.append(pools[model.port].submit(cache_case,env,model,env.tests[qidx],method))
        print(dict(Counter(f.result() for f in futures)), flush=True)


if __name__=="__main__":
    main()
