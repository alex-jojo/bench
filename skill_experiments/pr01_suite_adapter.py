"""Twelve PR01 organizations, original prompt interface and isolated policies."""
from pathlib import Path

from .adapters import PR01Adapter, PR01Episode, read, jsonl
from parallel_review_env.suite import PolicySession, complete_rules


class PR01SuiteAdapter(PR01Adapter):
    name = "pr01_suite"

    def __init__(self, data, prompt_dir=None):
        super().__init__(data, prompt_dir)
        self.prompt_profile += "_twelve_10x10"

    def instances(self):
        return sorted(p.name for p in (self.data / "instances").iterdir() if (p / "public/training/trajectories.jsonl").is_file())

    def root(self, instance):
        if instance not in self.instances(): raise ValueError("unknown PR01 organization")
        return self.data / "instances" / instance

    def training(self, instance):
        return self.prompts.public_episodes(self.root(instance))

    def questions(self, instance):
        return jsonl(self.root(instance) / "public/test/questions.jsonl")

    def induction_messages(self, instance, trace_id=None):
        return self.prompts.induction_messages(self.root(instance), trace_id)

    def experiences(self, instance):
        return self.prompts.render_log(self.training(instance))

    def complete_rules(self, instance):
        return complete_rules(read(self.root(instance) / "private/policy.json"))

    def session(self, instance, question):
        return SuiteEpisode(self, instance, question)

    def runtime_sources(self):
        from parallel_review_env import suite
        return super().runtime_sources() + [Path(suite.__file__), Path(__file__)]


class SuiteEpisode(PR01Episode):
    def __init__(self, adapter, instance, question):
        self.adapter, self.question = adapter, question
        root = adapter.root(instance)
        self.data_root = root
        self.env = PolicySession(read(root / "private/cases" / (question["id"] + ".json")), read(root / "private/policy.json"), budget=12)
        self.done = False

    def grade(self):
        result = self.env.evaluation()
        return {"success": result["task_success"], "process_points": result["points"], "max_process_points": result["max_points"],
            "process_rate": result["points"] / result["max_points"], "termination_reason": result["termination_reason"],
            "environment_result": result, **{k:result[k] for k in ["report_partial_score", "correct_reported_items", "extra_reported_items", "required_report_items", "report_score_version"]}}
