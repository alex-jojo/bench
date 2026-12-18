"""One shared Trace2Skill driver; the pinned upstream owns evolution algorithms."""
from __future__ import annotations

import contextlib
from pathlib import Path
import shutil
from uuid import uuid4

from .public_rules import skill_rules, with_public_rules
from .model import IncompleteSkill, hashes, save, validate_english
from .analysis_reports import SUCCESS_POLICY, POLICY, parse_analysis_report


POLICY_VERSION = "trace2skill-protected-root-v1"
ENGLISH = ("Write every output field in English, including analysis, reasoning, edits and changelog "
           "entries. Preserve literal identifiers, paths and the required response format.")
EDIT_RULES = (
    "SKILL.md already exists. Edit its body with targeted operations only. Preserve its YAML "
    "frontmatter exactly. Never use create or delete_file on SKILL.md. "
    "For a new reference, use create with file set to references/<filename>.md and include "
    "a separate edit linking it from SKILL.md. Copy existing target headings exactly, including "
    "the number of # characters."
)


def analysis_messages(messages, rules):
    """Use the same English instruction for preflight, generation and replay."""
    first, *rest = with_public_rules(messages, rules)
    return [dict(first, content=first["content"] + "\n\n" + ENGLISH), *rest]


def checked_output(result, folder, phase, budget):
    try:
        text = result.skill()
    except IncompleteSkill as exc:
        reason = "token_limit" if result.finish == "length" else "incomplete"
        save(folder / "incomplete_outputs" / (uuid4().hex + ".json"),
             dict(phase=phase, reason=reason, finish_reason=result.finish,
                  thinking_closed=result.closed, requested_tokens=budget,
                  completion_tokens=result.raw.get("usage", {}).get("completion_tokens"),
                  no_retry=True))
        raise IncompleteSkill(f"{phase}: {reason} ({result.finish}) — {exc}") from exc
    try:
        validate_english(text, phase)
    except ValueError as exc:
        raise IncompleteSkill(f"Non-English Trace2Skill output in {phase}") from exc
    return text


class UpstreamTrace2Skill:
    def __init__(self, upstream, max_calls=200):
        self.upstream, self.max_calls = Path(upstream), max_calls

    def check(self):
        from email_classification_env.mail_trace2skill_upstream import verify_upstream
        return verify_upstream(self.upstream)

    def runtime_sources(self):
        from email_classification_env import mail_trace2skill_upstream, skill_references
        return [Path(mail_trace2skill_upstream.__file__), Path(skill_references.__file__)]

    def extract(self, adapter, instance, folder, model):
        from email_classification_env import mail_trace2skill_upstream as shared
        from email_classification_env.skill_references import POLICY as REFERENCE_POLICY, SkillPatchError
        success_module = self.check()
        Base = shared.load_mail_evolver(self.upstream, record_mode=adapter.record_mode)
        from analysis.report_parsing import parse_error_items, parse_success_items
        folder = Path(folder)
        calls_start = len(model.calls)
        training = adapter.training(instance)
        rules = skill_rules(adapter, instance, training)

        class Bridge:
            phase = "analysis"

            @contextlib.contextmanager
            def scope(self, phase):
                old, self.phase = self.phase, phase
                try:
                    yield
                finally:
                    self.phase = old

            def chat(self, messages, settings=None):
                if len(model.calls) - calls_start >= self_max_calls:
                    raise IncompleteSkill("Trace2Skill extraction call budget exhausted")
                messages = [dict(m) if isinstance(m, dict) else {"role": m.role, "content": m.content} for m in messages]
                # The pinned evolver uses its base budget; explicit phase caps
                # are selected here and recorded in every actual request.
                if settings is not None:
                    requested = settings.to_dict()
                    if requested.get("max_tokens", model.settings.extraction_tokens) != model.settings.extraction_tokens:
                        raise RuntimeError("upstream requested a different extraction budget")
                budget = model.settings.trace_budget(self.phase)
                result = model.generate(with_public_rules(messages, rules), budget,
                    {"endpoint": "extraction", "condition": "trace2skill", "instance": instance, "phase": self.phase})
                return checked_output(result, folder, self.phase, budget)

        self_max_calls = self.max_calls
        bridge = Bridge()
        grouped_success = getattr(adapter, "allow_grouped_success_reports", True)
        success_policy = SUCCESS_POLICY if grouped_success else "Unchanged upstream success parser"
        save(folder / "ANALYSIS_PARSER_POLICY.json", {"policy": POLICY,
            "scope": "All shared-pipeline environments; grouped error-analysis compatibility",
            "success_reports": success_policy,
            "raw_outputs_retained": True})
        errors, successes = [], []
        for row in training:
            ident, successful = adapter.training_id(row), adapter.success(row)
            with bridge.scope("analysis/" + ident):
                text = bridge.chat(analysis_messages(adapter.analysis_messages(row), rules))
            save(folder / "analysis" / (ident + ".md"), text)
            parser = parse_success_items if successful else parse_error_items
            parsed = parse_analysis_report(text, successful, parser, allow_grouped_success=grouped_success)
            items = parsed.items
            save(folder / "analysis" / (ident + ".parse.json"), parsed.audit)
            if parsed.normalized_text is not None:
                save(folder / "analysis" / (ident + ".normalized.md"), parsed.normalized_text)
            if not items or any(not all(item.get(k, "").strip() for k in ("title", "description", "content")) for item in items):
                raise IncompleteSkill("missing structured upstream analysis items at " + ident)
            record = {"instance_id": ident, "source_file": ident + ".md", "items": items}
            (successes if successful else errors).append(record)
        if adapter.record_mode == "success":
            if errors:
                raise RuntimeError("success-only environment unexpectedly supplied failures")
            records = successes
        else:
            records = success_module.normalize_mixed_records(errors, successes)
        save(folder / "parsed_records.json", records)
        work = folder / "working_skill"
        work.mkdir(parents=True)
        save(work / "SKILL.md", adapter.seed())
        evolver = Base(client=bridge, skill_dir=work, batch_size=1, merge_batch_size=5, max_workers=1,
            temperature=model.settings.temperature, max_tokens=model.settings.extraction_tokens,
            output_dir=folder / "evolution", parse_failure_dir=folder / "parse_failures", verbose=False,
            max_skill_lines=500, max_references=5)
        for stage in getattr(adapter, "evolution_stages", ("map", "merge", "translation", "verification")):
            template = {"role": "system", "content": adapter.evolution_system(stage)}
            text = with_public_rules([template], rules)[0]["content"] + "\n\n" + ENGLISH + "\n" + EDIT_RULES
            setattr(evolver, "_" + stage + "_system_prompt", text)
            save(folder / "prompts" / (stage + "_system.txt"), text)
        try:
            result = evolver.run(records, input_mode="records")
        except SkillPatchError as exc:
            raise IncompleteSkill(str(exc)) from exc
        save(folder / "EVOLUTION_RESULT.json", shared.serializable(result))
        if evolver.failed_maps or evolver.failed_merges:
            failures = evolver.failed_maps + evolver.failed_merges
            raise IncompleteSkill("upstream MAP/MERGE failure; partial skill is not tested: " + failures[0])
        valid, explanation = evolver._evolver.validate_skill()
        if not valid:
            raise IncompleteSkill(explanation)
        context = shared.directory_context(work)
        if context == adapter.seed().encode("utf-8"):
            raise IncompleteSkill("upstream produced no skill update")
        shutil.copytree(work, folder / "skill")
        save(folder / "SKILL_BUNDLE.json", {"files_sha256": hashes(folder / "skill"),
             "record_mode": adapter.record_mode, "upstream_revision": shared.REVISION,
             "patch_policy": POLICY_VERSION, "analysis_parser_policy": POLICY,
             "success_parser_policy": success_policy, "reference_policy": REFERENCE_POLICY,
             "evolution_input_policy": "upstream_analysis_items_only",
             "all_generated_text_files_included_verbatim": True, "summarized": False})
        return context.decode("utf-8")
