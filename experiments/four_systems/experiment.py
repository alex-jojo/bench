"""Full-suite evaluation of the four aligned system prompts."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from functools import cached_property
import hashlib
import json
import os
from pathlib import Path
import sys
import threading
from urllib.request import build_opener, ProxyHandler, Request

HERE = Path(__file__).resolve().parent
BENCH = HERE.parents[1]
METHODS = HERE.parent / "gift_methods"
ROOT = Path(os.environ.get("BENCH_RUN_DIR", BENCH / "results" / HERE.name)).resolve()
sys.path[:0] = [str(METHODS), str(BENCH), str(BENCH / "baselines/upstream/skill_pyramid")]
from evaluation.request_ledger import send_request
from multi_select import instance_dir
from skill_experiments.model import ContextLimit, Generation, Settings, save, test_token_budget
from skill_experiments.pipeline import concatenate
from skill_experiments.pr01_suite_adapter import PR01SuiteAdapter
from gift_box_env import core as gift, dataset as gd
from meeting_room_env import core as room
from onboarding_letter_env import core as letter
from experiments.four_systems.action_protocol import PROTOCOL, TURN_REMINDER
from experiments.four_systems.public_rules import FAMILIES, NAMES, SYSTEMS, public_rules
from experiments.four_systems.trajectories import trajectory
from multi_select.scenarios import gift_task, letter_task, room_task, supplier_task
from experiments.process_rewards import ProcessScore, score_archive
from experiments.gift_methods import action_generation
from experiments.constrained_actions import JSON_PROTOCOL, PR_PROTOCOL, generate_json_action, generate_pr_action
from skill_experiments.execution_reference import with_reference
from skill_experiments.induction_prompts import induction_system

PORTS = {i:18820+(list(FAMILIES).index(i[:2])+int(i[2:])-1)%3 for i in NAMES}
DATA = {i: instance_dir(i) for i in NAMES if not i.startswith("PR")}
PR = PR01SuiteAdapter(BENCH / "storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data")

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

ACTION_PROTOCOLS = {"PR": PR_PROTOCOL, "GB": action_generation.PROTOCOL, "MR": JSON_PROTOCOL, "OL": JSON_PROTOCOL}
ACTION_GENERATORS = {PR_PROTOCOL: generate_pr_action, action_generation.PROTOCOL: action_generation.generate_action,
                     JSON_PROTOCOL: generate_json_action}


class Model:
    def __init__(self, inst, group, port=None, *, base_url=None, tokenizer_path=None,
                 model_name="Qwen3-4B", temperature=Settings.temperature, numbered_calls=False, test_tokens=None, context_window=Settings.context_window):
        from transformers import AutoTokenizer
        self.inst, self.group = inst, group
        self.tokenizer = AutoTokenizer.from_pretrained(str(tokenizer_path or BENCH / "storage/models/Qwen3-4B"), local_files_only=True)
        self.settings = Settings(model=model_name, test_tokens=test_token_budget("multi_select") if test_tokens is None else test_tokens,
                                 temperature=temperature, context_window=context_window)
        self.calls = []
        self.numbered_calls = numbered_calls
        self.lock = threading.Lock()
        self.http = build_opener(ProxyHandler({}))
        self.port = PORTS[inst] if port is None else port
        self.recorded_endpoint = base_url or self.port
        self.base_url = (base_url or f"http://127.0.0.1:{self.port}/v1").rstrip("/")

    def post(self, payload):
        headers = {"Content-Type": "application/json"}
        if os.getenv("OPENAI_COMPATIBLE_API_KEY"):
            headers["Authorization"] = "Bearer " + os.environ["OPENAI_COMPATIBLE_API_KEY"]
        request = Request(self.base_url + "/completions", data=compact(payload).encode(),
                          headers=headers)
        with self.http.open(request, timeout=self.settings.timeout) as reply:
            return json.load(reply)

    def generate(self, messages, budget, metadata):
        phase = metadata["phase"]
        seed = metadata.get("paired_seed", stable_seed(self.inst + "/" + phase + "/" + compact(messages)))
        protocol = metadata.get("action_protocol")
        generator = ACTION_GENERATORS[protocol] if protocol else None
        cache_parts = [phase, messages, budget, seed]
        if self.settings.temperature != Settings.temperature:
            cache_parts.append(self.settings.temperature)
        if protocol:
            cache_parts.append(protocol)
        key = hashlib.sha256(compact(cache_parts).encode()).hexdigest()
        with self.lock:
            self.calls.append(key)
            # Fresh comparison runs publish atomically and do not need the resume cache.
            name = f"{len(self.calls):06d}" if self.numbered_calls else key
        dest = self.group / "calls" / name
        if generator is None and (dest / "response.json").exists():
            raw = read(dest / "response.json")
        else:
            ids = self.tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True)
            available = self.settings.context_window - len(ids)
            if available < 1:
                raise ContextLimit(f"{phase}: {len(ids)} input tokens leave no room for generation "
                                   f"in the {self.settings.context_window}-token context window")
            params = dict(model=self.settings.model, max_tokens=min(budget, available), seed=seed,
                          temperature=self.settings.temperature, top_p=.95, top_k=20, stop_token_ids=[151645,151643], n=1)
            def post(payload):
                stage = "reasoning" if payload.get("return_token_ids") else "answer"
                return send_request(dest, stage, payload["max_tokens"], lambda: self.post(payload), attempts=4)

            if generator is not None:
                return generator(post, self.tokenizer, ids, messages, params, metadata, dest, self.recorded_endpoint)
            save(dest / "request.json", dict(messages=messages, settings=params, input_tokens=len(ids),
                                             endpoint=self.recorded_endpoint, metadata=metadata))
            raw = post({**params, "prompt": ids})
            if raw["model"] != self.settings.model or raw["usage"]["prompt_tokens"] != len(ids):
                raise ValueError("Unexpected model or tokenizer")
            save(dest / "response.json", raw)
        choice, = raw["choices"]
        reasoning, sep, final = choice["text"].partition("</think>")
        return Generation(raw, final.strip(), reasoning, bool(sep) and "</think>" not in final, choice["finish_reason"])



class Env:
    protocol = "interactive"
    record_mode = "combined"
    allow_grouped_success_reports = True
    def __init__(self, inst, *, review=None):
        self.review = PR if review is None else review
        self.inst = inst
        self.system = public_rules(inst)
        self.base = ROOT / "results" / inst
        if inst.startswith("PR"):
            self.train = self.review.training(inst)
            self.tests = self.review.questions(inst)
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
        if self.inst.startswith("GB"):
            objective = gd.prompt("induction")
            evidence = gd.format_records(records)
        elif self.inst.startswith("PR"):
            objective = self.review.prompts.INDUCTION_CONTEXT
            evidence = self.review.prompts.render_log(records, for_skill_creation=True)
        else:
            objective = "Cite evidence for inclusion, exclusion and unresolved alternatives."
            evidence = "\n".join(compact(row) for row in records)
        return [block("system", induction_system(self.skill_context + "\n\n" + objective, single=rid is not None)),
                block("user", evidence)]

    def reference_histories(self):
        if len(self.train) != 20:
            raise ValueError("Twenty public training trajectories are required")
        if self.inst.startswith("PR"):
            return self.review.prompts.render_log(self.train, include_reward_guide=False)
        if self.inst.startswith("GB"):
            return gd.recorded_experience(self.train)
        return "\n".join(compact(self.history(r)) for r in self.train)

    def rules(self):
        if self.inst.startswith("PR"): return self.review.complete_rules(self.inst)
        if self.inst.startswith("GB"): return gd.format_rules(read(DATA[self.inst]/"private/policy.json"))
        return (DATA[self.inst]/"private/policy.txt").read_text().strip()
    def initial_observation(self, q):
        i = self.inst
        if i.startswith("PR"):
            from skill_experiments.adapters import review_observation
            return review_observation(q, read(self.review.root(i) / "public/tools.json"))
        if i.startswith("GB"):
            return q["initial"]
        if i.startswith("MR"):
            return room.initial_observation(q, i)
        return letter.initial_observation(q, i)

    def first_user(self, q):
        if self.inst.startswith("PR"):
            content = supplier_task(q["initial"])
        elif self.inst.startswith("GB"):
            content = gift_task(q["initial"])
        elif self.inst.startswith("MR"):
            content = room_task(q["id"], self.initial_observation(q))
        else:
            content = letter_task(self.initial_observation(q))
        return block("user", content)

    def start(self, q):
        if self.inst.startswith("PR"):
            session = self.review.session(self.inst, q)
        elif self.inst.startswith("GB"):
            session = gift.Box()
        elif self.inst.startswith("MR"):
            session = room.Room(q["initial_on"])
        else:
            session = letter.Letter()
        return session, self.first_user(q)

    def step(self,session,final,usable):
        if self.inst.startswith("PR"):
            event=session.step(final,usable=usable)["observation"]
            following="Observation:\n"+json.dumps(event,ensure_ascii=False)
            return event,following,session.done
        event=session.step(final if usable else None)
        following=gd.live_observation(event) if self.inst.startswith("GB") else "Observation\n"+json.dumps(event)
        return event,following,session.status!="open"
    def grade(self,s,q):
        if self.inst.startswith("PR"): return s.grade()
        key=DATA[self.inst]/"private/answers.json"
        if self.inst.startswith("OL") and not key.exists():
            return {"grading":"score_on_author_host","status":s.status,"draft":s.draft}
        answer=read(key)[q["id"]]
        return {"GB":gift.grade,"MR":room.grade,"OL":letter.grade}[self.inst[:2]](s,answer)

    def execution_system(self, *, show_step_rewards):
        rules = public_rules(self.inst, show_step_rewards=True) if show_step_rewards else self.system
        parts = [rules, PROTOCOL, TURN_REMINDER]
        if self.inst.startswith("GB"):
            parts.append(gd.PACKING_REMINDER)
        return "\n\n".join(parts)

    def turn_prompt(self, method):
        return gd.OBSERVED_BOX_PROMPT if self.inst.startswith("GB") else None

    def opening_messages(self, user, method, context, *, show_step_rewards, observed_box=None):
        system = self.execution_system(show_step_rewards=show_step_rewards)
        if method == "direct20":
            kind, context = "experiences", self.reference_histories()
        elif method == "given_rules":
            kind = "rules"
        elif context:
            kind = "skill"
        else:
            kind, context = "none", ""
        body = with_reference(user["content"], kind, context)
        if observed_box is not None:
            body = gd.with_next_action(body, observed_box)
        return [block("system", system), block("user", body)]

    def case_opening(self, case, method, context, *, show_step_rewards, turn_prompt="default"):
        if turn_prompt == "default":
            turn_prompt = self.turn_prompt(method)
        observed_box = case["initial"]["box"] if turn_prompt == gd.OBSERVED_BOX_PROMPT else None
        return self.opening_messages(self.first_user(case), method, context, show_step_rewards=show_step_rewards,
                                     observed_box=observed_box)

    def play(self,method,q,context,model, *, show_step_rewards=False, action_protocol="default", turn_prompt="default"):
        folder=self.base/method/"cases"/q["id"]
        if action_protocol == "default":
            action_protocol = ACTION_PROTOCOLS[self.inst[:2]]
        protocol = {"action_protocol": action_protocol} if action_protocol else {}
        if turn_prompt == "default":
            turn_prompt = self.turn_prompt(method)
        session,user=self.start(q)
        messages = self.opening_messages(user, method, context, show_step_rewards=show_step_rewards,
                                         observed_box=session.items if turn_prompt == gd.OBSERVED_BOX_PROMPT else None)
        system_sha = hashlib.sha256(messages[0]["content"].encode()).hexdigest()
        prompt_sha = hashlib.sha256(compact(messages).encode()).hexdigest()
        if (folder/"RESULT.json").exists():
            saved = read(folder/"RESULT.json")
            if saved.get("show_step_rewards", False) != show_step_rewards:
                raise ValueError("Cached result uses different step feedback. Use a new output directory.")
            if model is not None and protocol and saved.get("action_protocol") != action_protocol:
                raise ValueError(f"Existing {self.inst} results use a different decoding protocol. Set a new BENCH_RUN_DIR.")
            if model is not None and saved.get("prompt_sha256") != prompt_sha:
                raise ValueError("Cached result uses a different executor prompt. Use a new output directory.")
            if not self.inst.startswith("PR") and "process_points" not in saved:
                scores = score_archive(self.inst, q, DATA[self.inst], folder/"episode.json")
                if any(saved.get(k) != v for k, v in scores.items()):
                    saved.pop("process_scoring", None)
                    saved.update(scores)
                    save(folder/"RESULT.json", saved)
            return saved
        scorer = None if self.inst.startswith("PR") else ProcessScore.for_case(self.inst, q, DATA[self.inst])
        if show_step_rewards and scorer and scorer.reward_for is None:
            raise ValueError("Live step feedback requires the case's grading key.")
        log=[]
        for turn in range(12):
            output=model.generate(messages,model.settings.test_tokens,{"phase":f"{method}/test/{q['id']}/{turn}",
                "paired_seed":stable_seed(f"{self.inst}/{q['id']}/{turn}"), **protocol})
            usable=output.closed and output.finish=="stop"
            event,following,done=self.step(session,output.final,usable)
            row = dict(action=output.final,usable=usable,event=event)
            if scorer:
                row = scorer.annotate(row)
            else:
                row.update(reward=session.env._last_reward, points=session.env.points)
            if show_step_rewards:
                live_event = {**event, "reward": row["reward"]}
                following = gd.live_observation(live_event) if self.inst.startswith("GB") else "Observation\n" + compact(live_event)
            if turn_prompt == gd.OBSERVED_BOX_PROMPT and not done:
                following = gd.with_next_action(following, event["box"])
            log.append(row)
            save(folder/"episode.json",log)
            messages.extend([block("assistant",output.final),block("user",following)])
            if done: break
        assert done
        result=self.grade(session,q)
        replay,_=self.start(q)
        for row in log:
            assert self.step(replay,row["action"],row["usable"])[0]==row["event"]
        assert self.grade(replay,q)==result
        if scorer:
            result.update(scorer.summary())
        result.update(**protocol,show_step_rewards=show_step_rewards,case=q["id"],instance=self.inst,method=method,calls=len(log),
                      exact=result.get("task_success",result.get("success")),
                      system_sha256=system_sha, prompt_sha256=prompt_sha)
        if type(result["exact"]) is bool and all("reward" in row for row in log):
            save(folder / "trajectory.json", trajectory(self.inst, q, log, result))
        save(folder/"RESULT.json",result)
        print(self.inst,method,q["id"],result["exact"],flush=True)
        return result

def work(items,func,workers=4):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures=[pool.submit(func,item) for item in items]
        return [f.result() for f in futures]

def fixed(inst,mode,port=None):
    env=Env(inst)
    model=Model(inst,env.base,port=port)
    workers = action_generation.WORKERS if inst.startswith("GB") else 4
    if mode == "given_rules":
        rules = env.rules()
        save(env.base / mode / "context.md", rules)
        return work(env.tests, lambda q: env.play(mode, q, rules, model), workers=workers)
    if mode=="baseline":
        jobs=[(q,m) for q in env.tests for m in ("direct","given_rules")]
        work(jobs,lambda job:env.play(job[1],job[0],env.rules() if job[1]=="given_rules" else "",model), workers=workers)
    elif mode == "direct20":
        work(env.tests, lambda q: env.play("direct20", q, "", model), workers=workers)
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
        work([(q,k) for q in env.tests for k in ctxs], lambda j:env.play(j[1],j[0],ctxs[j[1]],model), workers=workers)
    else:
        from native_methods import native
        native(env,model,mode)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("instance",choices=NAMES)
    parser.add_argument("mode",choices=["baseline","given_rules","direct20","qwen","trace2skill","skillpyramid_offline"])
    parser.add_argument("--port",type=int,help="Override the vLLM port for this instance.")
    args=parser.parse_args()
    fixed(args.instance,args.mode,port=args.port)
