"""One shared Trace2Skill driver; the pinned upstream owns evolution algorithms."""
from __future__ import annotations

import contextlib
from pathlib import Path
import shutil

from .bool_protocol import PRIORITIES, allowed_labels
from .public_rules import with_public_rules
from .model import IncompleteSkill, hashes, save
from .analysis_reports import GROUPED_SUCCESS_POLICY, POLICY, parse_analysis_report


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
        rules = adapter.public_rules(instance)
        training = adapter.training(instance)
        labels = None
        if instance.startswith(("MX", "OD", "CO")):
            initial = training[0]["initial_observation"]
            # Older mail replays predate the explicit options field.
            options = initial.get("options", PRIORITIES) if instance.startswith("MX") else initial["options"]
            labels = allowed_labels(options)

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
                result = model.generate(with_public_rules(messages, rules), model.settings.trace_budget(self.phase),
                    {"endpoint": "extraction", "condition": "trace2skill", "instance": instance, "phase": self.phase})
                return result.skill()

        self_max_calls = self.max_calls
        bridge = Bridge()
        grouped_success = getattr(adapter, "allow_grouped_success_reports", False)
        save(folder / "ANALYSIS_PARSER_POLICY.json", {"policy": POLICY,
            "scope": "All shared-pipeline environments; grouped error-analysis compatibility",
            "success_reports": GROUPED_SUCCESS_POLICY if grouped_success else "Unchanged upstream success parser",
            "raw_outputs_retained": True})
        errors, successes = [], []
        for row in training:
            ident, successful = adapter.training_id(row), adapter.success(row)
            with bridge.scope("analysis/" + ident):
                text = bridge.chat(adapter.analysis_messages(row))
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
            text = with_public_rules([template], rules)[0]["content"]
            if labels and stage in ("map", "merge"):
                text = labels + "\n\n" + text
            setattr(evolver, "_" + stage + "_system_prompt", text)
            save(folder / "prompts" / (stage + "_system.txt"), text)
        try:
            result = evolver.run(records, input_mode="records")
        except SkillPatchError as exc:
            raise IncompleteSkill(str(exc)) from exc
        save(folder / "EVOLUTION_RESULT.json", shared.serializable(result))
        if evolver.failed_maps or evolver.failed_merges:
            raise IncompleteSkill("upstream MAP/MERGE failure; partial skill is not tested")
        valid, explanation = evolver._evolver.validate_skill()
        if not valid:
            raise IncompleteSkill(explanation)
        context = shared.directory_context(work)
        if context == adapter.seed().encode("utf-8"):
            raise IncompleteSkill("upstream produced no skill update")
        shutil.copytree(work, folder / "skill")
        save(folder / "SKILL_BUNDLE.json", {"files_sha256": hashes(folder / "skill"),
             "record_mode": adapter.record_mode, "upstream_revision": shared.REVISION,
             "analysis_parser_policy": POLICY,
              "reference_policy": REFERENCE_POLICY,
             "evolution_input_policy": "upstream_analysis_items_only",
             "all_generated_text_files_included_verbatim": True, "summarized": False})
        return context.decode("utf-8")
