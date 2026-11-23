"""Run the English checkout benchmark with the pinned official SkillPyramid pipeline."""
import argparse
from dataclasses import asdict
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time
import traceback
from unittest.mock import patch

from order_checkout_env.environment import DATA_DIR, OrderEnvironment, list_instances
from order_checkout_env.public_structure import with_public_structure
from order_checkout_env.mail_style import checkout_messages, score_submission
from skill_experiments.__main__ import token_counter
from skill_experiments.model import ContextLimit, HttpTransport, IncompleteSkill, RecordedModel, Settings, save
from offline_skill_pyramid.core import sha, upstream, wrap

BENCH = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BENCH / "skillpyramid_prompt_split_20261114_161919"))
from build_native import build, tree_hashes, REVISION
from english_inputs import english_messages, english_text

NATIVE = (BENCH / "skill_pyramid").resolve()
TRACES = DATA_DIR / "instances"
HIDS = [f"H{i:02d}" for i in range(1, 21)]
IDS = list_instances()
SETTINGS = Settings(extraction_tokens=16384, individual_tokens=16384, timeout=7200)


def read(path):
    return json.loads(path.read_bytes())


def inputs(episode):
    obs = episode.observation()
    return {
        "query": "Determine which promotion this store applies to the current order at checkout.",
        "context": "The checkout system applies exactly one of the listed outcomes to each order.",
        "initial_observation": json.dumps(obs["order"], ensure_ascii=False),
        "action_space": json.dumps({"allowed_values_for_label": obs["options"]}, ensure_ascii=False),
    }


def question_ids(iid):
    path = DATA_DIR / "instances" / iid / "public/test12.jsonl"
    return [json.loads(line)["id"] for line in path.read_bytes().splitlines()]


def with_skill(episode, skill):
    return checkout_messages(episode.observation(), kind="skill", reference=skill)


def check():
    api = upstream(NATIVE)
    if IDS != [f"OD{i:02d}" for i in range(1, 13)]:
        raise ValueError("Unexpected instance list")
    histories = {}
    for iid in IDS:
        path = TRACES / iid / "training20/trajectories.jsonl"
        if sha(path) != read(path.with_name("LABEL_CONTRACT.json"))["trajectory_sha256"]:
            raise ValueError(f"Trajectory contract mismatch for {iid}")
        rows = [json.loads(english_text(line)) for line in path.read_text().splitlines()]
        if [r["id"] for r in rows] != HIDS or sum(r["task_success"] for r in rows) != 10:
            raise ValueError(f"Invalid training histories for {iid}")
        histories[iid] = sha(path)
        for q in question_ids(iid):
            ep = OrderEnvironment(iid, q)
            if set(ep.observation()) != {"task", "order", "options"}:
                raise ValueError(f"Unexpected public fields for {iid}/{q}")
            english_text(json.dumps(inputs(ep), ensure_ascii=False))
            with_skill(ep, "English reference.")
    return api, histories


class NativeCalls:
    def __init__(self, root, transport, count, metadata):
        self.model = RecordedModel(root, SETTINGS, count, transport, actual=True, endpoints=transport.endpoints)
        self.model_name = SETTINGS.model
        self.metadata = metadata
        self.lock = threading.Lock()
        self.failure = None
        self.stages = []

    def generate(self, prompt, system_prompt=None):
        messages = [{"role": "system", "content": system_prompt}] if system_prompt else []
        return self.generate_messages(messages + [{"role": "user", "content": prompt}])

    def generate_messages(self, messages):
        with self.lock:
            self.raise_if_failed()
            try:
                phase = "build"
                if self.metadata.get("case"):
                    phase = json.loads(messages[-1]["content"])["stage"]
                    self.stages.append(phase)
                result = self.model.generate(with_public_structure(english_messages(messages, authoring=True)), SETTINGS.extraction_tokens,
                    {**self.metadata, "phase": phase, "endpoint": "extraction"})
                return result.skill()
            except Exception as exc:
                self.failure = exc
                raise

    def raise_if_failed(self):
        if self.failure is not None:
            raise self.failure


def freeze_seeds(iid, source, out):
    from skill_experiments.bool_protocol import SKILL_SCHEMA
    frozen = read(source / "FROZEN.json")
    if frozen.get("skill_schema") != SKILL_SCHEMA:
        raise ValueError("Use checkout seeds extracted with the current Boolean trajectory format.")
    expected = frozen["sha256"]
    if frozen["instance"] != iid or set(expected) != set(HIDS):
        raise ValueError("Seed receipt differs from expected store and history IDs")
    for hid in HIDS:
        path = source / (hid + ".md")
        raw = path.read_bytes()
        if not english_text(raw.decode()).strip() or hashlib.sha256(raw).hexdigest() != expected[hid]:
            raise ValueError(f"Seed content differs: {iid}/{hid}")
        data = wrap({"environment": "order_checkout", "instance": iid}, hid, raw)
        save(out / "L0" / ("order-checkout-" + iid.lower() + "-" + hid.lower()) / "SKILL.md", data)
    save(out.parent / "SOURCE.json", frozen)


def process_store(api, args, transport, count, iid, source, report):
    folder = args.out / "instances" / iid
    seed = folder / "collection"
    freeze_seeds(iid, source, seed)
    md = {"condition": "skill_pyramid", "instance": iid, "environment": "order_checkout"}
    report("building", instance=iid)
    build_model = NativeCalls(folder / "build_calls", transport, count, md)
    receipt = build(iid, seed, folder, build_model, NATIVE)
    pyramid = Path(receipt["pyramid_dir"])
    config = api.load_config(folder / "build/config.yaml")
    for qid in question_ids(iid):
        report("evaluating", instance=iid, case=qid)
        case = folder / "cases" / qid
        ep = OrderEnvironment(iid, qid, "direct")
        public = inputs(ep)
        save(case / "CREATION_INPUT.json", public)
        creator = NativeCalls(case / "creation_calls", transport, count, {**md, "case": qid})
        try:
            with patch.object(api, "_build_prompt_model", return_value=creator):
                result = api.skill_create(**public, pyramid_root=pyramid, output_root=case / "native_creation",
                    config=config, retrieval_backend="bm25", top_k=5, save=False)
            creator.raise_if_failed()
            if creator.stages != ["FRAMEWORK_CONSTRUCTION", "DETAIL_INSTANTIATION"] or not result.skill.content.strip():
                raise ValueError("Native SkillPyramid did not produce its two-stage task skill")
            skill = result.skill.content
            save(case / "TASK_SKILL.md", skill)
            save(case / "CREATION_RESULT.json", result.to_dict())
            answer = RecordedModel(case / "answer", SETTINGS, count, transport, actual=True, endpoints=transport.endpoints)
            result = answer.generate(with_skill(ep, skill), SETTINGS.test_tokens, {**md, "case": qid, "phase":"answer", "endpoint":"test"})
            grade = score_submission(ep, result)
            score = {"instance": iid, "case": qid, "tested": True, "status": "scored",
                     "predicted": grade["predicted"], "correct": grade["correct"], "valid": grade["valid"]}
        except (ContextLimit, IncompleteSkill) as exc:
            score = {"instance": iid, "case": qid, "tested": False, "status": "skipped", "reason": str(exc), "correct": False}
        save(case / "score.json", score)
    if tree_hashes(pyramid) != receipt["pyramid_files"]:
        raise ValueError("Per-case skill creation modified the frozen pyramid")


def run(args):
    api, histories = check()
    if args.check:
        print(json.dumps({"public_prompts":144,"english_histories":240,"upstream":REVISION,"gpu_calls":0}))
        return
    if not all([args.out,args.url,args.seeds]) or args.gpu is None:
        raise ValueError("Supply --out, --url, --gpu and --seeds")
    args.seeds = args.seeds.resolve()
    args.out = args.out.resolve()
    args.out.mkdir(parents=True, exist_ok=False)
    eid = subprocess.check_output(["nvidia-smi","-i",str(args.gpu),"--query-gpu=uuid","--format=csv,noheader"],text=True).strip()
    ep = {"gpu_index":args.gpu,"gpu_uuid":eid,"base_url":args.url}
    transport = HttpTransport({"test":ep,"extraction":ep},SETTINGS)
    health = transport.check(["extraction","test"],{"test":4096,"extraction":16384})
    save(args.out / "manifest.json", {"method":"native_skill_pyramid","upstream":str(NATIVE),"revision":REVISION,
        "stages":["a","b","c","d"],"retrieval":"bm25","top_k":5,"per_case_creation_calls":2,
        "seeds":str(args.seeds),"inputs_sha256":histories,"public_data":str(DATA_DIR),"health":health,
        "settings":asdict(SETTINGS),"pid":os.getpid()})
    count = token_counter(BENCH/"storage/models/Qwen3-4B")
    pending = set(IDS)
    errors = {}
    def report(phase, **fields):
        cases = [read(p) for p in args.out.glob("instances/OD*/cases/Q*/score.json")]
        tested = sum(x["tested"] for x in cases)
        correct = sum(x["correct"] for x in cases)
        event = {"status":phase,"pid":os.getpid(),"time":time.time(),"total":144,"completed":len(cases),
                 "tested":tested,"correct":correct,"skipped":len(cases)-tested,
                 "accuracy":correct/tested if tested else None,"pending_instances":sorted(pending),
                 "errors":errors,**fields}
        save(args.out/"summary.json",event)
        print(json.dumps(event),flush=True)
    if args.after is not None:
        report("queued_after_direct20", dependency=str(args.after))
        while True:
            status = read(args.after).get("status") if args.after.is_file() else None
            if status in {"complete", "completed", "failed", "finished_with_failed_stores"}:
                break
            time.sleep(15)
    last_wait = None
    while pending:
        progress = False
        for iid in sorted(pending):
            base = args.seeds/"instances"/iid/"seeds"
            if (base/"FAILED.json").is_file() or (base.parent/"FAILED.json").is_file():
                errors[iid] = "Qwen seed induction failed; source lacks the required twenty complete skills"
            elif (base/"FROZEN.json").is_file():
                try:
                    process_store(api,args,transport,count,iid,base,report)
                except Exception as exc:
                    errors[iid] = repr(exc)
                    save(args.out/"instances"/iid/"failure.txt",traceback.format_exc())
            else:
                continue
            pending.remove(iid)
            progress = True
            report("store_finished",instance=iid)
        if not progress and pending:
            waiting = sorted(pending)
            if last_wait != waiting:
                report("waiting_for_seeds")
                last_wait = waiting
            time.sleep(15)
    report("complete" if not errors else "finished_with_failed_stores")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    parser.add_argument("--gpu",type=int)
    parser.add_argument("--url")
    parser.add_argument("--seeds",type=Path)
    parser.add_argument("--after",type=Path,help="Wait for this direct20 summary to reach a terminal status")
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    try:
        run(args)
    except BaseException:
        if args.out and args.out.exists() and not (args.out/"failure.txt").exists():
            save(args.out/"failure.txt",traceback.format_exc())
        raise
