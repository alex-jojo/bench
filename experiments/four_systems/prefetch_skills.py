"""Use spare vLLM batch slots for independent Qwen training records from later instances."""
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import fcntl
import json
import os
from pathlib import Path
import re
import sys
import time
from urllib.request import urlopen

from experiment import Env, Model, NAMES, PORTS, ROOT, save


def forward_position(family):
    path = ROOT/"logs"/(family+"-qwen.log")
    if not path.is_file():
        return 0
    ids = re.findall(r" START "+family+r"(\d\d) qwen",path.read_text(errors="replace"))
    return max(map(int,ids),default=0)


@lru_cache(None)
def instance(name):
    env=Env(name)
    return env,Model(name,env.base/"prefetch")


def publish(env, key, label, text):
    # Make request and response visible together. The foreground worker owns any
    # canonical call directory that already exists.
    staged=env.base/"prefetch"/"calls"/key
    target=env.base/"calls"/key
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists(): return False
    try: staged.rename(target)
    except OSError:
        if target.exists(): return False
        raise
    source=env.base/"prefetch"/"skills"/(label+".md")
    save(source,text)
    dest=env.base/"induction"/source.name
    dest.parent.mkdir(parents=True,exist_ok=True)
    try: os.link(source,dest)
    except FileExistsError: return False
    return True


def one(env, model, rid):
    label=rid or "all20"
    if (env.base/"induction"/(label+".md")).exists(): return
    if forward_position(env.inst[:2])+2>int(env.inst[2:]): return
    messages=env.induction(rid)
    from experiment import stable_seed, compact
    import hashlib
    phase="induction/"+label
    seed=stable_seed(env.inst+"/"+phase+"/"+compact(messages))
    key=hashlib.sha256(compact([phase,messages,16384,seed]).encode()).hexdigest()
    if (env.base/"calls"/key).exists(): return
    response=model.generate(messages,16384,{"phase":phase})
    # Keep an incomplete first extraction as a cache entry as well. This lets
    # the foreground method apply its normal first-output failure policy.
    if forward_position(env.inst[:2])+2>int(env.inst[2:]): return
    if not response.closed or response.finish!="stop" or not response.final.strip():
        target=env.base/"calls"/key
        target.parent.mkdir(parents=True,exist_ok=True)
        if not target.exists():
            try: (env.base/"prefetch"/"calls"/key).rename(target)
            except OSError:
                if not target.exists(): raise
        return
    if publish(env,key,label,response.skill()):
        print(env.inst,label,"ready",flush=True)


def occupancy(port):
    with urlopen(f"http://127.0.0.1:{port}/metrics",timeout=4) as reply:
        metrics=reply.read().decode()
    rows=re.findall(r"^vllm:num_requests_(?:running|waiting)\{[^}]*\} (\S+)$",metrics,re.M)
    if len(rows)!=2: raise ValueError("Missing vLLM scheduler counters")
    return int(sum(map(float,rows)))


def tasks(port):
    for n in range(12,2,-1):
        for name in (i for i in NAMES if int(i[2:])==n and PORTS[i]==port):
            if forward_position(name[:2])+2>n: continue
            env, model=instance(name)
            for rid in [r["id"] for r in env.train]+[None]:
                if not (env.base/"induction"/((rid or "all20")+".md")).exists():
                    yield env,model,rid
            instance.cache_clear()


def main(gpu):
    assert gpu in (0,1,2)
    port=18820+gpu
    pending=set()
    src=iter(tasks(port))
    with ThreadPoolExecutor(max_workers=16) as workers:
        while True:
            done={f for f in pending if f.done()}
            for f in done:
                try: f.result()
                except Exception as e: print("prefetch deferred",repr(e),flush=True)
            pending-=done
            try:
                free=min(16-len(pending),17-occupancy(port))
            except OSError as error:
                print("Scheduler metrics unavailable; checking again:", error, flush=True)
                time.sleep(5)
                continue
            if free<=0:
                time.sleep(2)
                continue
            try:
                for _ in range(free):
                    args=next(src)
                    pending.add(workers.submit(one,*args))
            except StopIteration:
                for f in pending:
                    try: f.result()
                    except Exception as e: print("prefetch deferred",repr(e),flush=True)
                break
            time.sleep(2)
    print("Finished planned skill prefetch",flush=True)


if __name__=="__main__":
    gpu=int(sys.argv[1])
    assert gpu in (0,1,2)
    (ROOT/"logs").mkdir(parents=True, exist_ok=True)
    with (ROOT/"logs"/f"prefetch-gpu{gpu}.lock").open("w") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        main(gpu)
