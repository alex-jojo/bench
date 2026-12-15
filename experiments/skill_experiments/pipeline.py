"""The same six-condition lifecycle for one-step and multi-step environments."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from .public_rules import skill_rules, with_public_rules
from .adapters import create_adapter
from .model import ContextLimit, IncompleteSkill, RecordedModel, hashes, save
from . import skillrefiner

CONDITIONS = {"direct": "Direct", "given_rules": "Given rules", "direct20": "Twenty trajectories",
              "qwen_one": "One pooled Qwen skill", "qwen_twenty": "Twenty Qwen skills", "trace2skill": "Trace2Skill"}


SUPPORTED = {**CONDITIONS, "skillrefiner": "SkillRefiner", "seed_only": "Public seed only"}


def concatenate(skills):
    if len(skills) != 20 or any(not text.strip() for _, text in skills):
        raise IncompleteSkill("twenty complete independent skills are required")
    return "\n\n".join(f"<trajectory_skill id=\"{ident}\">\n{text}\n</trajectory_skill>" for ident, text in skills)


def observation_message(session, observation):
    if hasattr(session, "observation_message"):
        return session.observation_message(observation)
    return "Observation:\n" + json.dumps(observation, ensure_ascii=False)


class Pipeline:
    def __init__(self, adapter, out, settings, counter, transport, *, conditions=None, instances=None,
                 actual=False, endpoints=None, trace_extractor=None, shared_test=None):
        self.adapter, self.out, self.settings = adapter, Path(out), settings
        self.conditions = tuple(CONDITIONS if conditions is None else conditions)
        if not self.conditions or len(set(self.conditions)) != len(self.conditions) or any(c not in SUPPORTED for c in self.conditions):
            raise ValueError("select distinct supported experimental conditions")
        if {"seed_only", "skillrefiner"}.intersection(self.conditions) and adapter.name not in (
                "mail", "mail_mixed", "pr01_suite", "puzzle", "workflow_dependency"):
            raise ValueError(f"Unsupported SkillRefiner environment: {adapter.name}")
        self.refiner = None
        self.instances = tuple(adapter.instances() if instances is None else instances)
        if not self.instances or len(set(self.instances)) != len(self.instances) or any(i not in adapter.instances() for i in self.instances):
            raise ValueError("select distinct known environment instances")
        self.model = RecordedModel(self.out, settings, counter, transport, actual=actual, endpoints=endpoints)
        self.trace_extractor = trace_extractor
        self.results = {}
        self.owns_output = False
        self.shared_test = shared_test
        self.evaluator_data = Path(adapter.data).resolve() if hasattr(adapter, "data") else None

    def context(self, instance, condition):
        if condition == "direct":
            return "none", ""
        if condition == "given_rules":
            from experiments.baseline_suites import adapter_reference
            return "rules", adapter_reference(self.adapter, instance, condition)
        if condition == "direct20":
            return "experiences", self.adapter.experiences(instance)
        raise ValueError("a learned skill must be frozen before this condition")

    def prepare(self):
        self.out.mkdir(parents=True, exist_ok=False)
        self.owns_output = True
        # Only explicitly public evidence belongs in the distributable data snapshot.
        public = self.out / "provenance/data"
        public.mkdir(parents=True)
        evaluator_hashes = hashes(self.adapter.data)
        for relative in evaluator_hashes:
            path = Path(relative)
            parts = path.parts[:-1]
            if {"private", "author"}.intersection(parts):
                continue
            mail_training = (self.adapter.name.startswith("mail") and path.parent.name == "training20"
                             and path.name in ("trajectories.jsonl", "LABEL_CONTRACT.json"))
            if "public" in parts or mail_training:
                save(public / path, (self.adapter.data / path).read_bytes())
        from . import induction_prompts
        sources = [*self.adapter.prompt_sources(), Path(induction_prompts.__file__)]
        for path in sources:
            target = self.out / "provenance/prompts" / path.name
            save(target, path.read_bytes())
        runtime_sources = list(self.adapter.runtime_sources())
        public_runtime = list(getattr(self.adapter, "public_runtime_sources", lambda: [])())
        if self.shared_test is not None:
            from evaluation import baseline_eval, baseline_suites, request_ledger
            from experiments import constrained_actions
            from experiments.four_systems import experiment
            shared_sources = [Path(module.__file__) for module in
                              (baseline_eval, baseline_suites, request_ledger, constrained_actions, experiment)]
            if self.adapter.name == "pr01_suite" and self.settings.model == "Qwen3-4B":
                from experiments import legal_actions
                shared_sources.append(Path(legal_actions.__file__))
            runtime_sources.extend(shared_sources)
            public_runtime.extend(shared_sources)
        # The remaining runtime sources can contain author mechanisms and stay hash-only.
        for path in public_runtime:
            save(self.out / "provenance/environment_code" / path.name, path.read_bytes())
        shutil.copytree(Path(__file__).resolve().parent, self.out / "provenance/skill_experiments",
                        ignore=shutil.ignore_patterns("__pycache__"))
        trace_sources = (list(self.trace_extractor.runtime_sources())
                         if "trace2skill" in self.conditions and hasattr(self.trace_extractor, "runtime_sources") else [])
        for path in trace_sources:
            save(self.out / "provenance/trace_adapter_code" / path.name, path.read_bytes())
        manifest = {"environment": self.adapter.name, "prompt_profile": self.adapter.prompt_profile,
            "instances": list(self.instances), "conditions": {c: SUPPORTED[c] for c in self.conditions},
            "settings": asdict(self.settings), "endpoints": self.model.endpoints,
            "source": "actual_model_api" if self.model.actual else "offline_mock_or_preparation",
            "environment_prompt_dir": str(getattr(self.adapter, "prompt_dir", "")),
            "policy_access": "given_rules context only; test gold/backend scoring never inserted into prompts",
            "per_trace_skills": "twenty independent complete first outputs, concatenated verbatim without summarization",
            "data_sha256": hashes(public), "evaluator_data_sha256": evaluator_hashes,
            "evaluator_data": str(self.evaluator_data),
            "source_sha256": hashes(Path(__file__).resolve().parent),
            "trace_adapter_sources_sha256": {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in trace_sources},
            "prompt_sources_sha256": {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in sources},
            "environment_sources_sha256": {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in runtime_sources},
            "model_calls_at_prepare": 0}
        if self.shared_test is not None:
            from experiments.baseline_eval import PROTOCOL
            manifest["evaluation_protocol"] = PROTOCOL
        if "skillrefiner" in self.conditions:
            manifest["skillrefiner_protocol"] = skillrefiner.PROTOCOL
        save(self.out / "manifest.json", manifest)
        def verify_prompt_sources():
            for path, expected in {**manifest["prompt_sources_sha256"], **manifest["environment_sources_sha256"],
                                   **manifest["trace_adapter_sources_sha256"]}.items():
                if hashlib.sha256(Path(path).read_bytes()).hexdigest() != expected:
                    raise RuntimeError("prompt source changed during the experiment")
        self.model.before_generate = verify_prompt_sources
        fixed = []
        for instance in self.instances:
            suite = self.comparison_suite(instance) if self.shared_test is not None else None
            rows = self.adapter.training(instance)
            if len(rows) != 20:
                raise ValueError("all selected instances must have twenty training experiences")
            questions = self.adapter.questions(instance)
            save(self.out / "instances" / instance / "DATA_COUNTS.json", {
                "training": len(rows), "questions": len(questions),
                "success_analysis": sum(self.adapter.success(r) for r in rows),
                "error_analysis": sum(not self.adapter.success(r) for r in rows),
                "trace_record_mode": self.adapter.record_mode})
            for condition in self.conditions:
                if condition == "skillrefiner":
                    skillrefiner.prepare(self.adapter, instance, self.out / "prepared" / instance / condition)
                elif condition in ("direct", "given_rules", "direct20", "seed_only"):
                    kind, context = ("skill", self.adapter.seed()) if condition == "seed_only" else self.context(instance, condition)
                    save(self.out / "prepared" / instance / condition / "CONTEXT.txt", context)
                    for q in questions:
                        messages = (suite.opening(q["id"], condition, context if kind == "skill" else "", suite.session(q["id"]))
                                    if suite else self.adapter.session(instance, q).messages(kind, context))
                        row = self.model.preflight(messages, self.settings.test_tokens)
                        fixed.append({"instance": instance, "condition": condition, "case": q["id"], **row})
                        save(self.out / "prepared" / instance / condition / (q["id"] + ".json"), messages)
                elif condition in ("qwen_one", "qwen_twenty"):
                    selected = [None] if condition == "qwen_one" else [self.adapter.training_id(r) for r in rows]
                    budget = self.settings.extraction_tokens if condition == "qwen_one" else self.settings.individual_tokens
                    for ident in selected:
                        messages = self.adapter.induction_messages(instance, ident)
                        row = self.model.preflight(messages, budget)
                        fixed.append({"instance": instance, "condition": condition, "trace": ident, **row})
                        save(self.out / "prepared" / instance / condition / ((ident or "all20") + ".json"), messages)
                else:
                    # Multi-select preflight must use the same creation context as Trace2Skill.
                    rules = (skill_rules(self.adapter, instance, rows)
                             if instance.startswith(("GB", "PR", "MR", "OL"))
                             else self.adapter.public_rules(instance))
                    for record in rows:
                        messages = with_public_rules(self.adapter.analysis_messages(record), rules)
                        row = self.model.preflight(messages, self.settings.trace_budget("analysis/" + self.adapter.training_id(record)))
                        ident = self.adapter.training_id(record)
                        fixed.append({"instance": instance, "condition": condition, "trace": ident, **row})
                        save(self.out / "prepared" / instance / condition / (ident + ".json"), messages)
        save(self.out / "PREFLIGHT.json", {"passed": True, "fixed_requests": fixed, "model_calls": 0,
             "dynamic_preflight": "Actual generated skills, upstream evolution requests and every multi-turn history are checked before each call."})
        return fixed

    def extract(self, instance, condition, folder):
        if condition == "skillrefiner":
            if self.refiner is None:
                self.refiner = skillrefiner.SkillRefiner()
            skill = self.refiner.extract(self.adapter, instance, folder / "refinement", self.model)
        elif condition == "seed_only":
            skill = self.adapter.seed()
        elif condition == "trace2skill":
            if self.trace_extractor is None:
                raise ValueError("Trace2Skill requires a pinned upstream extractor")
            skill = self.trace_extractor.extract(self.adapter, instance, folder / "trace2skill", self.model)
        elif condition == "qwen_one":
            result = self.model.generate(self.adapter.induction_messages(instance), self.settings.extraction_tokens,
                {"endpoint": "extraction", "instance": instance, "condition": condition, "phase": "induction/all20"})
            skill = result.skill()
        else:
            complete, failures = [], []
            for row in self.adapter.training(instance):
                ident = self.adapter.training_id(row)
                result = self.model.generate(self.adapter.induction_messages(instance, ident), self.settings.individual_tokens,
                    {"endpoint": "extraction", "instance": instance, "condition": condition, "phase": "induction/" + ident})
                try:
                    text = result.skill()
                except IncompleteSkill:
                    failures.append(ident)
                else:
                    save(folder / "individual_skills" / (ident + ".md"), text)
                    complete.append((ident, text))
            if failures:
                save(folder / "INCOMPLETE_SKILLS.json", failures)
                raise IncompleteSkill("incomplete first skills: " + ", ".join(failures))
            skill = concatenate(complete)
        save(folder / "SKILL.md", skill)
        save(folder / "FROZEN.json", {"sha256": hashlib.sha256(skill.encode("utf-8")).hexdigest(),
             "bytes": len(skill.encode("utf-8")), "manual_edits": False})
        return skill

    def comparison_suite(self, instance):
        from experiments.baseline_suites import Suite, adapter_family
        return Suite(adapter_family(self.adapter), instance, adapter=self.adapter)

    def evaluate(self, instance, condition, folder, kind, context, *, question_context=None):
        if self.shared_test is None:
            raise ValueError("Held-out scoring requires the shared evaluator. Run skill_experiments eval.")
        from experiments.baseline_eval import evaluate
        suite = self.comparison_suite(instance)
        save(folder / "CONTEXT.txt", context)
        skills = {}
        for qid, question in suite.questions.items():
            try:
                skills[qid] = question_context(question) if question_context else (context if kind == "skill" else "")
            except (ContextLimit, IncompleteSkill) as exc:
                save(folder / "cases" / qid / "CREATION_ERROR.json", {"case": qid, "tested": False, "reason": str(exc)})
        refinement = folder / "refinement" if condition == "skillrefiner" else None
        metrics = evaluate(suite, condition, skills, folder / "evaluation", model=self.settings.model,
                           refinement_dir=refinement, require_actual=self.model.actual,
                           test_tokens=self.settings.test_tokens, context_window=self.settings.context_window,
                           **self.shared_test)
        for row in metrics["cases"]:
            case = row["id"]
            episode = json.loads((folder / "evaluation/cases" / case / "episode.json").read_bytes())
            save(folder / "cases" / case / "STEPS.json", episode["steps"])
            save(folder / "cases" / case / "RESULT.json", {**row["grade"], **row})
            if question_context:
                save(folder / "cases" / case / "TASK_SKILL.md", skills[case])
        metrics["skipped_tests"] = len(metrics["missing_cases"])
        save(folder / "METRICS.json", metrics)
        return metrics

    def progress(self, **extra):
        save(self.out / "progress.json", {"model_calls": len(self.model.calls), **extra})

    def summary(self):
        save(self.out / "RESULTS.json", self.results)
        aggregate = {}
        for condition in self.conditions:
            rows = [self.results.get(instance, {}).get(condition, {}) for instance in self.instances]
            statuses = ("complete", "partial") if self.shared_test is not None else ("complete",)
            scored = [row for row in rows if row.get("status") in statuses and row["total"]]
            total = sum(row["total"] for row in scored)
            correct = sum(row["correct"] for row in scored)
            item = {"correct": correct, "tested": total, "accuracy": correct / total if total else None,
                    "planned": sum(len(self.adapter.questions(i)) for i in self.instances),
                    "complete_instances": sum(row.get("status") == "complete" for row in rows),
                    "extraction_failed_instances": sum(row.get("status") == "extraction_failed" for row in rows),
                    "skipped_tests": sum(row.get("skipped_tests", 0) for row in rows),
                    "test_model_calls": sum(row.get("test_model_calls", 0) for row in rows),
                    "extraction_model_calls": sum(row["endpoint"] == "extraction" and row["condition"] == condition for row in self.model.calls)}
            if self.shared_test is not None and condition == "qwen_twenty":
                item["planned"] = 0
                item["extracted_instances"] = sum(row.get("status") == "extracted" for row in rows)
            if scored and all("mean_process_rate" in row for row in scored):
                item["mean_process_rate"] = sum(row["mean_process_rate"] * row["total"] for row in scored) / total
                item["full_process_cases"] = sum(row["full_process_cases"] for row in scored)
            if scored and all("mean_report_partial_score" in row for row in scored):
                item["mean_report_partial_score"] = sum(row["mean_report_partial_score"] * row["total"] for row in scored) / total
                item["report_score_version"] = scored[0]["report_score_version"]
            if scored and all("answer_correct" in row for row in scored):
                item["answer_correct"] = sum(row["answer_correct"] for row in scored)
                item["answer_accuracy"] = item["answer_correct"] / total
                item["new_process_points"] = sum(row["new_process_points"] for row in scored)
                item["zero_reward_calls"] = sum(row["zero_reward_calls"] for row in scored)
            if condition == "skillrefiner":
                item["partial_format_instances"] = [
                    iid for iid, row in zip(self.instances, rows)
                    if row.get("refinement_format_status") == "partial"
                ]
            aggregate[condition] = item
        save(self.out / "AGGREGATE.json", aggregate)
        lines = ["| Environment instance | " + " | ".join(SUPPORTED[c] for c in self.conditions) + " |",
                 "|---|" + "---|" * len(self.conditions)]
        for instance in self.instances:
            cells = []
            for c in self.conditions:
                r = self.results.get(instance, {}).get(c, {})
                if self.shared_test is not None and r.get("status") == "partial":
                    cells.append(f"{r['correct']}/{r['total']} ({r['total']}/{r['planned']} scored)")
                    continue
                cells.append((f"{r['mean_report_partial_score']:.1%} ({r['correct']}/{r['total']})" if "mean_report_partial_score" in r else
                              f"{r['correct']}/{r['total']}") if r.get("status") == "complete" else r.get("status", "pending"))
            lines.append("| " + instance + " | " + " | ".join(cells) + " |")
        lines.append("| ALL | " + " | ".join((f"{aggregate[c]['extracted_instances']} extracted"
            if "extracted_instances" in aggregate[c] else f"{aggregate[c]['mean_report_partial_score']:.1%} ({aggregate[c]['correct']}/{aggregate[c]['tested']})"
            if "mean_report_partial_score" in aggregate[c] else f"{aggregate[c]['correct']}/{aggregate[c]['tested']}") for c in self.conditions) + " |")
        if any("mean_report_partial_score" in r for r in aggregate.values()):
            lines += ["", "Percentage = mean partial report score; parentheses = strict fully correct / tested. Unsubmitted or invalid reports score zero."]
        partial = aggregate.get("skillrefiner", {}).get("partial_format_instances", [])
        if partial:
            lines += ["", "SkillRefiner scored instances with rejected refinement responses: " + ", ".join(partial) + "."]
        lines += ["", "Extraction failures skip that condition/instance's tests and are reported separately; missing/invalid test submissions count as failures.",
                  "One-step and multi-step environments retain their own parser, feedback, budget and success definition."]
        save(self.out / "SUMMARY.md", "\n".join(lines) + "\n")

    def run(self, *, prepare_only=False):
        if self.model.actual and self.shared_test is None and not prepare_only:
            raise ValueError("Configure the shared evaluator before running held-out tests.")
        # Grading and oracle prompts need the complete, frozen dataset. Keep this
        # working copy in the evaluator's temporary directory, outside the result.
        with TemporaryDirectory() as scratch:
            data = Path(scratch) / self.evaluator_data.name
            shutil.copytree(self.evaluator_data, data, ignore=shutil.ignore_patterns("__pycache__"))
            original = self.adapter
            self.adapter = create_adapter(original.name, data, getattr(original, "prompt_dir", None))
            try:
                return self._run(prepare_only)
            finally:
                self.adapter = original

    def call_counts(self):
        from evaluation.request_ledger import request_counts
        counts = request_counts(self.out / "conditions")
        counts["logical_model_calls"] += len(self.model.calls)
        if self.model.actual:
            counts["physical_api_requests"] += len(self.model.calls)
        return counts

    def _run(self, prepare_only):
        try:
            self.prepare()
            if prepare_only:
                self.progress(status="prepared_no_inference", actual_model_calls=0)
                return {"status": "prepared_no_inference", "model_calls": 0}
            if "trace2skill" in self.conditions and hasattr(self.trace_extractor, "check"):
                self.trace_extractor.check()
            for instance in self.instances:
                self.results[instance] = {}
                for condition in self.conditions:
                    folder = self.out / "conditions" / condition / "instances" / instance
                    self.progress(condition=condition, instance=instance, phase="context")
                    if condition in ("direct", "given_rules", "direct20"):
                        kind, context = self.context(instance, condition)
                    else:
                        try:
                            context = self.extract(instance, condition, folder)
                        except IncompleteSkill as exc:
                            self.results[instance][condition] = {"status": "extraction_failed", "reason": str(exc),
                                "skipped_tests": 0 if self.shared_test is not None and condition == "qwen_twenty" else len(self.adapter.questions(instance))}
                            save(folder / "EXTRACTION_FAILURE.json", self.results[instance][condition])
                            self.summary()
                            continue
                        kind = "skill"
                    if self.shared_test is not None and condition == "qwen_twenty":
                        save(folder / "CONTEXT.txt", context)
                        self.results[instance][condition] = {"status": "extracted", "planned": 0}
                    else:
                        self.results[instance][condition] = self.evaluate(instance, condition, folder, kind, context)
                    self.summary()
            self.progress(status="complete")
            save(self.out / "CALL_LEDGER.json", self.model.calls)
            from .audit import audit_run
            audit_run(self.out, self.model.counter, evaluator_data=self.adapter.data)
            test_requests = sum(row.get("recorded_test_requests", 0) for instance in self.results.values()
                                for row in instance.values())
            counts = self.call_counts()
            save(self.out / "COMPLETE.json", {"completed": True, "model_calls": counts["logical_model_calls"],
                "shared_test_requests": test_requests,
                "actual_model_calls": counts["physical_api_requests"] if self.model.actual else 0, **counts})
            return self.results
        except BaseException as exc:
            if self.owns_output:
                counts = self.call_counts()
                save(self.out / "FATAL.json", {"error": type(exc).__name__ + ": " + str(exc),
                     "model_calls": counts["logical_model_calls"], **counts})
            raise
        finally:
            if self.owns_output:
                save(self.out / "CALL_LEDGER.json", self.model.calls)
