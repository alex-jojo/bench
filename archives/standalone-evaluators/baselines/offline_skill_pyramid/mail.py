"""Build or evaluate per-instance SkillPyramids on the current mixed-mail suite."""
import argparse
from contextlib import contextmanager
from dataclasses import asdict
import json
from pathlib import Path
from unittest.mock import patch

from .bridge import NativeModel, build_summary, consolidate_group
from .case_creation import create_case_skill
from .core import prepare, read, require, sha, tree, upstream, verify_prepared, write
from skill_experiments.public_rules import skill_rules
from skill_experiments.adapters import create_adapter
from skill_experiments.case_queries import email_text
from skill_experiments.model import HttpTransport, IncompleteSkill, Settings
from skill_experiments.pipeline import Pipeline


ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "experiments/skill_experiments/configs/mail_mixed.json"
PREPARED = ROOT / "storage/skill_pyramid/mail_core12_english_v1/prepared"
INSTANCES = tuple(f"MX{i:02}" for i in range(1, 13))


def current_adapter(config):
    require(config["environment"] in ("mail", "mail_mixed"), "Select the current mixed-mail suite")
    adapter = create_adapter("mail_mixed", config["data"], config.get("prompt_dir"))
    require(tuple(adapter.instances()) == INSTANCES, "Expected MX01 through MX12")
    for iid in INSTANCES:
        adapter.training(iid)
        questions = adapter.questions(iid)
        require(len(questions) == len({q["id"] for q in questions}) == 12, "Expected twelve distinct core questions in " + iid)
    return adapter


def prepare_seeds(adapter, source, destination):
    """Import first complete Qwen20 finals after matching the original training inputs."""
    source = Path(source).resolve()
    manifest = read(source / "manifest.json")
    require(manifest["environment"] == "mail_mixed", "Expected Qwen20 skills from mixed mail")
    if adapter.bool_protocol:
        require(manifest["prompt_profile"] == adapter.prompt_profile,
                "Frozen seeds use a different Boolean skill trajectory format")
    from .core import load_calls
    calls = load_calls(source)
    specs = []
    for iid in INSTANCES:
        rel = f"instances/{iid}/training20/trajectories.jsonl"
        digest = sha(adapter.data / rel)
        require(sha(source / "provenance/data" / rel) == manifest["data_sha256"][rel] == digest,
                "Frozen Qwen20 training inputs differ for " + iid)
        for row in adapter.training(iid):
            ident = adapter.training_id(row)
            state_path, _ = calls[iid][ident]
            saved = read(state_path.parent / "request.json")
            require(saved["messages"] == adapter.induction_messages(iid, ident),
                    f"Frozen seed {iid}/{ident} uses a different induction prompt.")
        specs.append({"environment": "mail_mixed", "instance": iid, "source_run": str(source),
                      "version": manifest["prompt_profile"], "current_environment_compatible": True,
                      "training_sha256": digest})
    return prepare({"schema": "offline_skill_pyramid_sources_v1", "upstream": str(ROOT / "baselines/upstream/skill_pyramid"),
                    "sources": specs}, destination)


def mail_groups(adapter, prepared):
    receipt = verify_prepared(prepared)
    groups = [g for g in receipt["groups"] if g["environment"] == "mail_mixed"]
    require(sorted(g["instance"] for g in groups) == list(INSTANCES), "Prepare all twelve current mail groups first")
    for group in groups:
        iid = group["instance"]
        require(group["key"] == f"mail_mixed/{iid}" and group["group_path"] == "groups/" + group["key"],
                "Unexpected prepared group path")
        if adapter.bool_protocol:
            require(group["version"] == adapter.prompt_profile, "Prepared seeds use a different trajectory format")
        require(group["status"] == "ready" and group["skill_count"] == 20,
                "Incomplete frozen Qwen20 inputs for " + iid)
        prefix = group["group_path"] + "/collection/"
        group["collection_hashes"] = {p[len(prefix):]: digest for p, digest in receipt["prepared_hashes"].items()
                                      if p.startswith(prefix)}
        require(sha(adapter.root(iid) / "training20/trajectories.jsonl") == group["training_sha256"],
                "Prepared skills do not match current training data for " + iid)
    return groups, receipt["prepared_hashes"]


@contextmanager
def native_optimizer_format_guard():
    """Keep native plain-text parsing when CONTENT embeds an action JSON example.

    Upstream tries arbitrary embedded JSON first, even inside a valid NAME /
    DESCRIPTION / CONTENT block. Reject that JSON candidate so its existing
    plain-text parser can read the unchanged first model output.
    """
    import flow.agents.optimizer as optimizer
    original = optimizer._extract_json_block

    def extract(text):
        lines = optimizer._strip_fences(text).splitlines()
        headers = [optimizer.HEADER_RE.match(line) for line in lines]
        keys = {m.group('key').upper() for m in headers if m}
        if {'NAME', 'CONTENT'} <= keys and not text.lstrip().startswith('{'):
            raise ValueError('Use native plain-text parsing for a labelled skill block')
        return original(text)
    with patch.object(optimizer, '_extract_json_block', side_effect=extract):
        yield


def optimizer_seeds(adapter, iid, out, model, metadata):
    from flow.agents.optimizer import SkillOptimizer
    from flow.agents.skillpyramid import _empty_task_draft
    from flow.protocol import EvalTask
    from skill_pyramid.module.repository import SkillCollectionRepository
    repository = SkillCollectionRepository(out / "collection")
    instruction = ("Learn how to classify a complete business email from its recorded submission. The history is a synthetic "
                   "demonstration. Correctness feedback confirms or excludes the submitted priority.\n"
                   + adapter.text("shared_public_semantics.txt"))
    for row in adapter.training(iid):
        ident = row["id"]
        correct = adapter.success(row)
        task = EvalTask(task_id=ident, instruction=instruction)
        draft = _empty_task_draft(task)
        draft.skill_id = f"mail-{iid.lower()}-{ident.lower()}"
        if adapter.bool_protocol:
            history = [{"role": "user", "content": json.dumps(row, ensure_ascii=False)}]
        else:
            step, = row["steps"]
            history = [{"role": "user", "content": "Initial Observation:\n" + json.dumps(row["initial_observation"], ensure_ascii=False)},
                       {"role": "assistant", "content": json.dumps({"action": step["action"]}, ensure_ascii=False)},
                       {"role": "user", "content": "Observation:\n" + json.dumps(step["observation"], ensure_ascii=False)}]
        write(out / "inputs" / (ident + ".json"), {"instruction": instruction, "history": history, "success": correct})
        bridge = NativeModel(model, {**metadata, "trace": ident}, lambda: None, 200, public_rules=skill_rules(adapter, iid), phase=lambda _: "seed/" + ident)
        with native_optimizer_format_guard():
            skill = SkillOptimizer(model=bridge).optimize(task=task, draft=draft, history=history, success=correct, steps=1)
        if bridge.error:
            raise bridge.error
        require(skill.content.strip() and "optimizer_error" not in skill.metadata
                and skill.metadata["outcome"] == ("success" if correct else "failure"), "Incomplete optimizer seed " + ident)
        repository.save_skill(skill, collection_name="L0", overwrite=False)
    require(len(repository.load_skills()) == 20, "Expected twenty independent optimizer seeds")


def evaluate_group(api, native_root, adapter, prepared, group, out, settings, counter, transport, *, actual=True):
    iid = group["instance"]
    evaluator = Pipeline(adapter, out, settings, counter, transport, instances=[iid],
                         actual=actual, endpoints=transport.endpoints)
    model = evaluator.model
    condition = "skill_pyramid_optimizer" if prepared is None else "skill_pyramid"
    metadata = {"environment": adapter.name, "instance": iid, "condition": condition}

    def check_source():
        require(tree(source) == source_hashes, "Frozen seed collection changed")

    try:
        if prepared is None:
            prepared = out
            group = {**group, "group_path": "seeds"}
            optimizer_seeds(adapter, iid, out / "seeds", model, metadata)
        source = prepared / group["group_path"] / "collection"
        source_hashes = group.get("collection_hashes") or tree(source)
        check_source()
        rules = skill_rules(adapter, iid)
        builder = NativeModel(model, metadata, check_source, 200, public_rules=rules)
        consolidate_group(api, native_root, prepared, group, out / "build", builder, per_question=True)
        pyramid = out / "build/pyramid"
        frozen = read(out / "build/FROZEN.json")["pyramid_hashes"]
        config = api.load_config(out / "build/native_config.yaml")

        def task_skill(question):
            require(tree(pyramid) == frozen, "Frozen pyramid changed")
            case = out / "cases" / question["id"]
            observation = question["initial_observation"]
            if adapter.bool_protocol:
                from skill_experiments.bool_downstream import boolean_creation_inputs
                from skill_experiments.bool_protocol import PRIORITIES
                inputs = boolean_creation_inputs("MX", {**observation, "options": list(PRIORITIES)}, rules)
            else:
                task = "Determine the priority of this email under the organization's policy."
                inputs = {"query": task + "\n\n" + email_text(observation["email"]), "context": rules,
                          "initial_observation": json.dumps({**observation, "task": task}, ensure_ascii=False),
                          "action_space": json.dumps({"name": "submit_priority", "arguments": {
                              "email_id": "current email ID", "priority": "P0|P1|P2|P3", "reason": "brief string"}})}
            write(case / "CREATION_INPUT.json", inputs)
            creator = NativeModel(model, {**metadata, "case": question["id"]}, check_source, 300, public_rules=rules,
                phase=lambda messages: "create/" + json.loads(messages[-1]["content"])["stage"])
            before = len(model.calls)
            with patch.object(api, "_build_prompt_model", return_value=creator):
                result = create_case_skill(api, **inputs, output_root=case / "native_creation", pyramid_root=pyramid,
                    retrieval_backend="bm25", config=config, top_k=5, save=True, overwrite=False)
            if creator.error:
                raise creator.error
            require(len(model.calls) == before + 2, "Unexpected task creation call count")
            if not result.skill.content.strip():
                raise IncompleteSkill("Empty task skill")
            require(tree(pyramid) == frozen, "Task creation modified frozen skills")
            write(case / "CREATION_RESULT.json", result.to_dict())
            return result.skill.content

        metrics = evaluator.evaluate(iid, condition, out, "skill", "", question_context=task_skill)
        check_source()
        require(tree(pyramid) == frozen, "Task creation modified frozen skills")
        metrics["pyramid_build"] = build_summary(read(out / "build/BUILD_RECEIPT.json"))
        write(out / "METRICS.json", metrics)
        return metrics
    finally:
        write(out / "CALL_LEDGER.json", model.calls)


def main(argv=None, *, default_seeds='qwen20'):
    from skill_experiments.__main__ import load_config, token_counter
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare-seeds", "check", "run"))
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--prepared", type=Path, default=PREPARED)
    parser.add_argument("--seeds", choices=("qwen20", "optimizer"), default=default_seeds)
    parser.add_argument("--source-run", type=Path, help="Completed mixed-mail qwen_twenty run for prepare-seeds")
    parser.add_argument("--out", type=Path, help="Fresh evaluation directory for run")
    args = parser.parse_args(argv)
    config = load_config(args.config)
    adapter = current_adapter(config)
    prepared = args.prepared.resolve()
    if args.mode == "prepare-seeds":
        if args.source_run is None or args.seeds != "qwen20":
            parser.error("prepare-seeds requires --source-run")
        prepare_seeds(adapter, args.source_run, prepared)
    if args.seeds == "optimizer":
        groups = [{"instance": iid} for iid in INSTANCES]
        prepared = None
    else:
        groups, _ = mail_groups(adapter, prepared)
    dataset_hashes = {iid: {rel: sha(adapter.root(iid) / rel) for rel in (
        "training20/trajectories.jsonl", "test12/public/questions.jsonl", "test12/author/answer_key.json")}
        for iid in INSTANCES}
    plan = {"data": str(adapter.data), "seeds": args.seeds, "prepared": str(prepared) if prepared else None,
            "instances": {g["instance"]: len(adapter.questions(g["instance"])) for g in groups}}
    if args.mode != "run":
        print(json.dumps({**plan, "planned": sum(plan["instances"].values()), "model_calls": 0}))
        return
    if args.out is None or args.out.exists():
        parser.error("run requires a fresh --out directory")
    native_root = ROOT / "baselines/upstream/skill_pyramid"
    api = upstream(native_root)
    budget = "test_tokens" if args.seeds == "optimizer" else "individual_tokens"
    settings = Settings(**{**config["settings"], "extraction_tokens": config["settings"][budget]})
    counter = token_counter(config["tokenizer"])
    transport = HttpTransport(config["endpoints"], settings)
    health = transport.check(["test", "extraction"], {"test": settings.test_tokens, "extraction": settings.extraction_tokens})
    args.out = args.out.resolve()
    args.out.mkdir(parents=True, exist_ok=False)
    write(args.out / "MANIFEST.json", {**plan, "data_sha256": dataset_hashes, "settings": asdict(settings), "health": health})
    results = {}
    for group in groups:
        iid = group["instance"]
        require(all(sha(adapter.root(iid) / rel) == digest for rel, digest in dataset_hashes[iid].items()),
                "Mail evaluation inputs changed: " + iid)
        results[iid] = evaluate_group(api, native_root, adapter, prepared, group, args.out / iid,
                                      settings, counter, transport)
        write(args.out / "RESULTS.json", results)


if __name__ == "__main__":
    main()
