"""BR01 v5 binding/dependency experiments using the reviewed English prompts."""
from copy import deepcopy
import json
from pathlib import Path

from .adapters import jsonl, read, reference_block


class BusinessAdapter:
    name = "br01"
    allow_grouped_success_reports = True
    prompt_profile = "english_dependency_v1_pipeline"
    record_mode = "combined"

    def __init__(self, data, prompt_dir=None):
        from business_trace_env import workflow_prompts
        self.data, self.prompts = Path(data), workflow_prompts

    def instances(self):
        return ["BR01"]

    def training(self, instance):
        return self.prompts.public_episodes(self.data)

    def training_id(self, row):
        return row["id"]

    def success(self, row):
        return row["final"]["full_success"]

    def questions(self, instance):
        return jsonl(self.data / "public/test/questions.jsonl")

    def induction_messages(self, instance, trace_id=None):
        return self.prompts.induction_messages(self.data, trace_id)

    def analysis_messages(self, row):
        return self.prompts.analysis_messages(row)

    def seed(self):
        return self.prompts.SEED

    def evolution_system(self, stage):
        return self.prompts.evolution_system(stage)

    def experiences(self, instance):
        return self.prompts.render_log(self.training(instance))

    def complete_rules(self, instance):
        # Explicit author-rules baseline only; never part of induction or learned skill.
        return (Path(__file__).resolve().parents[1] / "business_trace_env/policies/br01_dependency_v5_en.md").read_text(encoding="utf-8")

    def session(self, instance, question):
        return BusinessEpisode(self, question)

    def prompt_sources(self):
        return [Path(self.prompts.__file__), *self.prompts.PROMPTS.iterdir()]

    def runtime_sources(self):
        from business_trace_env import core, scoring, catalog, run_qwen
        return [Path(m.__file__) for m in (core, scoring, catalog, run_qwen)] + [
            Path(__file__).resolve().parents[1] / "business_trace_env/policies/br01_dependency_v5_en.md"]


class BusinessEpisode:
    max_calls = 14

    def __init__(self, adapter, question):
        from business_trace_env.core import Session
        from business_trace_env.catalog import DEPENDENCY_CONTRACT
        from business_trace_env.scoring import DEPENDENCY_SCHEME
        self.adapter, self.question = adapter, deepcopy(question)
        self.env = Session(read(adapter.data / "private/worlds.json")[question["id"]],
                           question["task"], budget=self.max_calls,
                           progress_scheme=DEPENDENCY_SCHEME, tool_contract=DEPENDENCY_CONTRACT)
        self.done = False

    def messages(self, kind, context):
        initial = self.env.initial(False)
        if kind == "none":
            if context:
                raise ValueError("direct condition must have no reference")
            return self.adapter.prompts.execution_messages(initial)
        if kind == "skill":
            return self.adapter.prompts.execution_messages(initial, context)
        return [{"role": "system", "content": self.adapter.prompts.TEST_SYSTEM + reference_block(kind, context)},
                {"role": "user", "content": json.dumps({"initial_observation": initial}, ensure_ascii=False, separators=(",", ":"))}]

    def step(self, final, usable=True):
        from business_trace_env.core import public_event
        from business_trace_env.run_qwen import parse_decision_record, decision_error, ACTION_PARSER_VERSION
        if self.done:
            raise RuntimeError("episode already ended")
        parsed = parse_decision_record(final, ACTION_PARSER_VERSION) if usable else {
            "accepted": False, "decision": None, "error": {"error": "incomplete_native_thinking",
            "message": "No complete final action was produced; no tool action was inferred."}}
        if parsed["accepted"]:
            action = parsed["decision"]["action"]
            call = {"tool": action["name"], "arguments": action["arguments"]}
            event = self.env.step(call["tool"], call["arguments"])
            error = None
        else:
            call, error = None, parsed["error"]
            event = self.env.format_error(error)
        self.done = self.env.done
        return {"call": call, "parse_error": error, "decision_parse": parsed,
                "observation": public_event(event, False)}

    def grade(self):
        if not self.done:
            raise RuntimeError("cannot grade an unfinished episode")
        total = len(self.env.scorer.reached)
        initial = len(self.env.initial_achievements)
        earned = len(self.env.scorer.reached - self.env.initial_achievements)
        remaining = 7 - initial
        answer = self.env.success is True
        complete = answer and total == 7
        result = {"success": complete, "answer_success": answer,
                "initial_points": initial, "total_coverage_points": total, "max_total_coverage_points": 7,
                "process_points": earned, "max_process_points": remaining, "process_rate": earned / remaining,
                "environment_calls": len(self.env.events), "optimal_remaining_calls": remaining,
                "excess_calls_if_complete": len(self.env.events) - remaining if complete else None,
                "zero_reward_calls": sum(e["reward"] == 0 for e in self.env.events),
                "termination_reason": self.env.termination_reason,
                "environment_result": {"events_author_only": deepcopy(self.env.events),
                                       "achievements_author_only": sorted(self.env.scorer.reached)}}
        # Author diagnostics are loaded only after the attempt is over.
        annotation_path = self.adapter.data / "private/annotations.json"
        if annotation_path.exists():
            note = read(annotation_path).get("test", {}).get(self.question["id"], {})
            if note.get("group"):
                result["test_group"] = note["group"]
        return result
