"""Run native build_pyramid with recorded calls and named-skill MERGE handling."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict
import json
from pathlib import Path
import re
from unittest.mock import patch

from skill_experiments.public_rules import with_public_rules
from .core import read, require, sha, tree, upstream, verify_prepared, write
from . import UPSTREAM_COMMIT
from .scoped_merge import merge_skills


MERGE_FIX_COMMIT = "0f234fcf8c93f78a3478decb581d11f02deecc3e"
ENTRYPOINT = "skill_pyramid.api.build_pyramid"
DEFAULT_ROUNDS = 3
BUILD_PROTOCOL = {"entrypoint": ENTRYPOINT, "upstream_commit": UPSTREAM_COMMIT,
                  "merge_backport_commit": MERGE_FIX_COMMIT, "similarity_backend": "bm25"}


def build_summary(receipt):
    return {key: receipt[key] for key in (*BUILD_PROTOCOL, "max_rounds", "node_count", "layer_count", "layer_counts")}


def make_config(api, native_root, source, output, max_rounds, model_name):
    import yaml
    payload = yaml.safe_load((Path(native_root) / "config.example.yaml").read_text(encoding="utf-8"))
    payload["model"] = {"vendor": "recorded-local", "name": model_name, "base_url": "", "api_key": ""}
    payload["embedding"] = {"name": "", "base_url": "", "api_key": ""}
    payload["paths"]["skill_collection_root"] = str(source)
    payload["paths"]["generated_collection_root"] = str(output / "pyramid")
    payload["consolidation"].update(similarity_backend="bm25", parallel_workers=1, pair_parallel_workers=1,
                                    max_rounds=max_rounds, embedding_cache_enabled=False,
                                    embedding_cache_path=str(output / "cache/embedding.db"))
    payload["pyramid"]["cluster_backend"] = "bm25"
    path = output / "native_config.yaml"
    write(path, yaml.safe_dump(payload, allow_unicode=True, sort_keys=False))
    return api.load_config(path)


class NativeModel:
    """No SDK retries; every dispatch goes through the existing RecordedModel."""
    def __init__(self, recorded, metadata, check_inputs, max_calls, *, public_rules, phase=None):
        self.recorded, self.metadata, self.check_inputs = recorded, metadata, check_inputs
        self.public_rules = public_rules
        self.max_calls, self.error, self.phase = max_calls, None, phase
        self.model_name, self.last_error = recorded.settings.model, None

    def generate(self, prompt, system_prompt=None):
        messages = ([{"role": "system", "content": system_prompt}] if system_prompt else [])
        return self.generate_messages(messages + [{"role": "user", "content": prompt}])

    def generate_messages(self, messages):
        if self.error is not None:
            raise RuntimeError("A previous dispatch failed; further dispatch is disabled") from self.error
        try:
            self.check_inputs()
            require(len(self.recorded.calls) < self.max_calls, "Consolidation call limit reached")
            label = "relation_analyzer" if messages and "RELATION ANALYZER SYSTEM PROMPT" in messages[0]["content"] else "relation_builder_or_repair"
            phase = self.phase(messages) if self.phase else "offline_consolidation/" + label
            result = self.recorded.generate(with_public_rules(messages, self.public_rules), self.recorded.settings.extraction_tokens,
                {"endpoint": "extraction", **self.metadata, "phase": phase})
            final = result.skill()
            write(self.recorded.root / "CALL_LEDGER.json", self.recorded.calls)
            return final
        except Exception as error:
            self.error, self.last_error = error, str(error)
            write(self.recorded.root / "CALL_LEDGER.json", self.recorded.calls)
            raise


def export_context(pyramid, out, *, per_question=False):
    paths = sorted(Path(pyramid).glob("L*/**/SKILL.md"))
    require(bool(paths), "Native pyramid contains no materialized skills")
    context = "\n\n".join("# Skill file: " + p.relative_to(pyramid).as_posix() + "\n" +
                           p.read_bytes().decode("utf-8") for p in paths)
    write(out / "CONTEXT.txt", context)
    write(out / "FROZEN.json", {"pyramid_hashes": tree(pyramid), "context_sha256": sha(out / "CONTEXT.txt"),
        "files": [p.relative_to(pyramid).as_posix() for p in paths],
        "test_usage": "Frozen source for native per-question skill_create" if per_question else "Pass this complete context to the existing environment session's skill input; no retrieval, skill_create or self_evolution at test time",
        "context_truncation": False})
    return context


class BuildModel:
    """Remember dispatch failures even when the upstream relation loop catches them."""
    def __init__(self, model):
        self.model = model
        self.error = None

    def generate(self, prompt, system_prompt=None):
        return self._call(self.model.generate, prompt, system_prompt=system_prompt)

    def generate_messages(self, messages):
        return self._call(self.model.generate_messages, messages)

    def _call(self, dispatch, *args, **kwargs):
        if self.error is not None:
            raise self.error
        try:
            return dispatch(*args, **kwargs)
        except Exception as exc:
            self.error = exc
            raise


def build_collection(api, native_root, instance, source, output, model, max_rounds, *, per_question):
    from skill_pyramid.module.repository import SkillCollectionRepository
    source, output = Path(source).resolve(strict=True), Path(output).resolve()
    seeds = SkillCollectionRepository(source).load_skills()
    seed_ids = {skill.identifier() for skill in seeds}
    require(len(seed_ids) == len(seeds) == 20 and all(skill.content.strip() for skill in seeds),
            f"{instance}: expected twenty distinct, nonempty training skills")
    seed_files = tree(source)
    output.mkdir(parents=True, exist_ok=False)
    pyramid = output / "pyramid"
    config = make_config(api, native_root, source, output, max_rounds, model.model_name)
    guarded = BuildModel(model)
    native_relation = api._apply_group_relation

    def apply_relation(*, atomic_enabled, abstract_enabled, **args):
        decision = args["decision"]
        if (atomic_enabled and decision.get("assignment") == "DOWNWARD_ATOMIC_EXTRACTION"
                and decision.get("relation_type") == "MERGE"):
            return merge_skills(**args)
        return native_relation(atomic_enabled=atomic_enabled, abstract_enabled=abstract_enabled, **args)

    with (patch.object(api, "_build_prompt_model", return_value=guarded),
          patch.object(api, "_apply_group_relation", new=apply_relation)):
        result = api.build_pyramid(source, pyramid, config=config, overwrite=False,
                                   similarity_backend="bm25", max_rounds=max_rounds)
    result["implementation"] = {**BUILD_PROTOCOL, "max_rounds": max_rounds}
    write(output / "NATIVE_RESULT.json", result)
    if guarded.error is not None:
        raise guarded.error
    require(result["group_relation"]["source_skill_count"] == len(seed_ids) and tree(source) == seed_files,
            f"{instance}: training collection changed during construction")
    active = SkillCollectionRepository(pyramid).load_skills()
    active_ids = {skill.identifier() for skill in active}
    require(active and len(active_ids) == len(active), f"{instance}: empty or duplicate final skills")
    levels = Counter()
    for skill in active:
        directory = Path(skill.metadata["source_skill_dir"]).resolve().relative_to(pyramid)
        require(len(directory.parts) == 2 and re.fullmatch(r"L\d+", directory.parts[0])
                and directory.name == skill.identifier() and skill.content.strip()
                and (pyramid / directory / "SKILL.md").is_file(), f"Invalid final skill at {directory}")
        levels[directory.parts[0]] += 1
    export_context(pyramid, output, per_question=per_question)
    config_path = output / "native_config.yaml"
    receipt_path = output / "BUILD_RECEIPT.json"
    receipt = {**result["implementation"], "instance": instance, "upstream": str(Path(native_root).resolve()),
               "model": model.model_name, "seed_collection": str(source), "seed_count": len(seeds),
               "seed_ids": sorted(seed_ids), "seed_files": seed_files, "pyramid_dir": str(pyramid),
               "pyramid_files": tree(pyramid), "receipt_path": str(receipt_path),
               "report_path": str(pyramid / "pyramid_report.json"), "config_path": str(config_path),
               "config_sha256": sha(config_path), "node_count": len(active), "layer_count": len(levels),
               "layer_counts": dict(sorted(levels.items())), "retained_seed_ids": sorted(seed_ids & active_ids),
               "new_active_ids": sorted(active_ids - seed_ids), "absent_seed_ids": sorted(seed_ids - active_ids)}
    temporary = receipt_path.with_suffix(".json.tmp")
    write(temporary, receipt)
    temporary.replace(receipt_path)
    return result, receipt


def build(instance, seed_collection, group_dir, model, native_root):
    api = upstream(native_root)
    _, receipt = build_collection(api, native_root, instance, seed_collection, Path(group_dir) / "build",
                                  model, DEFAULT_ROUNDS, per_question=True)
    return receipt


def consolidate_group(api, native_root, prepared, group, output, model, max_rounds=DEFAULT_ROUNDS, *, per_question=False):
    source = Path(prepared) / group["group_path"] / "collection"
    result, _ = build_collection(api, native_root, group["instance"], source, output, model, max_rounds,
                                 per_question=per_question)
    return result


def verify_build(receipt, instance, seed_collection, build_dir):
    """Check the completed API build before accepting cached skills or scores."""
    build_dir = Path(build_dir).resolve()
    path = build_dir / "BUILD_RECEIPT.json"
    require(all(receipt.get(k) == v for k, v in BUILD_PROTOCOL.items())
            and receipt.get("max_rounds") == DEFAULT_ROUNDS and receipt.get("instance") == instance,
            f"{instance}: incompatible SkillPyramid build protocol. Use a fresh run directory.")
    require(path.is_file() and read(path) == receipt and Path(receipt["receipt_path"]) == path,
            f"{instance}: cached receipt differs from the completed build")
    pyramid, config = build_dir / "pyramid", build_dir / "native_config.yaml"
    require(Path(receipt["pyramid_dir"]) == pyramid and Path(receipt["config_path"]) == config
            and config.is_file() and sha(config) == receipt["config_sha256"]
            and tree(seed_collection) == receipt["seed_files"] and tree(pyramid) == receipt["pyramid_files"],
            f"{instance}: frozen build inputs, configuration or tree changed")
    return receipt


def select_groups(receipt, keys=None, include_legacy=False):
    known = {g["key"]: g for g in receipt["groups"]}
    if keys:
        require(len(keys) == len(set(keys)) and set(keys) <= known.keys(), "Unknown or repeated group key")
        selected = [known[k] for k in keys]
        require(all(g["status"] == "ready" or include_legacy and g["status"] == "ready_legacy" for g in selected),
                "Selected group is unavailable or uses a legacy mechanism")
        return selected
    return [g for g in known.values() if g["status"] == "ready" or include_legacy and g["status"] == "ready_legacy"]


def group_rules(prepared, group):
    # Archived mail runs can use the earlier submit_priority protocol.
    from skill_experiments.bool_skills import MAIL_PROFILE
    from skill_experiments import bool_protocol
    from skill_experiments.family_inputs import FamilyInputs
    environment, instance = group["environment"], group["instance"]
    if environment == "mail_mixed":
        audit = read(Path(prepared) / group["group_path"] / "SOURCE_AUDIT.json")
        profile = audit["source_metadata"]["prompt_profile"]
        if bool_protocol.PROTOCOL in profile:
            return bool_protocol.learning_context("MX", options=bool_protocol.PRIORITIES)
        return (MAIL_PROFILE / "shared_public_semantics.txt").read_text(encoding="utf-8").strip()
    if environment == "pr01_suite":
        return FamilyInputs("multi_select", instance).merge_context()
    family = {"workflow_dependency": "dependency", "puzzle": "state_prediction"}[environment]
    return FamilyInputs(family, instance).merge_context()


def preflight(prepared, tokenizer_path, receipt_path):
    """Count exact initial Analyzer inputs; later generated inputs are dynamic."""
    prepared = Path(prepared).resolve()
    receipt = verify_prepared(prepared)
    api = upstream(receipt["upstream"])
    from transformers import AutoTokenizer
    from skill_experiments.tokenization import input_tokens
    from skill_pyramid.module.repository import SkillCollectionRepository
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_path, local_files_only=True, trust_remote_code=False)
    rows = []
    for group in receipt["groups"]:
        if group["status"] not in ("ready", "ready_legacy"):
            continue
        skills = SkillCollectionRepository(prepared / group["group_path"] / "collection").load_skills()
        rules = group_rules(prepared, group)
        class Capture:
            def generate(self, prompt, system_prompt=None):
                messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]
                tokens = input_tokens(tokenizer, with_public_rules(messages, rules))
                rows.append({"key": group["key"], "status": group["status"], "input_tokens": tokens,
                             "output_budget": 16384, "context_window": 32768, "fits": tokens + 16384 <= 32768,
                             "skill_count": len(json.loads(prompt)["candidate"]["skills"])})
                return ""
        groups = api._build_relation_groups(skills=skills, model=Capture(), embedding_client=None,
                                          backend="bm25", max_neighbors=5, similarity_threshold=.82)
        for candidates in groups:
            api._analyze_group_decision(model=Capture(), group=candidates)
    result = {"schema": "offline_skill_pyramid_initial_preflight_v1", "rows": rows, "new_model_calls": 0,
              "passed": all(r["fits"] for r in rows),
              "scope": "Exact initial native BM25 groups and Analyzer prompts only; Builder/repair and later-round requests checked dynamically. Native content limits are unchanged."}
    require(not Path(receipt_path).exists(), "Do not overwrite a preflight receipt")
    write(receipt_path, result)
    return result


def run(prepared, out, runtime, keys=None, include_legacy=False):
    prepared, out = Path(prepared).resolve(), Path(out).resolve()
    runtime_path = Path(runtime).resolve()
    receipt, runtime = verify_prepared(prepared), read(runtime_path)
    selected = select_groups(receipt, keys, include_legacy)
    require(bool(selected), "No complete, compatible twenty-skill sets selected")
    require(not out.exists(), "Actual consolidation requires a fresh output directory")
    from urllib.parse import urlsplit
    from skill_experiments.model import HttpTransport, RecordedModel, Settings
    from skill_experiments.tokenization import input_tokens
    from transformers import AutoTokenizer
    settings = Settings(**runtime.get("settings", {}))
    endpoints = runtime.get("endpoints", {})
    endpoint = endpoints.get("extraction", {})
    require(urlsplit(endpoint.get("base_url", "")).hostname in ("127.0.0.1", "localhost"),
            "Explicitly configure the existing local extraction endpoint; no remote fallback")
    transport = HttpTransport(endpoints, settings)
    health = transport.check(["extraction"], {"extraction": settings.extraction_tokens})
    api = upstream(receipt["upstream"])
    frozen_upstream = tree(Path(receipt["upstream"]) / "skill_pyramid")
    tokenizer = AutoTokenizer.from_pretrained((runtime_path.parent / runtime["tokenizer"]).resolve(), local_files_only=True, trust_remote_code=False)
    def check_inputs():
        verify_prepared(prepared)
        require(tree(Path(receipt["upstream"]) / "skill_pyramid") == frozen_upstream, "Upstream source changed")
    out.mkdir(parents=True, exist_ok=False)
    write(out / "RUN_MANIFEST.json", {"method": "offline_existing_qwen20_native_build_pyramid_v1",
        "prepared": str(prepared), "prepared_receipt_sha256": sha(prepared / "PREPARED.json"),
        "upstream_commit": receipt["upstream_commit"], "selected": selected, "generation": asdict(settings),
        "health": health, "runtime_config": str(runtime_path), "runtime_sha256": sha(runtime_path),
        "new_trajectory_extraction": False, "environment_interactions": 0,
        "test_time_skill_create": False, "cross_instance_integration": False})
    states = []
    try:
        for group in selected:
            destination = out / "groups" / group["key"]
            recorded = RecordedModel(destination, settings, lambda messages: input_tokens(tokenizer, messages),
                                     transport, actual=True, endpoints=endpoints)
            bridge = NativeModel(recorded, {"environment": group["environment"], "instance": group["instance"],
                                           "condition": "skill_pyramid_offline"}, check_inputs,
                                 runtime.get("max_calls_per_instance", 200), public_rules=group_rules(prepared, group))
            consolidate_group(api, receipt["upstream"], prepared, group, destination, bridge,
                              runtime.get("max_rounds", 3))
            states.append({"key": group["key"], "status": "complete", "model_calls": len(recorded.calls),
                           "pyramid_build": build_summary(read(destination / "BUILD_RECEIPT.json"))})
            write(out / "PROGRESS.json", states)
        check_inputs()
        write(out / "COMPLETE.json", {"status": "complete", "groups": states, "environment_interactions": 0,
                                      "new_model_calls": sum(s["model_calls"] for s in states)})
    except BaseException as error:
        write(out / "FATAL.json", {"error": type(error).__name__ + ": " + str(error),
                                   "completed_groups": states, "no_automatic_retry": True})
        raise
    return states
