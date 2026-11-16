"""Twelve PR01 organizations, original prompt interface and isolated policies."""
from pathlib import Path

from .adapters import PR01Adapter, PR01Episode, read, jsonl
from parallel_review_env.suite import PolicySession, complete_rules


class PR01SuiteAdapter(PR01Adapter):
    name = "pr01_suite"

    def __init__(self, data, prompt_dir=None):
        super().__init__(data, prompt_dir)
        self.prompt_profile += "_clear_json_10x10"
        self.feedback_mode = read(self.data / "FEEDBACK_MODE.json")["mode"]
        assert self.feedback_mode == "hidden", "This experiment never exposes live reward"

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
        from .interaction_records import interaction_experiences
        return interaction_experiences(self.training(instance))

    def complete_rules(self, instance):
        return complete_rules(read(self.root(instance) / "private/policy.json"))

    def session(self, instance, question):
        return SuiteEpisode(self, instance, question)

    def prompt_sources(self):
        guide = Path(__file__).resolve().parents[1] / 'parallel_review_env/prompts/pr01_history_scored_hidden_test_v3.txt'
        return super().prompt_sources() + [guide]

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

    def messages(self, kind, context):
        messages = super().messages(kind, context)
        if self.adapter.feedback_mode == 'visible':
            replacements = {
                "Test feedback does not reveal process reward or correctness.":
                    "Test feedback reveals the current step's process reward; terminal correctness remains hidden.",
                "At test time, process rewards, the required-check count, the applicable set, and terminal correctness are hidden. Do not plan to discover applicability from live test rewards.":
                    "At test time, every tool response exposes reward using the same definition as training. The required-check count, applicable set, and terminal correctness remain hidden."
            }
            for before, after in replacements.items():
                assert messages[0]['content'].count(before) == 1
                messages[0]['content'] = messages[0]['content'].replace(before, after)
        assert self.adapter.feedback_mode == 'hidden'
        guide = Path(__file__).resolve().parents[1] / 'parallel_review_env/prompts/pr01_history_scored_hidden_test_v3.txt'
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
