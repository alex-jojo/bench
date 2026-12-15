"""Generate model-authored L1 cards and synthesize one L2 skill per instance."""
import argparse
import json
import subprocess
import sys
import time
from functools import lru_cache, partial
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from .task_effects import PUBLIC_SCHEMAS
from .bucket_skills import dump, generate_instance, l1_reuse_plan

SYSTEM = """Use the public task context below to interpret fields, actions, and feedback. You are synthesizing one clean, non-contradictory operational SKILL.md for a single environment instance from a set of bucket-level observation cards. Treat the cards as evidence, not as infallible rules."""

USER = """You are given all L1 observation cards for one environment instance. Each card
contains a bucket ID, sample count, exact event, observed effect, and candidate
pre-action facts. Use the accompanying member records to check candidate rules.

Write one concise English Markdown skill that a test-time agent can apply using
only information available before its decision.

1. Compare cards for the same decision. For a fixed action or submitted label,
   contrast different outcomes. For a choice among actions or labels, also check
   relevant competing choices. Test each proposed condition against the member
   records, including records outside its source bucket.

2. State the narrowest justified decision rule. A shared fact is a candidate
   condition. Absence of an observed counterexample does not establish an
   unconditional rule. If a rule works throughout the observed cases but its
   wider scope is uncertain, state its observed scope. Treat a contradictory
   record as evidence to narrow or withdraw the rule, regardless of bucket size.

3. Combine branches or assign priority only when the evidence distinguishes
   them. If two explanations fit the same records and would lead to different
   actions on a new case, identify that case as unresolved. Keep each decision
   in one place so that later instructions cannot silently override it.

4. Preserve the meaning of the feedback. Incorrect feedback excludes only the
   submitted answer for that case. A read reports a value. A state difference
   describes a recorded change. A terminal result applies to the submission.
   Missing information leaves the corresponding result unknown. Use outcomes
   to assess a rule, never as inputs to the test-time decision.

5. Return only the Markdown skill. Under "## Operational Rules", give actionable
   rules with exact action names, arguments, values, and supporting bucket IDs.
   Under "## Unresolved / Low-Evidence Cases", list only ambiguities that would
   change an action or prediction, citing the relevant bucket IDs. Omit this
   section if there are none. If no operational rule is supported, say so."""

MODEL = "Qwen3-8B"
CONTEXT = 32768



def model_factory(gpu, port):
    from skill_experiments.model import ContextLimit, RecordedModel, Settings
    base = f"http://127.0.0.1:{port}"
    uuid = subprocess.check_output(
        ["nvidia-smi", "-i", str(gpu), "--query-gpu=uuid", "--format=csv,noheader"],
        text=True).strip()

    for attempt in range(60):
        try:
            with urlopen(base + "/v1/models", timeout=5) as response:
                served, = json.load(response)["data"]
            if served["id"] == MODEL and served["max_model_len"] == CONTEXT:
                break
        except (URLError, TimeoutError):
            pass
        time.sleep(5)
    else:
        raise RuntimeError(f"{MODEL} failed to become ready on GPU {gpu}")

    def post(path, payload):
        request = Request(base + path, json.dumps(payload).encode(), {"Content-Type": "application/json"})
        with urlopen(request, timeout=14400) as response:
            return json.load(response)

    @lru_cache(maxsize=16)
    def count(serialized, thinking):
        response = post("/tokenize", {"model": MODEL, "messages": json.loads(serialized),
                                      "add_generation_prompt": True,
                                      "chat_template_kwargs": {"enable_thinking": thinking}})
        if response["max_model_len"] != CONTEXT:
            raise RuntimeError("Unexpected tokenization context window")
        return response["count"]

    def transport(payload, metadata):
        raw = post("/v1/chat/completions", payload)
        message = raw["choices"][0]["message"]
        if isinstance(message.get("reasoning"), str) and not message.get("reasoning_content"):
            message["reasoning_content"] = message["reasoning"]
        raw["local_runtime"] = {"physical_gpu_index": gpu, "physical_gpu_uuid": uuid,
                                "enable_thinking": payload["chat_template_kwargs"]["enable_thinking"],
                                "effective_top_k": payload["top_k"], "max_output_tokens": payload["max_tokens"]}
        return raw

    class AuthorModel(RecordedModel):
        def __init__(self, output):
            super().__init__(output, Settings(model=MODEL, timeout=14400, enable_thinking=True),
                             self.input_tokens, transport, actual=True,
                             endpoints={"extraction": {"base_url": base + "/v1", "gpu_index": gpu, "gpu_uuid": uuid}})

        def input_tokens(self, messages):
            return count(json.dumps(messages, ensure_ascii=False), self.settings.enable_thinking)

        def generate(self, messages, budget, metadata, **kwargs):
            remaining = self.settings.context_window - self.input_tokens(messages)
            if remaining < 1:
                raise ContextLimit("Full prompt exceeds the server context window")
            return super().generate(messages, min(remaining, budget), metadata, **kwargs)

    return AuthorModel


def synthesis_messages(public_context, rows):
    cards = []
    for row in rows:
        bucket = row["bucket"]
        members = [{key: member[key] for key in ("case", "action_id", "condition", "outcome", "terminal_feedback")
                    if key in member} for member in bucket["evidence"]]
        cards.append({"bucket_id": bucket["id"], "n": len(members), "event": bucket["event"],
                      "effect": bucket["effect"], "skill": row["skill"], "members": members})
    return [{"role": "system", "content": SYSTEM + "\n\n" + public_context},
            {"role": "user", "content": USER + "\n\n" + json.dumps(cards, ensure_ascii=False, separators=(",", ":"))}]


def load_l1(inputs, instance, args, factory, scope, data, *, generate=generate_instance):
    root = args.output / "L1" / scope
    check = getattr(args, "l1_check", None)
    if ((inputs.family == "dependency" and check in ("predict", "predict_cross"))
            or (inputs.family in ("state_prediction", "boolean", "multi_select") and check == "predict_cross")):
        generate = partial(generate, predictive=True)
    tasks = None
    if args.l1_root is not None:
        archive = json.loads((args.l1_root / instance / "skills.json").read_bytes())
        tasks = [task for task, saved in l1_reuse_plan(archive, data, instance) if saved is None]
        if not tasks:
            return archive
        root = args.output / "L1-rebuilt" / scope
        if root.resolve() == args.l1_root.resolve():
            raise ValueError("Choose a rebuild output separate from the archived L1 cards")
    for retry in range(3):
        try:
            generate(inputs, instance, args.buckets, root, args.workers, factory, args.gpu, MODEL, tasks=tasks)
            break
        except RuntimeError as exc:
            if retry == 2 or not str(exc).startswith("Some buckets are incomplete"):
                raise
            print(instance, "retrying incomplete L1 buckets", flush=True)
    generated = json.loads((root / instance / "skills.json").read_bytes())
    if tasks is None:
        return generated
    replacements = {row["bucket"]["id"]: row for row in generated}
    return [replacements.get(row["bucket"]["id"], row) for row in archive]


def run_instance(inputs, instance, args, factory):
    from .l2_refinement import refine
    from .effect_buckets import for_family
    data = for_family(json.loads(args.buckets.read_bytes()), inputs.family)
    scope = inputs.family if data.get("schema") in PUBLIC_SCHEMAS else ""
    rows = load_l1(inputs, instance, args, factory, scope, data)
    folder = args.output / "L2" / scope / instance
    refine(inputs, instance, rows, data, folder,
           factory, args.workers, args.max_reflections)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instances", nargs="+")
    parser.add_argument("--family", help="Disambiguate benchmark instance IDs")
    parser.add_argument("--gpu", type=int, required=True)
    parser.add_argument("--port", type=int, required=True, help="Local vLLM port for the supplied GPU")
    parser.add_argument("--buckets", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--l1-root", type=Path, help="Reuse completed L1 outputs from this directory")
    parser.add_argument("--max-reflections", type=int, choices=range(4), default=3)
    args = parser.parse_args()
    from skill_experiments.family_inputs import FamilyInputs
    from .python_triples import resolve
    families = json.loads(args.buckets.read_bytes()).get("families", {})
    for iid in args.instances:
        if args.family and iid in families and families[iid] != args.family:
            parser.error(f"{iid} belongs to {families[iid]} in the supplied buckets")
    factory = model_factory(args.gpu, args.port)
    args.output.mkdir(parents=True, exist_ok=True)
    results = {}
    for instance in args.instances:
        family = None
        try:
            family, _ = resolve(instance, args.family or families.get(instance))
            inputs = FamilyInputs(family, instance)
            run_instance(inputs, instance, args, factory)
            results[instance] = {"status": "completed"}
        except Exception as exc:
            print(instance, repr(exc), flush=True)
            results[instance] = {"status": "failed", "error": repr(exc)}
        status_root = args.output / family if families and family else args.output
        status_root.mkdir(parents=True, exist_ok=True)
        dump(status_root / f"gpu{args.gpu}-status.json", results)
    return int(any(row["status"] == "failed" for row in results.values()))


if __name__ == "__main__":
    sys.exit(main())
