"""Single-response, exact-set evaluation for the four rule-learning environments."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import cached_property
import hashlib
import json
import os
from pathlib import Path
import sys
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.request import build_opener, ProxyHandler, Request

HERE = Path(__file__).resolve().parent
BENCH = HERE.parents[1]
METHODS = HERE.parent / "gift_methods"
ROOT = Path(os.environ.get("BENCH_RUN_DIR", BENCH / "results" / HERE.name)).resolve()
sys.path[:0] = [str(METHODS), str(BENCH), str(BENCH / "skill_pyramid")]
from skill_experiments.model import ContextLimit, Generation, Settings, save
from skill_experiments.pipeline import concatenate
from skill_experiments.pr01_suite_adapter import PR01SuiteAdapter
import multi_select
from gift_box_env.dataset import format_records as gift_records
from skill_experiments.induction_prompts import induction_system

FAMILIES = {"GB": "Gift-box packing", "PR": "Supplier review",
            "MR": "Meeting-room setup", "OL": "Onboarding letter"}
NAMES = {f"{prefix}{n:02d}":name for prefix,name in FAMILIES.items() for n in range(1,13)}
PORTS = {i:18820+(list(FAMILIES).index(i[:2])+int(i[2:])-1)%3 for i in NAMES}
DATA = {i:BENCH/{"GB":"gift_box_env","MR":"meeting_room_env","OL":"onboarding_letter_env"}[i[:2]]/"data"/i
        for i in NAMES if not i.startswith("PR")}
PR = PR01SuiteAdapter(BENCH / "storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data")
PROTOCOL = multi_select.PROTOCOL

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
def stable_seed(label):
    return int.from_bytes(hashlib.sha256(label.encode()).digest()[:4], "big") % (2**31)
def block(role, content):
    return {"role": role, "content": content}
def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


class Model:
    def __init__(self, inst, group):
        from transformers import AutoTokenizer
        self.inst, self.group = inst, group
        self.tokenizer = AutoTokenizer.from_pretrained(str(BENCH / "storage/models/Qwen3-4B"), local_files_only=True)
        self.settings = Settings()
        self.calls = []
        self.lock = threading.Lock()
        self.http = build_opener(ProxyHandler({}))
        self.port = PORTS[inst]

    def generate(self, messages, budget, metadata):
        phase = metadata["phase"]
        seed = metadata.get("paired_seed", stable_seed(self.inst + "/" + phase + "/" + compact(messages)))
        key = hashlib.sha256(compact([phase, messages, budget, seed]).encode()).hexdigest()
        dest = self.group / "calls" / key
        with self.lock:
            self.calls.append(key)
        if (dest / "response.json").exists():
            raw = read(dest / "response.json")
        else:
            ids = self.tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True)
            available = 32768 - len(ids)
            if available < 1:
                raise ContextLimit(f"{phase}: {len(ids)} input tokens exceed context")
            params = dict(model="Qwen3-4B", max_tokens=min(budget, available), seed=seed,
                          temperature=.6, top_p=.95, top_k=20, stop_token_ids=[151645,151643], n=1)
            save(dest / "request.json", dict(messages=messages, settings=params, input_tokens=len(ids),
                                             endpoint=self.port, metadata=metadata))
            payload = compact({**params, "prompt":ids}).encode()
            for retry in range(4):
                try:
                    request = Request(f"http://127.0.0.1:{self.port}/v1/completions",data=payload,
                                      headers={"Content-Type":"application/json"})
                    with self.http.open(request, timeout=1800) as reply:
                        raw = json.load(reply)
                    break
                except (URLError, TimeoutError, ConnectionError) as error:
                    if isinstance(error, HTTPError) and error.code < 500 and error.code != 429:
                        raise
                    if retry == 3: raise
                    time.sleep(2**retry)
            if raw["model"] != "Qwen3-4B" or raw["usage"]["prompt_tokens"] != len(ids):
                raise ValueError("Unexpected model or tokenizer")
            save(dest / "response.json", raw)
        choice, = raw["choices"]
        reasoning, sep, final = choice["text"].partition("</think>")
        return Generation(raw, final.strip(), reasoning, bool(sep) and "</think>" not in final, choice["finish_reason"])

class Env:
    protocol = "selection"
    record_mode = "combined"
    allow_grouped_success_reports = True
    def __init__(self, inst):
        self.inst = inst
        self.system = multi_select.system_message(inst)
        self.base = ROOT / "results" / inst
        if inst.startswith("PR"):
            self.train = PR.training(inst)
            self.tests = PR.questions(inst)
        else:
            history_path = DATA[inst] / "public/training/trajectories.jsonl"
            self.train = rows(history_path) if history_path.is_file() else []
            self.tests = rows(DATA[inst] / "public/test/questions.jsonl")
        assert len(self.train) in (0,20) and len(self.tests)==12

    def training(self, instance):
        return self.train
    def training_id(self, row):
        return row["id"]
    def success(self, row):
        return row.get("outcome", row)["task_success"]
    def history(self, row):
        if not self.inst.startswith("OL"): return row
        # The append-only draft is reconstructed exactly from these calls and feedback.
        return {**row, "steps":[{**s,"observation":{k:v for k,v in s["observation"].items() if k!="draft"}}
                                for s in row["steps"]], "final_draft":row["steps"][-1]["observation"]["draft"]}
    @cached_property
    def skill_context(self):
        from multi_select import learning_rules
        return learning_rules(self.inst, self.protocol, self.train)

    def induction(self, rid=None):
        if len(self.train)!=20: raise ValueError("Twenty public training trajectories are required")
        records = [self.history(row) for row in self.train if rid is None or row["id"] == rid]
        if rid is not None and len(records) != 1:
            raise ValueError(f"Unknown or duplicate training trajectory: {rid}")
        public = ("Use the recorded profile and evidence for each candidate to select the complete set of "
                  "applicable IDs for a new profile. With one record, keep inclusion and exclusion evidence "
                  "specific to that profile. Across records, infer the inclusion condition for each candidate.\n\n"
                  + self.skill_context)
        if self.inst.startswith("PR"):
            public += "\n\n" + PR.prompts.INSPECTION_EVIDENCE
            evidence = PR.prompts.render_log(records, for_skill_creation=True)
        elif self.inst.startswith("GB"):
            evidence = gift_records(records)
        else:
            evidence = "\n".join(compact(row) for row in records)
        return [block("system", induction_system(public, single=rid is not None)),
                block("user", evidence)]

    def rules(self):
        return multi_select.policy(self.inst)

    def question(self, q):
        return multi_select.question(self.inst, q["id"])

    def messages(self, q, method, context):
        if method in ("direct", "given_rules", "direct20"):
            return multi_select.messages(self.inst, q["id"], method)
        return multi_select.messages(self.inst, q["id"], "skill", skill=context)

    def play(self, method, q, context, model):
        folder = self.base/method/"cases"/q["id"]
        result_path = folder/"RESULT.json"
        messages = self.messages(q, method, context)
        prompt_hash = hashlib.sha256(compact(messages).encode()).hexdigest()
        if result_path.is_file():
            existing = read(result_path)
            if existing.get("prompt_sha256") != prompt_hash or existing.get("protocol") != PROTOCOL:
                raise ValueError("Results from a different prompt or protocol require a fresh run directory")
            return existing
        output = model.generate(messages, 4096, {"phase": f"{PROTOCOL}/{method}/test/{q['id']}",
            "paired_seed": stable_seed(f"{self.inst}/{q['id']}/0")})
        if output.closed and output.finish == "stop":
            grade = multi_select.score(self.inst, q["id"], output.final)
        else:
            grade = dict(exact=False, selected=None, format_error="Incomplete model response")
        result = dict(protocol=PROTOCOL, case=q["id"], instance=self.inst, method=method,
                      calls=1, **grade, prompt_sha256=prompt_hash,
                      system_sha256=hashlib.sha256(self.system.encode()).hexdigest())
        save(folder/"episode.json", [{"response": output.final, "finish": output.finish, "closed": output.closed}])
        save(result_path, result)
        print(self.inst, method, q["id"], result["exact"], flush=True)
        return result

def work(items,func,workers=4):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures=[pool.submit(func,item) for item in items]
        return [f.result() for f in futures]

def fixed(inst,mode):
    env=Env(inst)
    model=Model(inst,env.base)
    if mode=="baseline":
        jobs=[(q,m) for q in env.tests for m in ("direct","given_rules")]
        work(jobs,lambda job:env.play(job[1],job[0],env.rules() if job[1]=="given_rules" else "",model))
    elif mode == "direct20":
        work(env.tests, lambda q: env.play("direct20", q, "", model))
    elif mode=="qwen":
        def induce(rid):
            name=rid or "all20"
            dest=env.base/"induction"/(name+".md")
            value = model.generate(env.induction(rid), 16384, {"phase": "induction/" + name}).skill()
            if dest.exists():
                if dest.read_text(encoding="utf-8") != value:
                    raise ValueError("Cached skill differs from the current induction call. Set a new BENCH_RUN_DIR.")
            else:
                save(dest, value)
            return value
        ids=[r["id"] for r in env.train]
        skills=work([None,*ids],induce)
        ctxs={"qwen_one":skills[0],"qwen_twenty":concatenate(list(zip(ids,skills[1:])))}
        for method,ctx in ctxs.items(): save(env.base/method/"context.md",ctx)
        work([(q,k) for q in env.tests for k in ctxs], lambda j:env.play(j[1],j[0],ctxs[j[1]],model))
    else:
        from native_methods import native
        native(env,model,mode)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("instance",choices=NAMES)
    parser.add_argument("mode",choices=["baseline","direct20","qwen","trace2skill","skillpyramid_offline"])
    args=parser.parse_args()
    fixed(args.instance,args.mode)
