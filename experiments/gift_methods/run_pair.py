"""Run the two native methods against one loopback Qwen server on GPU 1."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import sys
from threading import Lock
import traceback
from urllib.request import Request, urlopen
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from skill_experiments.public_rules import with_public_rules
from skill_experiments.model import ContextLimit, IncompleteSkill
from offline_skill_pyramid.bridge import build, build_summary, verify_build
from offline_skill_pyramid.core import tree as tree_hashes, upstream
from offline_skill_pyramid.case_creation import create_case_skill
from gift_box_env.core import Box
from experiments.gift_methods import action_generation
from experiments.process_rewards import ProcessScore
from gift_box_env.dataset import execution_messages, induction_messages, live_observation, questions
from gift_inputs import GiftInputs, INSTANCES, preflight


METHODS = ("trace2skill", "skillpyramid_offline")


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def seed_for(label):
    return int.from_bytes(hashlib.sha256(label.encode()).digest()[:4], "big") % (2**31)


def verified_leaf(env, ident, path, serialize):
    messages = env.induction(ident)
    phase = "induction/" + ident
    seed = seed_for(env.inst + "/" + phase + "/" + serialize(messages))
    key = hashlib.sha256(serialize([phase, messages, 16384, seed]).encode()).hexdigest()
    call = env.base / "calls" / key
    request = call / "request.json"
    if not request.is_file() or json.loads(request.read_bytes())["messages"] != messages:
        raise ValueError(f"Regenerate {env.inst}/{ident} with the current induction prompt.")
    text = path.read_bytes().decode("utf-8")
    if decode(json.loads((call / "response.json").read_bytes())).skill() != text:
        raise ValueError(f"Frozen leaf differs from the recorded response: {env.inst}/{ident}")
    return text


def decode(raw):
    from skill_experiments.model import Generation

    choice, = raw["choices"]
    thinking, separator, final = choice["text"].partition("</think>")
    closed = bool(separator) and "</think>" not in final
    return Generation(raw, final.strip() if closed else "", thinking, closed, choice["finish_reason"])


class Qwen:
    def __init__(self, args, group, label):
        from skill_experiments.model import Settings
        from transformers import AutoTokenizer

        self.settings = Settings(extraction_tokens=16384, individual_tokens=16384,
                                 test_tokens=action_generation.TEST_TOKENS)
        self.url = f"http://127.0.0.1:{args.port}/v1/completions"
        self.port = args.port
        self.tokenizer = AutoTokenizer.from_pretrained(args.weights, local_files_only=True)
        self.group, self.label = group, label
        self.lock, self.calls = Lock(), []

    def post(self, payload):
        request = Request(self.url, data=json.dumps(payload).encode(),
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=self.settings.timeout) as response:
            return json.load(response)

    def generate(self, messages, budget, metadata):
        with self.lock:
            n = len(self.calls) + 1
            self.calls.append(metadata)
        ids = self.tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                                 enable_thinking=True)
        if len(ids) + budget > self.settings.context_window:
            raise ContextLimit(f"Context limit exceeded: {len(ids)} + {budget}")
        folder = self.group / "calls" / f"{n:05}"
        seed = metadata.get("paired_seed", seed_for(f"{self.label}/{n}/{metadata['phase']}"))
        params = dict(model=self.settings.model, max_tokens=budget, seed=seed, temperature=.6,
                      top_p=.95, top_k=20, stop_token_ids=[151645, 151643], n=1)
        if metadata.get("action_protocol") == action_generation.PROTOCOL:
            return action_generation.generate_action(self.post, self.tokenizer, ids, messages,
                                                     params, metadata, folder, self.port)
        save(folder / "request.json", dict(messages=messages, settings=params, input_tokens=len(ids),
                                          metadata=metadata))
        raw = self.post({**params, "prompt": ids})
        save(folder / "response.json", raw)
        if raw["model"] != self.settings.model or raw["usage"]["prompt_tokens"] != len(ids):
            raise ValueError("Model identity or input token count differs from request")
        return decode(raw)


class PyramidModel:
    model_name = "Qwen3-4B"

    def __init__(self, qwen, phase, public_rules):
        self.qwen, self.phase = qwen, phase
        self.public_rules = public_rules
        self.failure = None
        self.stages = []

    def generate(self, prompt, system_prompt=None):
        messages = [{"role": "system", "content": system_prompt}] if system_prompt else []
        if self.phase.startswith("create/"):
            self.stages.append(json.loads(prompt)["stage"])
        return self.generate_messages([*messages, {"role": "user", "content": prompt}])

    def generate_messages(self, messages):
        try:
            return self.qwen.generate(with_public_rules(messages, self.public_rules), self.qwen.settings.extraction_tokens,
                                      {"phase": self.phase}).skill()
        except Exception as error:
            self.failure = error
            raise

    def raise_if_failed(self):
        if self.failure is not None:
            raise self.failure


def pyramid(args, store, group, adapter, model):
    source = group / "seeds"
    for row in adapter.training(store):
        rid = row["id"]
        context = model.generate(induction_messages(args.data / store, rid), model.settings.individual_tokens,
                                 {"phase": "seed/" + rid}).skill()
        ident = f"gift-{store.lower()}-{rid.lower()}"
        heading = next((line.lstrip("# ").strip() for line in context.splitlines() if line.startswith("#")),
                       f"Gift-packing skill from {rid}")
        save(source / "L0" / ident / "SKILL.md",
             f"---\nname: {ident}\ndescription: {json.dumps(heading)}\n---\n" + context)
    return build(store, source, group, PyramidModel(model, "offline_build", adapter.public_rules(store)), args.pyramid)


def cached_build(group, instance, native_root):
    path = group / "receipt.json"
    if not path.is_file():
        if (group / "cases").exists():
            raise ValueError(f"{instance}: cached cases have no build receipt. Use a fresh run directory.")
        return None
    receipt = json.loads(path.read_bytes())
    upstream(native_root)
    # Only the completed attempt in this instance may supply its cached cases.
    build_dir = Path(receipt["receipt_path"]).resolve().parent
    if build_dir.parent.parent != (group / "builds").resolve() or build_dir.name != "build":
        raise ValueError(f"{instance}: cached build belongs to a different attempt directory")
    return verify_build(receipt, instance, group / "seeds", build_dir)


def case_skill(group, adapter, question, receipt, model, destination):
    if destination.is_file():
        case = group / "cases" / question["id"]
        source = case / "creation_input.json"
        if not source.is_file() or json.loads(source.read_bytes()) != adapter.creation_inputs(question):
            raise ValueError(f"Cached skill used different creation inputs: {destination}. Use a fresh BENCH_RUN_DIR.")
        created = case / "creation.json"
        cached = destination.read_text(encoding="utf-8")
        if not created.is_file() or json.loads(created.read_bytes())["skill"]["content"] != cached:
            raise ValueError(f"Cached skill differs from the frozen build's creation result: {destination}")
        return cached
    skill = task_skill(group, adapter, question, receipt, model)
    save(destination, skill)
    return skill


def schedule_cases(env, model, group, attempt, adapter, receipt, players):
    futures = {}
    failed = []
    for q in env.tests:
        qid = q["id"]
        folder = group / "cases" / qid
        try:
            skill = case_skill(attempt, adapter, q, receipt, model, folder / "skill.md")
        except (ContextLimit, IncompleteSkill) as exc:
            save(folder / "creation_error.json", {"case": qid, "tested": False, "reason": str(exc)})
            failed.append(qid)
            continue
        futures[qid] = players.submit(env.play, "skillpyramid_offline", q, skill, model)
    for future in futures.values():
        future.result()
    save(group / "case_summary.json", {"planned": len(env.tests), "tested": len(futures),
                                       "status": "partial" if failed else "complete", "failed_cases": failed,
                                       "pyramid_build": build_summary(receipt)})


def task_skill(group, adapter, question, receipt, model):
    from skill_pyramid import api

    root = Path(receipt["pyramid_dir"])
    if tree_hashes(root) != receipt["pyramid_files"]:
        raise RuntimeError("Frozen pyramid changed")
    folder = group / "cases" / question["id"]
    inputs = adapter.creation_inputs(question)
    save(folder / "creation_input.json", inputs)
    phase = PyramidModel(model, "create/" + question["id"], adapter.public_rules(receipt["instance"]))
    with patch.object(api, "_build_prompt_model", return_value=phase):
        result = create_case_skill(api, **inputs, output_root=folder, pyramid_root=root, retrieval_backend="bm25",
                                  top_k=5, config=api.load_config(receipt["config_path"]), save=False)
    phase.raise_if_failed()
    if phase.stages != ["FRAMEWORK_CONSTRUCTION", "DETAIL_INSTANTIATION"]:
        raise ValueError("Incomplete native task-skill creation")
    if not result.skill.content.strip():
        raise IncompleteSkill("Empty task skill")
    save(folder / "creation.json", result.to_dict())
    return result.skill.content


def play(data, store, case, skill, model, folder):
    messages = execution_messages(data / store, case, "skill", skill)
    session, history = Box(), []
    scorer = ProcessScore.for_case(store, {"id": case}, data / store)
    while session.status == "open":
        seed = seed_for(f"gift/{store}/{case}/{session.calls}")
        output = model.generate(messages, model.settings.test_tokens,
                                {"phase": f"play/{case}/{session.calls}", "paired_seed": seed,
                                 "action_protocol": action_generation.PROTOCOL})
        action = output.final if output.closed and output.finish == "stop" else None
        event = session.step(action)
        history.append(scorer.annotate({"action": action, "event": event, "finish": output.finish}))
        save(folder / "episode.json", history)
        messages.extend([{"role": "assistant", "content": output.final},
                         {"role": "user", "content": live_observation(event)}])
    replay = Box()
    for step in history:
        if replay.step(step["action"]) != step["event"]:
            raise RuntimeError("Recorded action and environment observation differ")
    return {"case": case, "tested": True, "calls": replay.calls, "items": replay.items,
            "status": replay.status, **scorer.summary()}


def worker(args, store, method):
    from skill_experiments.trace2skill import UpstreamTrace2Skill

    group = args.output / store / method
    group.mkdir(parents=True, exist_ok=False)
    adapter = GiftInputs(args.data)
    model = Qwen(args, group, store + "/" + method)
    cases = questions(args.data / store)
    rows = []
    try:
        if method == "trace2skill":
            learned = UpstreamTrace2Skill(args.trace).extract(adapter, store, group / "extraction", model)
            save(group / "context.txt", learned)
        else:
            receipt = pyramid(args, store, group, adapter, model)
        for case in cases:
            folder = group / "cases" / case["id"]
            try:
                skill = learned if method == "trace2skill" else task_skill(group, adapter, case, receipt, model)
                save(folder / "skill.md", skill)
                result = play(args.data, store, case["id"], skill, model, folder)
            except Exception:
                result = {"case": case["id"], "tested": False, "error": traceback.format_exc()}
            rows.append(result)
            save(folder / "result.json", result)
        if method == "skillpyramid_offline":
            if tree_hashes(Path(receipt["pyramid_dir"])) != receipt["pyramid_files"]:
                raise RuntimeError("Evaluation modified the frozen pyramid")
    except Exception:
        error = traceback.format_exc()
        save(group / "failure.txt", error)
        rows = [{"case": q["id"], "tested": False, "error": error} for q in cases]
    save(group / "results.json", rows)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--trace", required=True, type=Path)
    parser.add_argument("--pyramid", required=True, type=Path)
    parser.add_argument("--weights", required=True, type=Path)
    parser.add_argument("--port", required=True, type=int)
    parser.add_argument("--workers", type=int, choices=range(1, action_generation.WORKERS + 1),
                        default=action_generation.WORKERS)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    save(args.output / "inputs.json", preflight(args.data))
    sys.path.insert(0, str(args.pyramid.resolve()))
    with urlopen(f"http://127.0.0.1:{args.port}/v1/models", timeout=15) as reply:
        if "Qwen3-4B" not in {r["id"] for r in json.load(reply)["data"]}:
            raise RuntimeError("Qwen3-4B model is unavailable")
    results = {m: {} for m in METHODS}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        jobs = {pool.submit(worker, args, s, m): (s, m) for s in INSTANCES for m in METHODS}
        for job in as_completed(jobs):
            store, method = jobs[job]
            try:
                results[method][store] = job.result()
            except Exception:
                error = traceback.format_exc()
                results[method][store] = [{"case": q["id"], "tested": False, "error": error}
                                          for q in questions(args.data / store)]
            save(args.output / "results.json", results)
    summary = {}
    for method, stores in results.items():
        rows = [r for group in stores.values() for r in group]
        tested = [r for r in rows if r["tested"]]
        summary[method] = {"planned": 144, "tested": len(tested), "untested": len(rows) - len(tested)}
        if method == "skillpyramid_offline":
            builds = {}
            for store in stores:
                receipt = args.output / store / method / "build/BUILD_RECEIPT.json"
                if receipt.is_file():
                    builds[store] = build_summary(json.loads(receipt.read_bytes()))
            summary[method]["pyramid_builds"] = builds
    save(args.output / "summary.json", summary)
    print(json.dumps(summary), flush=True)
    return 1 if any(m["tested"] != m["planned"] for m in summary.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
