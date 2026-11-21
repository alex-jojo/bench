"""Drain and resize the three authorized vLLM replicas one at a time."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen


from experiment import HERE, ROOT

OUT = ROOT / "vllm16"
FAMILIES = ("GB", "PR", "MR", "OL")


def tell(*args):
    print(time.strftime("%F %T"), *args, flush=True)


def pathproc(pid, name):
    return Path("/proc", str(pid), name)


def argv(pid):
    return [os.fsdecode(w) for w in pathproc(pid,"cmdline").read_bytes().split(b"\0") if w]


def url(port, route):
    with urlopen(f"http://127.0.0.1:{port}/{route}",timeout=4) as r:
        return r.read()


def metrics(port):
    m = {}
    for line in url(port,"metrics").decode().splitlines():
        hit = re.match(r"^vllm:(num_requests_running|num_requests_waiting|generation_tokens_total|num_preemptions_total)\{[^}]*\} (\S+)$",line)
        if hit:
            m[hit[1]]=float(hit[2])
    return m


def save(path, data):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,indent=2)+"\n")
    tmp.replace(path)


def client_pids(ports):
    pids = set()
    lines=subprocess.check_output(["ss","-ntpH"],text=True).splitlines()
    for line in lines:
        fields=line.split()
        if len(fields)<5 or fields[4].rsplit(":",1)[-1] not in ports:
            continue
        hit=re.search(r"pid=(\d+)",line)
        if not hit: raise RuntimeError("Unidentified client on an affected endpoint")
        pids.add(int(hit[1]))
    return pids


def current_workers(gpu, held):
    owned = {}
    for file in (ROOT/"logs").glob("*.pid"):
        pid=int(file.read_text())
        if not pathproc(pid,"cwd").exists(): continue
        if pathproc(pid,"cwd").resolve()!=ROOT or str(HERE/"lanes.py") not in argv(pid):
            raise RuntimeError(f"Worker PID {pid} no longer identifies this run")
        starts=re.findall(r" START (GB|PR|MR|OL)(\d\d) ",file.with_suffix(".log").read_text(errors="replace"))
        if starts:
            family, number = starts[-1]
            owned[pid] = (FAMILIES.index(family)+int(number)-1)%3
    peers=client_pids({str(18820+gpu),str(18600+gpu)})
    if peers-set(owned):
        raise RuntimeError(f"Another job connected to GPU {gpu}: {peers-set(owned)}")
    for pid, assigned in owned.items():
        if pid not in held and (assigned==gpu or pid in peers):
            if pathproc(pid,"status").read_text().split("State:")[1].lstrip().startswith("T"):
                raise RuntimeError(f"Worker {pid} was already stopped outside this operation")
            os.kill(pid,signal.SIGSTOP)
            held.add(pid)


def engine_pids(uuid):
    lines=subprocess.check_output(["nvidia-smi","--query-compute-apps=pid,gpu_uuid",
                                  "--format=csv,noheader"],text=True).splitlines()
    return [int(l.split(",")[0]) for l in lines if l.split(",")[-1].strip()==uuid]


def running(pid):
    try: return pathproc(pid,"stat").read_text().rsplit(")",1)[1].strip().split()[0]!="Z"
    except FileNotFoundError: return False


def wait(check, seconds, tick=lambda:None):
    end=time.monotonic()+seconds
    while time.monotonic()<end:
        tick()
        if check(): return
        time.sleep(1)
    raise TimeoutError(f"Timed out after {seconds}s")


def spawn(args, env, folder, log):
    with (folder/log).open("ab") as stream:
        return subprocess.Popen(args,env=env,cwd=folder,stdin=subprocess.DEVNULL,stdout=stream,
                                stderr=subprocess.STDOUT,start_new_session=True)


def start_backend(args, env, d, port, uuid, tick):
    p=spawn(args,env,d,"vllm.log")
    def ready():
        if p.poll() is not None: raise RuntimeError(f"vLLM exited {p.returncode}")
        try: info=json.loads(url(port,"v1/models"))["data"][0]
        except (OSError,URLError): return False
        assert info["id"]=="Qwen3-4B" and info["max_model_len"]==32768
        engines=engine_pids(uuid)
        return bool(engines) and all(pathproc(pid,"cwd").resolve()==d for pid in engines)
    try: wait(ready,240,tick)
    except BaseException:
        if p.poll() is None: p.terminate()
        wait(lambda:not running(p.pid) and not engine_pids(uuid),120)
        raise
    return p


def roll(gpu, deployment):
    old=deployment/f"gpu{gpu}"
    d=OUT/f"gpu{gpu}"
    d.mkdir(exist_ok=True)
    ep=json.loads((old/"endpoint.json").read_text())
    spec=json.loads((old/"service.json").read_text())
    uuid=spec["physical_gpu_uuid"]; port=18820+gpu
    if (d/"DONE.json").exists():
        assert json.loads(url(18600+gpu,"health"))["max_batch_size"]==16
        return
    backend=int(ep["backend_pid"]); bridge=ep["pid"]
    assert pathproc(backend,"cwd").resolve()==old
    args=argv(backend)
    assert args[args.index("--port")+1]==str(port) and args[args.index("--max-num-seqs")+1]=="4"
    assert args[args.index("--served-model-name")+1]=="Qwen3-4B" and "vllm.entrypoints.openai.api_server" in args
    bridge_args=argv(bridge)
    assert str(deployment/"bridge.py") in bridge_args and pathproc(bridge,"cwd").resolve()==old
    # Preserve the exact launch environment without writing environment values to disk or logs.
    env=dict(x.split(b"=",1) for x in pathproc(backend,"environ").read_bytes().split(b"\0") if b"=" in x)
    assert set(engine_pids(uuid))==set(spec["engine_pids"])
    assert env[b"CUDA_VISIBLE_DEVICES"]==str(gpu).encode()
    desired=args.copy();desired[desired.index("--max-num-seqs")+1]="16"
    held=set()
    def tick(): current_workers(gpu,held)
    try:
        tick()
        tell("draining",gpu,metrics(port),"workers",sorted(held))
        def drained():
            m=metrics(port)
            return m["num_requests_running"]==0 and m["num_requests_waiting"]==0
        wait(drained,1200,tick)
        time.sleep(2);tick();assert drained()
        before=metrics(port)
        tell("drained",gpu,before)
        os.kill(backend,signal.SIGTERM)
        wait(lambda:not running(backend) and not engine_pids(uuid),160,tick)
        size=16
        try: next_backend=start_backend(desired,env,d,port,uuid,tick)
        except Exception as e:
            tell("restoring original concurrency after startup failure",gpu,str(e))
            size=4;next_backend=start_backend(args,env,d,port,uuid,tick)
        os.kill(bridge,signal.SIGTERM)
        wait(lambda:not running(bridge),30,tick)
        spec.update(backend_pid=next_backend.pid,engine_pids=engine_pids(uuid),max_batch_size=size,started=time.time())
        save(d/"service.json",spec)
        bridge_env=dict(os.environ,CUDA_VISIBLE_DEVICES="")
        next_bridge=spawn([bridge_args[0],"-Bu",str(OUT/"bridge.py"),str(d/"service.json")],bridge_env,d,"bridge.log")
        def bridge_ready():
            if next_bridge.poll() is not None: raise RuntimeError("Bridge exited")
            try: h=json.loads(url(18600+gpu,"health"))
            except (OSError,URLError): return False
            return h["backend_pid"]==next_backend.pid and h["max_batch_size"]==size and h["physical_gpu_uuid"]==uuid
        wait(bridge_ready,60,tick)
        assert argv(next_backend.pid)[args.index("--max-num-seqs")+1]==str(size)
        save(d/"endpoint.json",dict(ep,backend_pid=next_backend.pid,pid=next_bridge.pid,service_file=str(d/"service.json")))
        if size!=16: raise RuntimeError("Original concurrency restored")
        save(d/"DONE.json",dict(gpu=gpu,size=size,backend=next_backend.pid,previous=backend,
                                previous_metrics=before,ready=time.time()))
        tell("ready",gpu,size,next_backend.pid)
    finally:
        for pid in held:
            if pathproc(pid,"cwd").exists() and pathproc(pid,"cwd").resolve()==ROOT:
                os.kill(pid,signal.SIGCONT)
        tell("resumed",gpu,len(held))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deployment", type=Path, help="Directory containing bridge.py and the live gpu0–gpu2 service manifests")
    deployment = parser.parse_args().deployment.resolve(strict=True)
    if not __debug__:
        parser.error("Run with Python assertions enabled for process identity checks")
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT/"roll.lock").open("w") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        bridge=(deployment/"bridge.py").read_text()
        assert bridge.count("max_concurrent_sequences=4")==1
        (OUT/"bridge.py").write_text(bridge.replace("max_concurrent_sequences=4",'max_concurrent_sequences=SPEC["max_batch_size"]'))
        for gpu in (0,1,2):
            roll(gpu, deployment)
