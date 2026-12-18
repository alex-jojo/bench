"""Use the shared pinned Trace2Skill engine; keep workflow execution and scoring."""
from pathlib import Path

from skill_experiments.model import hashes, validate_english
from skill_experiments.trace2skill import UpstreamTrace2Skill, analysis_messages
from .runner import read, require


def build_extractor(config):
    return UpstreamTrace2Skill(config["upstream"], max_calls=config.get("trace_max_calls", 200))


def runtime_sources(config):
    from skill_experiments import analysis_reports, trace2skill
    from .adapter import SuiteAdapter
    extractor = build_extractor(config)
    extractor.check()  # Same clean, pinned Git revision as the shared runner.
    upstream = Path(config["upstream"])
    return [Path(analysis_reports.__file__), Path(trace2skill.__file__), *extractor.runtime_sources(),
            *SuiteAdapter.trace_prompt_dir.iterdir(), *upstream.rglob("*.py"), *upstream.rglob("*.txt")]


def audit_extraction(adapter, instance, base, calls, status, config):
    """Check saved analysis inputs, parsed records and the complete skill bundle."""
    from skill_experiments.analysis_reports import SUCCESS_POLICY, parse_analysis_report
    from email_classification_env.mail_trace2skill_upstream import directory_context, REVISION
    module = build_extractor(config).check()
    from analysis.report_parsing import parse_error_items, parse_success_items

    require(len(calls) <= config.get("trace_max_calls", 200), "Trace2Skill call cap exceeded")
    rules = adapter.public_rules(instance)
    require(all(rules in request["messages"][0]["content"] for _, _, request, _ in calls),
            "Missing public rules in a Trace2Skill request")
    rows = adapter.training(instance)
    analyses = [c for c in calls if c[0]["phase"].startswith("analysis/")]
    expected = [adapter.training_id(r) for r in rows]
    require([c[0]["phase"][9:] for c in analyses] == expected[:len(analyses)], "Missing or reordered Trace2Skill analyses")
    failed = status == "skipped_extraction_failed"
    if failed:
        failure = read(base / "EXTRACTION_FAILED.json")
        require(failure["no_retry"] is True and failure["partial_set_not_used"] is True and failure["reason"],
                "Trace2Skill failure was not preserved")
        require(not (base / "SKILL.md").exists(), "Partial Trace2Skill output was used")
    else:
        require(len(analyses) == len(rows), "Trace2Skill did not analyze all training records")
    # Evolution starts only after all per-record analyses have completed.
    if any(not c[0]["phase"].startswith("analysis/") for c in calls):
        require(len(analyses) == len(rows) and calls[:len(rows)] == analyses, "Evolution preceded completed analyses")
    errors, successes = [], []
    parse_complete = len(analyses) == len(rows)
    parser_policy = base / "trace2skill/ANALYSIS_PARSER_POLICY.json"
    recover_titles = parser_policy.is_file() and read(parser_policy)["success_reports"] == SUCCESS_POLICY
    for row, (meta, state, request, final) in zip(rows, analyses):
        ident = adapter.training_id(row)
        require(request["messages"] == analysis_messages(adapter.analysis_messages(row), rules), "Trace2Skill analysis input differs")
        report = base / "trace2skill/analysis" / (ident + ".md")
        usable = state["thinking_closed"] and state["finish_reason"] == "stop" and final.strip()
        if usable:
            try:
                validate_english(final, meta["phase"])
            except ValueError:
                usable = False
        if not usable:
            require(failed and meta == calls[-1][0] and not report.exists(), "Incomplete analysis was reused")
            parse_complete = False
            continue
        require(report.read_bytes() == final.encode("utf-8"), "Trace2Skill analysis output differs")
        successful = adapter.success(row)
        parsed = parse_analysis_report(final, successful, parse_success_items if successful else parse_error_items,
                                       allow_grouped_success=recover_titles)
        require(read(report.with_suffix(".parse.json")) == parsed.audit, "Trace2Skill parser audit differs")
        complete = bool(parsed.items) and all(all(i.get(k, "").strip() for k in ("title", "description", "content")) for i in parsed.items)
        if not complete:
            require(failed and meta == calls[-1][0], "Invalid analysis was used")
            parse_complete = False
        record = {"instance_id": ident, "source_file": ident + ".md", "items": parsed.items}
        (successes if successful else errors).append(record)
    if parse_complete:
        require(read(base / "trace2skill/parsed_records.json") == module.normalize_mixed_records(errors, successes),
                "Evolution records differ from upstream analysis items")
    if failed:
        return
    require(any(c[0]["phase"] == "map" for c in calls), "Missing upstream MAP calls")
    require(all(c[1]["thinking_closed"] and c[1]["finish_reason"] == "stop" and c[3].strip() for c in calls),
            "Incomplete evolution response was used")
    bundle_root = base / "trace2skill/skill"
    bundle = read(base / "trace2skill/SKILL_BUNDLE.json")
    require(bundle["upstream_revision"] == REVISION and bundle["record_mode"] == "combined"
            and bundle["evolution_input_policy"] == "upstream_analysis_items_only", "Trace2Skill method contract differs")
    require(hashes(bundle_root) == bundle["files_sha256"], "Trace2Skill skill files changed")
    require(directory_context(bundle_root) == (base / "SKILL.md").read_bytes(), "Trace2Skill references were omitted or changed")
