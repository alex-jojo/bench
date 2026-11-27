"""Apply the Boolean suite's seed-based methods to the same twenty Qwen finals."""
import json
from pathlib import Path
from unittest.mock import patch

from offline_skill_pyramid.core import inspect_finals, load_calls, read, require, tree, upstream, wrap
from offline_skill_pyramid.bridge import build_summary
from offline_skill_pyramid.case_creation import create_case_skill
from . import bool_protocol
from .adapters import jsonl
from .case_queries import email_text
from .bool_skills import DOWNSTREAM_METHODS, extraction_runtime
from .model import ContextLimit, IncompleteSkill, RecordedModel, save
from .public_rules import skill_rules


def read_seeds(run, instance, adapter):
    run = Path(run).resolve()
    manifest = read(run / "manifest.json")
    require(manifest.get("instance") == instance and manifest.get("method") == "qwen_twenty"
            and manifest.get("source") == "actual_model_api"
            and manifest.get("skill_schema") == getattr(adapter, "skill_schema", bool_protocol.SKILL_SCHEMA),
            f"Expected a matching qwen_twenty extraction for {instance}")
    rows = adapter.training(instance)
    require(jsonl(run / "training.jsonl") == rows, "Source training trajectories differ from the current instance")
    ids = [row["id"] for row in rows]
    calls = load_calls(run).get(instance, {})
    require(len(set(ids)) == 20 and set(calls) == set(ids), "Expected one Qwen induction call per training trajectory")
    for ident in ids:
        state_path, _ = calls[ident]
        request = read(state_path.parent / "request.json")
        require(request["messages"] == adapter.induction_messages(instance, ident),
                f"Source induction prompt differs from the current prompt for {instance}/{ident}")
    return inspect_finals(run, run / "individual_skills", ids, calls,
                          enable_thinking=manifest["settings"]["enable_thinking"])


def public_cases(instance, adapter):
    """Load only the native public observations used by the twelve held-out cases."""
    if hasattr(adapter, "public_cases"):
        return adapter.public_cases()
    family = instance[:2]
    if family == "MX":
        return {q["id"]: dict(q["initial_observation"], options=list(bool_protocol.PRIORITIES))
                for q in adapter.questions(instance)}
    if family == "OD":
        rows = jsonl(adapter.evidence_root / instance / "public/test12.jsonl")
    elif family == "CO":
        from code_review_routing_pilot.episode import DATA
        rows = jsonl(DATA.with_name("data12_balanced") / instance / "public/test12.jsonl")
    else:
        from hotel_booking_env import questions
        rows = questions(instance)
    field = bool_protocol.INPUT_FIELDS[family]
    return {q["id"]: {key: q[key] for key in ("task", field, "options")} for q in rows}


def retrieval_text(family, observation):
    if family == "MX":
        return email_text(observation["email"])
    value = observation[bool_protocol.INPUT_FIELDS[family]]
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, sort_keys=True)


def boolean_creation_inputs(family, observation, rules):
    # The mail task banner includes an instruction to submit immediately.
    task = bool_protocol.TASKS["MX"][0] if family == "MX" else observation["task"]
    return {"query": task + "\n\n" + retrieval_text(family, observation),
            "context": rules, "initial_observation": json.dumps({**observation, "task": task}, ensure_ascii=False),
            "action_space": json.dumps({"allowed_values_for_label": observation["options"]})}


def top_five(instance, adapter, cases, seeds, encoder, match, out):
    from .bge_top5 import context, rank_top5
    family = instance[:2]
    queries = ([adapter.retrieval_query(obs) for obs in cases.values()] if hasattr(adapter, "retrieval_query")
               else [retrieval_text(family, obs) for obs in cases.values()])
    if match == "situation":
        keys = {r["id"]: [retrieval_text(family, r["initial_observation"])] for r in adapter.training(instance)}
    else:
        keys = {ident: [text] for ident, text in seeds["parts"]}
    sources = {r["id"]: {"path": r["source_path"], "sha256": r["sha256"]} for r in seeds["records"]}
    rankings = dict(zip(cases, rank_top5(queries, keys, encoder), strict=True))
    save(out / "RANKINGS.json", rankings)
    return {qid: context(family, [r["id"] for r in ranks], sources) for qid, ranks in rankings.items()}


def pyramid_skills(instance, cases, seeds, native_root, out, model, adapter=None, *, on_ready=None):
    from offline_skill_pyramid.bridge import NativeModel, consolidate_group
    api = upstream(native_root)
    spec = {"environment": getattr(adapter, "family", instance[:2]), "instance": instance}
    collection = out / "collection"
    for ident, text in seeds["parts"]:
        save(collection / "L0" / ident / "SKILL.md", wrap(spec, ident, text.encode()))
    frozen_seeds = tree(collection)

    def check_seeds():
        require(tree(collection) == frozen_seeds, "Frozen Qwen seed collection changed")

    meta = {"condition": "skillpyramid", "instance": instance}
    if adapter is None:
        from .bool_skills import evidence
        adapter = evidence(instance)
    rules = adapter.pyramid_context if hasattr(adapter, "pyramid_context") else skill_rules(adapter, instance)
    builder = NativeModel(model, meta, check_seeds, 200, public_rules=rules)
    build = out / "build"
    consolidate_group(api, native_root, out, {"group_path": ".", "instance": instance}, build, builder, per_question=True)
    check_seeds()
    pyramid = build / "pyramid"
    frozen = read(build / "FROZEN.json")["pyramid_hashes"]
    config = api.load_config(build / "native_config.yaml")
    skills = {}
    for qid, obs in cases.items():
        if hasattr(adapter, "creation_inputs"):
            inputs = adapter.creation_inputs(obs)
        else:
            inputs = boolean_creation_inputs(instance[:2], obs, rules)
        case = out / "cases" / qid
        save(case / "CREATION_INPUT.json", inputs)
        creator = NativeModel(model, {**meta, "case": qid}, check_seeds, 300, public_rules=rules,
                              phase=lambda msgs: "create/" + json.loads(msgs[-1]["content"])["stage"])
        before = len(model.calls)
        try:
            with patch.object(api, "_build_prompt_model", return_value=creator):
                result = create_case_skill(api, **inputs, output_root=case / "native_creation", pyramid_root=pyramid,
                                           retrieval_backend="bm25", config=config, top_k=5, save=True, overwrite=False)
            if creator.error:
                raise creator.error
            require(len(model.calls) == before + 2, "Unexpected task creation call count")
            if not result.skill.content.strip():
                raise IncompleteSkill("Empty task skill")
        except (ContextLimit, IncompleteSkill) as exc:
            check_seeds()
            require(tree(pyramid) == frozen, "Task creation changed the frozen pyramid")
            save(case / "CREATION_ERROR.json", {"case": qid, "tested": False, "reason": str(exc)})
            continue
        require(tree(pyramid) == frozen, "Task creation changed the frozen pyramid")
        skills[qid] = result.skill.content
        save(case / "TASK_SKILL.md", result.skill.content)
        if on_ready is not None:
            on_ready(qid, result.skill.content)
    return skills


def run_downstream(args, adapter, *, on_prompt=None):
    iid, out = args.instance, args.out.resolve()
    seeds = read_seeds(args.seeds, iid, adapter)
    cases = public_cases(iid, adapter)
    require(len(cases) == 12, f"Expected twelve distinct public questions for {iid}")
    if args.method == "all":
        out.mkdir(parents=True, exist_ok=False)
        for method in DOWNSTREAM_METHODS:
            prepare_method(args, adapter, seeds, cases, method, out / method,
                           on_prompt=on_prompt if method == "skillpyramid" else None)
        partial = [m for m in DOWNSTREAM_METHODS if (out / m / "PARTIAL.json").exists()]
        save(out / ("PARTIAL.json" if partial else "COMPLETE.json"), {"instance": iid, "methods": list(DOWNSTREAM_METHODS),
                                     "partial_methods": partial,
                                     "source_combined_sha256": seeds["source_combined_sha256"]})
    else:
        prepare_method(args, adapter, seeds, cases, args.method, out, on_prompt=on_prompt)


def prepare_method(args, adapter, seeds, cases, method, out, *, on_prompt=None):
    from . import bge_top5, qwen_merge20
    iid = args.instance
    out.mkdir(parents=True, exist_ok=False)
    source = {"instance": iid, "method": method, "qwen_twenty": str(args.seeds.resolve()),
              "source_combined_sha256": seeds["source_combined_sha256"],
              "skills": {r["id"]: r["sha256"] for r in seeds["records"]}}
    if hasattr(adapter, "family"):
        source["family"] = adapter.family
    save(out / "SOURCE.json", source)

    def write_prompt(qid, skill):
        case = out / "cases" / qid
        if method == "bge_top5":
            save(case / "TASK_SKILL.md", skill)
        obs = cases[qid]
        messages = (adapter.skill_messages(qid, obs, skill) if hasattr(adapter, "skill_messages")
                    else bool_protocol.messages(iid[:2], obs, "skill", skill))
        save(case / "messages.json", messages)
        if on_prompt is not None:
            on_prompt(qid, messages)

    if method == "bge_top5":
        if args.encoder == "bge":
            weights, encoder_type = args.weights or bge_top5.BGE, bge_top5.DenseEncoder
        else:
            weights, encoder_type = args.weights or bge_top5.WEIGHTS, bge_top5.QwenEncoder
        save(out / "RETRIEVAL.json", {"encoder": args.encoder, "weights": str(weights.resolve()), "match": args.match})
        skills = top_five(iid, adapter, cases, seeds, encoder_type(weights, 2), args.match, out)
    else:
        config, settings, counter, transport = extraction_runtime(args.config, method)
        model = RecordedModel(out, settings, counter, transport, actual=True, endpoints=config["endpoints"])
        if method == "qwen_merge20":
            if hasattr(adapter, "merge_context"):
                prompt = qwen_merge20.merge_messages(iid, seeds["parts"], qwen_merge20.PROMPT.read_text(encoding="utf-8"),
                                                     public_context=adapter.merge_context(),
                                                     public_first=getattr(adapter, "family", None) == "state_prediction")
            else:
                prompt = bool_protocol.merge_messages(skill_rules(adapter, iid), seeds["parts"])
            merged = model.generate(prompt, settings.extraction_tokens,
                                    {"condition": method, "phase": "merge", "instance": iid, "endpoint": "extraction"}).skill()
            save(out / "SKILL.md", merged)
            skills = dict.fromkeys(cases, merged)
        else:
            skills = pyramid_skills(iid, cases, seeds, args.pyramid_root, out, model, adapter, on_ready=write_prompt)
    if method != "skillpyramid":
        for qid, skill in skills.items():
            write_prompt(qid, skill)
    missing = [qid for qid in cases if qid not in skills]
    build_fields = {}
    if method == "skillpyramid":
        build_fields["pyramid_build"] = build_summary(read(out / "build/BUILD_RECEIPT.json"))
    save(out / ("PARTIAL.json" if missing else "COMPLETE.json"), {"instance": iid, "method": method, "cases": list(skills),
                                 "planned": len(cases), "failed_cases": missing, **build_fields,
                                 "source_combined_sha256": seeds["source_combined_sha256"]})
