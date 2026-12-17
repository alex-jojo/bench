"""Run the pinned offline SkillRefiner on one instance using benchmark-owned model calls."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from .public_rules import skill_rules, with_public_rules
from .model import IncompleteSkill, save, validate_english
from .history_rewards import reward_guide
from .skillrefiner_format import CLUSTER_FORMAT_PROTOCOL, REJECTION_EFFECT, format_response
from . import skillrefiner_state as legacy_state
from . import skillrefiner_summary as single_summary
from . import skillrefiner_prompts as refinement

REVISION = "5d595de4eca6451cece5251327cf23fb8c1de5be"
LOCAL_EMBEDDING = "Qwen/Qwen3-Embedding-0.6B"
PUBLIC_RULES_V2 = "upstream_skillrefiner_public_rules_v2"
JSON_FORMAT_V3 = "upstream_skillrefiner_json_format_v3"
QWEN_CONTEXT_V4 = "upstream_skillrefiner_qwen_context_v4"
PROTOCOL = CLUSTER_FORMAT_PROTOCOL


def digest(data):
    return hashlib.sha256(data).hexdigest()


def mail_events(record, reward):
    if record["synthetic"] is not True or record["is_real_model_rollout"] is not False:
        raise ValueError("Expected a synthetic training submission")
    step, = record["steps"]
    if step["observation"]["label_correct"] is not reward:
        raise ValueError("Inconsistent binary feedback")
    return [
        ("initial_observation", record["initial_observation"]),
        ("submission", {"action": step["action"]}),
        ("environment_feedback", {"label_correct": reward, "task_success": reward}),
    ]


def history_events(history):
    trace, = history.pop("trajectories")
    steps = trace.pop("steps")
    terminal = {k: trace.pop(k) for k in ("terminal", "outcome", "terminal_reward", "end_action",
                                          "end_reason", "terminal_observation") if k in trace}
    return [("task_context", history), ("initial", trace),
            *(("step", step) for step in steps), ("terminal", terminal)]


def inputs(adapter, instance, *, summary_profile=single_summary.PROFILE, aligned=True):
    traces, rewards = [], {}
    prompts = {}
    if summary_profile not in (single_summary.PROFILE, legacy_state.STATE_SUMMARY, None):
        raise ValueError(f"Unknown SkillRefiner summary prompt: {summary_profile}")
    records = adapter.training(instance)
    current_rules = skill_rules(adapter, instance, records)
    if aligned:
        rules = current_rules
    elif instance[:2] in ("GB", "MR", "OL", "PR") and getattr(adapter, "name", None) not in ("pr01", "pr01_legacy_eight"):
        if getattr(adapter, "protocol", None) == "selection":
            from multi_select import public_rules
        else:
            from experiments.four_systems.public_rules import public_rules
        rules = public_rules(instance)
    else:
        rules = adapter.public_rules(instance)
    baseline = adapter
    fallback_rows = None
    if summary_profile == single_summary.PROFILE and not (hasattr(adapter, "induction_messages") or hasattr(adapter, "pack")):
        # Older multi-select launchers expose training callbacks and a public seed only.
        from .family_inputs import FamilyInputs
        baseline = FamilyInputs("multi_select", instance, protocol=getattr(adapter, "protocol", None))
        fallback_rows = {r["id"]: r for r in baseline.training(instance)}
    for record in records:
        ident = adapter.training_id(record)
        trace_id = f"{instance}/{ident}"
        reward = adapter.success(record)
        if trace_id in rewards or type(reward) is not bool:
            raise ValueError(f"Invalid training ID or reward: {trace_id}")
        rewards[trace_id] = reward
        if summary_profile == single_summary.PROFILE:
            if fallback_rows is not None and fallback_rows.get(ident) != record:
                raise ValueError(f"Baseline evidence differs from the public trajectory for {trace_id}")
            messages = (baseline.induction_messages(instance, ident) if hasattr(baseline, "induction_messages")
                        else baseline.pack["induction"][ident])
            if not aligned and instance[:2] in ("GB", "PR") and current_rules != rules:
                # Reconstruct v3 summaries from before the shared multi-select context was added.
                system, user = messages
                messages = [{**system, "content": system["content"].replace(current_rules, rules, 1)}, user]
            if legacy_state.uses_state_summaries(adapter):
                legacy_state.check_state_evidence(adapter, instance, record, messages[1])
            prompts[trace_id] = single_summary.from_single_baseline(messages)
        elif summary_profile == legacy_state.STATE_SUMMARY:
            prompts[trace_id] = legacy_state.summary_messages(adapter, instance, record, rules)
        if getattr(adapter, "bool_protocol", False) or getattr(adapter, "skill_schema", None):
            spans = [{"span_id": "1", "name": "trajectory", "output_text": json.dumps(record, ensure_ascii=False)}]
        else:
            if hasattr(adapter, "refinement_history"):
                events = history_events(adapter.refinement_history(instance, record))
            elif instance[:2] in ("GB", "PR", "MR", "OL"):
                initial = {k: v for k, v in record.items() if k not in ("steps", "outcome", "task_success")}
                if instance.startswith(("MR", "OL")) and "messages" in record:
                    initial = {"id": ident, "work_order": record["messages"][1]["content"]}
                events = [("task_context", {"step_reward_guide": reward_guide(instance)}),
                          ("initial", initial), *(("step", step) for step in record["steps"]),
                          ("terminal", {"task_success": reward})]
            else:
                events = mail_events(record, reward)
            # The official serializer retains only output_text from a raw span.
            spans = [{"span_id": str(index), "name": name,
                      "output_text": json.dumps({name: value}, ensure_ascii=False)}
                     for index, (name, value) in enumerate(events, 1)]
        traces.append(json.dumps({"trace_id": trace_id, "spans": spans}, ensure_ascii=False))
    if len(rewards) != 20 or sum(rewards.values()) != 10:
        raise ValueError("Expected twenty histories with ten successes for this instance")
    data = {"public_rules.txt": rules.encode(),
            "seed_skill.md": adapter.seed().encode(),
            "traces.jsonl": ("\n".join(traces) + "\n").encode(),
            "binary_rewards.json": (json.dumps(rewards) + "\n").encode()}
    if summary_profile is not None:
        filename = single_summary.PROMPTS_FILE if summary_profile == single_summary.PROFILE else legacy_state.PROMPTS_FILE
        data[filename] = json.dumps(prompts, ensure_ascii=False).encode()
    return data


def prepare(adapter, instance, folder):
    data = inputs(adapter, instance)
    for name, value in data.items():
        validate_english(value.decode("utf-8"), name)
        save(folder / "inputs" / name, value)
    return {name: digest(value) for name, value in data.items()}


def load_skill(folder, adapter, instance, *, require_actual=False, expected_protocol=None):
    receipt = json.loads((folder / "FROZEN.json").read_bytes())
    run = json.loads((folder / "run.json").read_bytes())
    protocol = run.get("protocol")
    known_protocol = protocol in {"synthetic_binary_feedback_v2", "synthetic_binary_feedback_v3",
                                  "synthetic_binary_feedback_v4", "upstream_skillrefiner_v1", PUBLIC_RULES_V2, JSON_FORMAT_V3, QWEN_CONTEXT_V4, PROTOCOL}
    if protocol is None:
        known_protocol = run.get("synthetic_summary_prompt") == "synthetic_correctness_only_v1"
    if expected_protocol is not None:
        allowed = (expected_protocol,) if isinstance(expected_protocol, str) else expected_protocol
        if protocol not in allowed:
            raise ValueError(f"Expected SkillRefiner protocol {expected_protocol}, found {protocol!r}")
    raw = (folder / "SKILL.md").read_bytes()
    profile = run.get("summary_prompt")
    if profile != receipt.get("summary_prompt"):
        raise ValueError(f"Inconsistent SkillRefiner summary prompt for {instance}")
    for key in ("refinement_prompt", "refinement_family"):
        if run.get(key) != receipt.get(key):
            raise ValueError(f"Inconsistent SkillRefiner {key} for {instance}")
    if run.get("refinement_prompt", refinement.UPSTREAM) not in (*refinement.INSTANCE_PROFILES, refinement.UPSTREAM):
        raise ValueError(f"Unknown SkillRefiner prompt profile for {instance}")
    if (run.get("refinement_prompt") in refinement.INSTANCE_PROFILES
            and run.get("refinement_family") != refinement.family_for(adapter, instance)):
        raise ValueError(f"Unexpected SkillRefiner family for {instance}")
    data = inputs(adapter, instance, summary_profile=profile, aligned=protocol in (QWEN_CONTEXT_V4, PROTOCOL))
    evidence = {name: digest(value) for name, value in data.items()}
    if protocol not in (PUBLIC_RULES_V2, JSON_FORMAT_V3, QWEN_CONTEXT_V4, PROTOCOL):
        evidence.pop("public_rules.txt")
    archived = {name: digest((folder / "inputs" / name).read_bytes()) for name in evidence}
    if require_actual and receipt.get("source") != "actual_model_api":
        raise ValueError("A live evaluation requires a skill built from recorded model responses")
    if (receipt.get("instance") != instance or receipt.get("revision") != REVISION
            or receipt.get("protocol") != protocol or not known_protocol
            or receipt.get("input_sha256") != evidence or archived != evidence or receipt.get("sha256") != digest(raw)
            or (folder / "official/combined/proposed_skill.md").read_bytes() != raw
            or not raw.strip()):
        raise ValueError(f"SkillRefiner skill or its training provenance differs for {instance}")
    if protocol == PROTOCOL and (run.get("instance") != instance or run.get("revision") != REVISION
                                 or run.get("input_sha256") != evidence or profile != single_summary.PROFILE):
        raise ValueError(f"SkillRefiner run configuration differs for {instance}")
    return raw.decode()


def verified_refinement(folder, adapter, instance, skills, *, require_actual):
    from .skillrefiner_format import refinement_summary
    metadata = refinement_summary(folder)
    frozen = load_skill(folder, adapter, instance, require_actual=require_actual, expected_protocol=PROTOCOL)
    counts = json.loads((folder / "JSON_FORMAT.json").read_bytes())["counts"]
    if counts != json.loads((folder / "FROZEN.json").read_bytes())["format_counts"]:
        raise ValueError("Refinement format counts differ from the stage audit")
    if any(text != frozen for text in skills):
        raise ValueError("Evaluation context differs from the verified SkillRefiner output")
    return metadata


class SkillRefiner:
    def __init__(self, config=None):
        if config is None:
            default = next((root / ".skillrefiner-runtime/runtime.local.json" for root in Path(__file__).resolve().parents
                            if (root / ".skillrefiner-runtime/runtime.local.json").is_file()), None)
            config = os.environ.get("BENCH_SKILLREFINER_RUNTIME") or default
        if not config:
            raise ValueError("Set BENCH_SKILLREFINER_RUNTIME to the runtime configuration JSON")
        self.runtime = json.loads(Path(config).read_bytes())
        self.refinement_prompt = self.runtime.get("refinement_prompt", refinement.PROFILE)
        if self.refinement_prompt not in (*refinement.INSTANCE_PROFILES, refinement.UPSTREAM):
            raise ValueError(f"Unknown SkillRefiner prompt profile: {self.refinement_prompt}")
        self.upstream = Path(self.runtime["upstream"]).resolve()
        self.encoder = None

    def check(self):
        head = subprocess.check_output(["git", "-C", self.upstream, "rev-parse", "HEAD"], text=True).strip()
        dirty = subprocess.check_output(["git", "-C", self.upstream, "status", "--porcelain"], text=True)
        if head != REVISION or dirty.strip():
            raise ValueError("SkillRefiner requires a clean checkout at " + REVISION)
        if not Path(self.runtime["python"]).is_file():
            raise ValueError("SkillRefiner Python interpreter is missing")

    def extract(self, adapter, instance, folder, model):
        self.check()
        folder = folder.resolve()
        folder.mkdir(parents=True, exist_ok=False)
        evidence = prepare(adapter, instance, folder)
        rules = (folder / "inputs/public_rules.txt").read_text(encoding="utf-8")
        config = {key: self.runtime[key] for key in ("python", "upstream", "cache_dir", "embedding_model", "embedding_base_url")}
        if self.runtime.get("packages"):
            config["packages"] = self.runtime["packages"]
        config.update(instance=instance, model=model.settings.model, revision=REVISION, input_sha256=evidence,
                      protocol=PROTOCOL)
        profiles = {"summary_prompt": single_summary.PROFILE, "refinement_prompt": self.refinement_prompt}
        if self.refinement_prompt in refinement.INSTANCE_PROFILES:
            profiles["refinement_family"] = refinement.family_for(adapter, instance)
        config.update(profiles)
        save(folder / "run.json", config)
        format_audit = {"counts": {stage: {"valid": 0, "repaired": 0, "rejected": 0}
                                   for stage in REJECTION_EFFECT}, "records": []}
        cache = Path(config["cache_dir"])
        cache.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, PYTHONNOUSERSITE="1", NUMBA_CACHE_DIR=str(cache / "numba"),
                   XDG_CACHE_HOME=str(cache), MPLCONFIGDIR=str(cache / "matplotlib"),
                   LITELLM_LOCAL_MODEL_COST_MAP="True", NUMBA_NUM_THREADS="1",
                   OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
        env["PYTHONPATH"] = os.pathsep.join(str(p) for p in (self.upstream, config.get("packages")) if p)
        command = [config["python"], "-B", "-u", str(Path(__file__).resolve().with_name("skillrefiner_worker.py")), str(folder)]
        with (folder / "worker.log").open("w", encoding="utf-8") as log, subprocess.Popen(
                command, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log,
                text=True, encoding="utf-8") as child:
            try:
                for line in child.stdout:
                    request = json.loads(line)
                    if request["kind"] == "embedding":
                        if config["embedding_model"] != LOCAL_EMBEDDING:
                            raise ValueError("Unexpected request for a benchmark-local embedding")
                        if self.encoder is None:
                            from .qwen_embedding import QwenEncoder
                            self.encoder = QwenEncoder()
                        reply = self.encoder.encode([request["text"]])[0].tolist()
                    elif request["kind"] == "completion":
                        target = {key: request[key] for key in ("format_stage", "trace_id", "cluster_id",
                                                                "polarity", "cluster_trace_ids") if key in request}
                        messages = request["messages"]
                        if target.get("format_stage") != "summary":
                            messages = with_public_rules(messages, rules)
                        generation = model.generate(messages, model.settings.extraction_tokens,
                            {"endpoint": "extraction", "instance": instance, "condition": "skillrefiner",
                             "phase": "skillrefiner/completion", **target}, language_messages=())
                        reply = {"usage": generation.raw["usage"],
                                 "text": generation.raw["choices"][0]["message"]["content"]}
                        if target:
                            stage = target["format_stage"]
                            record = {**target, "call": model.calls[-1]["folder"]}
                            try:
                                reply["text"], outcome = format_response(
                                    stage, generation.final, generation.closed, generation.finish,
                                    polarity=target.get("polarity"))
                            except (ValueError, RecursionError) as exc:
                                outcome = "rejected"
                                reply["format_error"] = record["reason"] = str(exc)
                                reply["text"] = None
                                record["effect"] = REJECTION_EFFECT[stage]
                                print(f"{instance} {stage} {record['call']}: {record['effect']} ({exc})",
                                      file=sys.stderr, flush=True)
                            else:
                                if stage == "audit":
                                    record["supported"] = json.loads(reply["text"])["supported"]
                            format_audit["counts"][stage][outcome] += 1
                            format_audit["records"].append({**record, "status": outcome})
                            save(folder / "JSON_FORMAT.json", format_audit)
                    else:
                        raise ValueError("Unexpected SkillRefiner worker request")
                    child.stdin.write(json.dumps(reply, ensure_ascii=False) + "\n")
                    child.stdin.flush()
                status = child.wait()
            finally:
                if child.poll() is None:
                    child.kill()
        if status == 3:
            raise IncompleteSkill(f"No surviving cluster proposal for {instance}. See {folder}/worker.log")
        if status == 4:
            raise IncompleteSkill(f"Merge returned no usable skill for {instance}. See {folder}/worker.log")
        if status:
            raise RuntimeError(f"SkillRefiner worker exited {status}. See {folder}/worker.log")
        raw = (folder / "official/combined/proposed_skill.md").read_bytes()
        if not raw.strip():
            raise IncompleteSkill(f"Empty SkillRefiner proposal for {instance}")
        save(folder / "SKILL.md", raw)
        counts = format_audit["counts"]
        format_status = "partial" if any(row["rejected"] for row in counts.values()) else "complete"
        save(folder / "FROZEN.json", {"instance": instance, "revision": REVISION, "protocol": PROTOCOL, "sha256": digest(raw),
                                      "format_status": format_status, "format_counts": counts,
                                      "source": "actual_model_api" if model.actual else "offline_mock",
                                      "input_sha256": evidence, "embedding_model": config["embedding_model"], **profiles})
        return raw.decode()
