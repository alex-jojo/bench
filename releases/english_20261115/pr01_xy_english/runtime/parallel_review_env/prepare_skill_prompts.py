"""Export PR01 static prompts and exact public request bodies, without inference."""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
from pathlib import Path

from . import review_prompts as p


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    path.write_bytes(value.encode("utf-8"))


def source_section(reference, heading):
    text = Path(reference).read_text(encoding="utf-8")
    start = text.index("## " + heading + "\n")
    start = text.index("````text\n", start) + len("````text\n")
    return text[start:text.index("\n````", start)]


def input_tokens(tokenizer, messages):
    # Transformers versions may return either IDs or a BatchEncoding mapping.
    encoded = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                            enable_thinking=True, return_dict=False)
    if hasattr(encoded, "keys"):
        encoded = encoded["input_ids"]
    if encoded and isinstance(encoded[0], list):
        raise ValueError("expected one unbatched request")
    return len(encoded)


def export(data, out, reference, tokenizer=None):
    data, out, reference = Path(data).resolve(), Path(out).resolve(), Path(reference).resolve()
    if out.exists():
        raise FileExistsError("fresh prompt-output directory required")
    out.mkdir(parents=True)
    episodes = p.public_episodes(data)
    systems = {"shared_objective": p.RULE_OBJECTIVE, "public_task_interface": p.PUBLIC_INTERFACE,
               "qwen_induction_system": p.INDUCTION_SYSTEM, "qwen_induction_user_template": p.INDUCTION_USER_TEMPLATE,
               "success_analysis_system": p.analysis_system(True), "error_analysis_system": p.analysis_system(False),
               "success_analysis_user_template": p.ANALYSIS_SUCCESS_USER,
               "error_analysis_user_template": p.ANALYSIS_ERROR_USER, "test_system": p.TEST_SYSTEM}
    for stage in ("map", "merge", "translation", "verification"):
        original = source_section(reference, "Trace2Skill " + stage.upper() + " system prompt")
        effective = p.evolution_system(stage)
        assert effective == p.adapt_reference_evolution(original)
        systems[stage + "_system"] = effective
        write(out / "reference" / (stage + "_p01.txt"), original + "\n")
        write(out / "diffs" / (stage + ".diff"), "".join(difflib.unified_diff(
            original.splitlines(True), effective.splitlines(True), fromfile="supplied_P01", tofile="PR01")))
    for name, text in systems.items():
        write(out / "templates" / (name + ".txt"), text)
    write(out / "INITIAL_SKILL.md", p.SEED)
    requests = {}
    requests["qwen_all20"] = p.induction_messages(data)
    write(out / "requests/qwen_all20.json", requests["qwen_all20"])
    for episode in episodes:
        ident = episode["id"]
        requests["qwen_each/" + ident] = p.induction_messages(data, ident)
        requests["trace_analysis/" + ident] = p.analysis_messages(episode)
        write(out / "requests/qwen_each" / (ident + ".json"), requests["qwen_each/" + ident])
        write(out / "requests/trace_analysis" / (ident + ".json"), requests["trace_analysis/" + ident])
    # Test requests are a separate review artifact, never part of an induction input.
    questions = [json.loads(line) for line in (data / "public/test/questions.jsonl").read_bytes().splitlines()]
    for q in questions:
        key = "test_direct/" + q["id"]
        requests[key] = p.execution_messages(data, q["id"])
        write(out / "requests/test_direct" / (q["id"] + ".json"), requests[key])
    request_audit = {
        "profile": p.PROFILE, "source": "static_prompt_preparation_no_generation", "actual_model_calls": 0,
        "qwen_one_requests": 1, "qwen_independent_requests": 20, "trace_analysis_requests": 20,
        "trace_success_analysis": sum(e["outcome"]["task_success"] for e in episodes),
        "trace_error_analysis": sum(not e["outcome"]["task_success"] for e in episodes),
        "recorded_tool_steps_preserved": sum(len(e["steps"]) for e in episodes),
        "upstream_revision_reference": "3d0b52a140f002a512930252b613c49048f7d5ac",
        "evolution_user_builders": "Use inherited CombinedParallelSkillEvolver JSON-patch user builders unchanged; not reimplemented or executed by this prompt exporter.",
        "evolution_schedule_for_future_runner": "20 per-trajectory MAP records -> groups of 5 (4 merged patches) -> 1 merged patch; retain inherited translation/verification and supported create/reference edits.",
        "runtime_status": "Prompt definitions and request construction only. No extraction/test driver, model call, GPU service change or deployment performed.",
        "shared_objective_sha256": hashlib.sha256(p.RULE_OBJECTIVE.encode()).hexdigest(),
        "reference_attachment_sha256": hashlib.sha256(reference.read_bytes()).hexdigest(),
        "public_training_sha256": hashlib.sha256((data / "public/training/trajectories.jsonl").read_bytes()).hexdigest(),
        "original_record_values": "Preserved with reversible shared-record factoring; no translation, summarization, pruning or correction of public JSON values. Static instructions are English.",
        "record_encoding": "pr01_lossless_shared_records_v1; every request round-trips to its exact original public trajectory records",
    }
    if tokenizer is not None:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(tokenizer, local_files_only=True, trust_remote_code=False)
        limits = {"context": 32768, "qwen_one_output": 8192, "qwen_each_output": 16384,
                  "trace_analysis_output": 8192, "test_output": 4096}
        token_checks = {}
        for name, messages in requests.items():
            tokens = input_tokens(tok, messages)
            budget = (8192 if name == "qwen_all20" or name.startswith("trace_analysis/") else
                      16384 if name.startswith("qwen_each/") else 4096)
            token_checks[name] = {"input_tokens": tokens, "output_budget": budget,
                                  "fits_32768": tokens + budget <= 32768}
        request_audit["tokenizer"] = {"local_path": str(tokenizer), "files_sha256": {
            f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in Path(tokenizer).iterdir() if f.is_file()}}
        request_audit["token_budgets"] = limits
        request_audit["token_preflight"] = token_checks
        request_audit["all_fixed_requests_fit"] = all(row["fits_32768"] for row in token_checks.values())
    write(out / "PREPARATION_AUDIT.json", request_audit)
    lines = ["# PR01 English applicability-learning prompts v1", "",
             "These are static prompts and public-data request bodies for the PR01 supplier-review environment, adapted from the P01 reference supplied by the user.",
             "They are not model-generated skills or experimental results. No model has been called.", "",
             "All three skill conditions share the same objective, public training evidence and reversible shared-record format. Static instructions are English; all original observed JSON values are preserved.",
             "No private author policy, test answers, identifiability certificate, or unrelated real-model rollouts are included in induction.", "",
             "## Input routing", "",
             "| Condition or stage | Input | Output |", "|---|---|---|",
             "| Qwen one combined skill | All 20 complete training records | One Markdown skill |",
             "| Qwen twenty independent skills | One complete training record per independent request; same system objective | Twenty complete skills, concatenated verbatim without merging or summarizing |",
             "| Trace2Skill analysis | One complete record; choose success/error system by recorded task_success, not approve or process score | Original Success Memory / Failure Cause / Failure Memory schemas |",
             "| Trace2Skill MAP | Seed folder plus structured analysis records from one trajectory | Original JSON edit operations |",
             "| Trace2Skill MERGE | Original folder and independent patches; retain discriminating evidence | Original JSON edit operations |",
             "| Trace2Skill TRANSLATION / VERIFICATION | Use inherited user builders, current folder and actual edits/validation errors | Original JSON edit operations |",
             "| Test execution | Public interface, one independent test initial state, tools and frozen complete skill text | One tool JSON per assistant turn |", "",
             "Extraction does not receive any test question. Test feedback is hidden; skill execution is a multi-turn tool episode, not P01 next_state prediction.", "",
             "Current scorer is retained: process score measures necessary-check coverage; terminal task success additionally checks report applicability, observed findings/evidence and decision.", "",
             "The source records are synthetic scripts. Do not add or claim original native thinking.", ""]
    lines += ["Identical initial fields and identical material observations are stored once and referenced from individual steps. The reading instructions travel with every request. This is a lossless representation, not a generated summary; decoding reconstructs all 130 original steps exactly.", ""]
    sections = [("Shared learning objective", p.RULE_OBJECTIVE), ("Public PR01 task interface", p.PUBLIC_INTERFACE),
                ("Qwen induction system prompt (combined or per trajectory)", p.INDUCTION_SYSTEM),
                ("Qwen induction user template", p.INDUCTION_USER_TEMPLATE), ("Trace2Skill initial SKILL.md", p.SEED),
                ("Trace2Skill success-analysis system prompt", systems["success_analysis_system"]),
                ("Trace2Skill success-analysis user template", p.ANALYSIS_SUCCESS_USER),
                ("Trace2Skill error-analysis system prompt", systems["error_analysis_system"]),
                ("Trace2Skill error-analysis user template", p.ANALYSIS_ERROR_USER)]
    sections += [("Trace2Skill " + stage.upper() + " system prompt", systems[stage + "_system"])
                 for stage in ("map", "merge", "translation", "verification")]
    sections += [("Common English execution system prompt", p.TEST_SYSTEM)]
    for title, text in sections:
        lines += ["## " + title, "", "````text", text.rstrip(), "````", ""]
    lines += ["## Exact request examples", "",
              "- [Qwen combined request](requests/qwen_all20.json)",
              "- [Qwen single-trajectory request R01](requests/qwen_each/R01.json)",
              "- [Trace2Skill success analysis R01](requests/trace_analysis/R01.json)",
              "- [Trace2Skill error analysis R06](requests/trace_analysis/R06.json)",
              "- [Test Q01 without skill](requests/test_direct/Q01.json)",
              "- [Preparation and token audit](PREPARATION_AUDIT.json)", "",
              "MAP/MERGE/TRANSLATION/VERIFICATION user requests depend on actual generated analysis/edits. They are not fabricated here. Reuse the pinned upstream builders when a runner is integrated.",
              "The prompt profile is local preparation only; the existing PR01 run_test12 driver is not silently switched to these prompts.", ""]
    if tokenizer is not None:
        lines += ["## CPU tokenizer preflight", "", "Native-thinking chat templates and the exact stored request messages were counted; this makes no generation request.", "",
                  "| Request group | Input token range | Output budget | All fit 32768? |", "|---|---|---|---|"]
        for prefix in ("qwen_all20", "qwen_each/", "trace_analysis/", "test_direct/"):
            rows = [row for name, row in token_checks.items() if name.startswith(prefix)]
            lines.append(f"| {prefix} | {min(r['input_tokens'] for r in rows)}–{max(r['input_tokens'] for r in rows)} | {rows[0]['output_budget']} | {all(r['fits_32768'] for r in rows)} |")
        lines += ["", "These checks cover fixed induction/analysis requests and the initial no-skill test requests only. Actual MAP/MERGE calls and test contexts containing a generated skill/history require fresh preflight at runtime.", ""]
    write(out / "PROMPTS.md", "\n".join(lines))
    write(out / "FILE_HASHES.json", {f.relative_to(out).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
                                      for f in sorted(out.rglob("*")) if f.is_file()})
    return request_audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--tokenizer", type=Path)
    args = parser.parse_args()
    report = export(args.data, args.out, args.reference, args.tokenizer)
    print(json.dumps({k: v for k, v in report.items() if k not in ("token_preflight", "tokenizer")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
