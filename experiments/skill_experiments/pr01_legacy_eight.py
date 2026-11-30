"""Run the original eight-check single-organization PR task with its own backend."""
from pathlib import Path

from .adapters import PR01Adapter, PR01Episode, read
from pr01_xy_english.runtime.parallel_review_env import catalog, core, review_prompts, run_qwen


class EightCheckEpisode(PR01Episode):
    def __init__(self, adapter, question):
        self.adapter, self.question = adapter, question
        case = read(adapter.data / "private/cases" / (question["id"] + ".json"))
        self.env = core.Session(case, budget=self.max_calls)
        self.done = False


class EightCheckAdapter(PR01Adapter):
    name = "pr01_legacy_eight"

    def __init__(self, data, prompt_dir=None):
        self.data, self.prompts = Path(data), review_prompts
        self.prompt_dir = Path(prompt_dir) if prompt_dir else review_prompts.PROMPTS
        self.prompt_profile = self.prompt_dir.name + "_eight_checks_english"

    def complete_rules(self, instance):
        return run_qwen.POLICY.split("\n", 1)[1]

    def induction_messages(self, instance, trace_id=None):
        return self.prompts.induction_messages(self.data, trace_id)

    def prompt_sources(self):
        return [Path(self.prompts.__file__), *self.prompt_dir.glob("*.txt")]

    def session(self, instance, question):
        return EightCheckEpisode(self, question)

    def runtime_sources(self):
        return [Path(module.__file__) for module in (core, catalog, run_qwen)] + [Path(__file__)]
