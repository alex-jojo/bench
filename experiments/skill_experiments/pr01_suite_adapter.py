"""Twelve PR01 organizations, original prompt interface and isolated policies."""
import json
from pathlib import Path

from .public_rules import with_public_rules
from .adapters import PR01Adapter, PR01Episode, read, jsonl
from parallel_review_env.suite import PolicySession, complete_rules


class PR01SuiteAdapter(PR01Adapter):
    name = "pr01_suite"

    def __init__(self, data, prompt_dir=None):
        super().__init__(data, prompt_dir)
        self.prompt_profile += "_twelve_10x10"
        self.feedback_mode = read(self.data / "FEEDBACK_MODE.json")["mode"]
        assert self.feedback_mode == "hidden", "This experiment never exposes live reward"
        if read(self.data / "IDENTIFIERS.json") != {"identifier_format": "pr01_native_short_ids_v1"}:
            raise ValueError("expected native short-ID data; use the migrated dataset")
        self.prompt_profile += "_native_short_ids_v1"

    def instances(self):
        return sorted(p.name for p in (self.data / "instances").iterdir() if (p / "public/training/trajectories.jsonl").is_file())

    def public_rules(self, instance):
        from experiments.four_systems.public_rules import public_rules
        return public_rules(instance)

    def root(self, instance):
        if instance not in self.instances(): raise ValueError("unknown PR01 organization")
        return self.data / "instances" / instance

    def training(self, instance):
        return self.prompts.public_episodes(self.root(instance))

    def refinement_history(self, instance, record):
        return json.loads(self.prompts.render_log([record]))

    def questions(self, instance):
        return jsonl(self.root(instance) / "public/test/questions.jsonl")

    def induction_messages(self, instance, trace_id=None):
        from experiments.four_systems.public_rules import public_rules
        return with_public_rules(self.prompts.induction_messages(self.root(instance), trace_id),
                                 public_rules(instance, for_skill_creation=True))

    def complete_rules(self, instance):
        return complete_rules(read(self.root(instance) / "private/policy.json"))

    def session(self, instance, question):
        return SuiteEpisode(self, instance, question)

    def prompt_sources(self):
        guide = Path(__file__).resolve().parents[2] / 'tasks/multi_select/supplier-review/source/prompts/pr01_history_scored_hidden_test_v3.txt'
        from experiments.four_systems import public_rules
        from multi_select import scenarios
        return super().prompt_sources() + [guide, Path(public_rules.__file__).with_name("systems.md"), Path(scenarios.__file__)]

    def runtime_sources(self):
        from parallel_review_env import suite
        return super().runtime_sources() + [Path(suite.__file__), Path(__file__)]


class SuiteEpisode(PR01Episode):
    def __init__(self, adapter, instance, question):
        self.adapter, self.question, self.instance = adapter, question, instance
        root = adapter.root(instance)
        self.data_root = root
        self.env = PolicySession(read(root / "private/cases" / (question["id"] + ".json")), read(root / "private/policy.json"), budget=12)
        if self.env.initial()["application"] != question["initial"]["application"]:
            raise ValueError("question application does not match the native backend case")
        self.done = False

    def messages(self, kind, context):
        from multi_select.scenarios import supplier_task
        from .execution_reference import with_reference

        user = with_reference(supplier_task(self.question["initial"]), kind, context)
        messages = with_public_rules([{"role": "system", "content": self.adapter.prompts.TEST_SYSTEM},
                                      {"role": "user", "content": user}], self.adapter.public_rules(self.instance))
        assert self.adapter.feedback_mode == 'hidden'
        guide = Path(__file__).resolve().parents[2] / 'tasks/multi_select/supplier-review/source/prompts/pr01_history_scored_hidden_test_v3.txt'
        messages[0]['content'] = messages[0]['content'].rstrip('\n') + '\n\n' + guide.read_text(encoding='utf-8').strip() + '\n'
        return messages

    def step(self, final, usable=True):
        event = super().step(final, usable=usable)
        assert self.adapter.feedback_mode == 'hidden'
        assert not {'reward', 'cumulative_reward', 'max_points', 'progress', 'task_success'} & set(event['observation'])
        return event

    def grade(self):
        result = self.env.evaluation()
        return {"success": result["task_success"], "process_points": result["points"], "max_process_points": result["max_points"],
            "process_rate": result["points"] / result["max_points"], "termination_reason": result["termination_reason"],
            "environment_result": result, **{k:result[k] for k in ["report_partial_score", "correct_reported_items", "extra_reported_items", "required_report_items", "report_score_version"]}}
