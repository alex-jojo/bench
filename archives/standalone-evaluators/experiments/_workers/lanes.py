"""Run each environment family independently and preserve errors for resumption."""
import argparse
import datetime
import os
from pathlib import Path
import subprocess
import sys
import traceback

from experiment import BENCH, HERE, METHODS, ROOT

FAMILIES = ("GB", "PR", "MR", "OL")


def launch(mode, families):
    logs = ROOT / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1", CUDA_VISIBLE_DEVICES="",
               TOKENIZERS_PARALLELISM="false", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               MKL_NUM_THREADS="1", PYTHONUNBUFFERED="1",
               PYTHONPATH=os.pathsep.join(map(str, [HERE, METHODS, BENCH, BENCH/"baselines/upstream/skill_pyramid"])))
    for family in families:
        name = family + "-" + mode
        pid_file = logs / (name + ".pid")
        if pid_file.exists() and Path("/proc",pid_file.read_text().strip(),"cmdline").is_file():
            cmd = Path("/proc",pid_file.read_text().strip(),"cmdline").read_bytes()
            if b"lanes.py" in cmd and family.encode() in cmd and mode.encode() in cmd:
                print(name, "already running", pid_file.read_text().strip())
                continue
        with (logs / (name + ".log")).open("ab") as output:
            p = subprocess.Popen([sys.executable, "-B", str(HERE/"lanes.py"), "work", mode, family],
                                 cwd=ROOT, env=env, stdin=subprocess.DEVNULL, stdout=output,
                                 stderr=subprocess.STDOUT, start_new_session=True)
        pid_file.write_text(str(p.pid))
        print(name, p.pid)


def work(mode, family):
    from experiment import fixed
    failed = []
    for n in range(1,13):
        inst = f"{family}{n:02d}"
        print(datetime.datetime.now().isoformat(), "START", inst, mode, flush=True)
        try:
            fixed(inst,mode)
        except Exception:
            traceback.print_exc()
            failed.append(inst)
    print("FINISHED", family, mode, "failed instances", failed, flush=True)
    return int(bool(failed))


def run_cli():
    p = argparse.ArgumentParser()
    p.add_argument("action",choices=["launch","work"])
    p.add_argument("mode",choices=["baseline","direct20","qwen","trace2skill","skillpyramid_offline"])
    p.add_argument("families",nargs="+",choices=FAMILIES)
    a=p.parse_args()
    if a.action=="launch": launch(a.mode,a.families)
    else: sys.exit(work(a.mode,a.families[0]))
