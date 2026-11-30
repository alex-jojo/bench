"""Adapt public component installation histories to the dependency skill runners."""
from pathlib import Path

from workflow_dependency_env.adapter import SuiteAdapter


class ComponentAdapter(SuiteAdapter):
    analysis_prompts = Path(__file__).parent / "prompts" / "trace2skill_v1"
    system_templates = {"success_analysis_system.txt", "error_analysis_system.txt"}

    def __init__(self, family):
        self.inputs = family
        self.skill_schema = family.skill_schema

    def public_rules(self, iid):
        return self.inputs.public_rules(iid)

    def public_interface(self):
        return self.inputs.instructions

    def training(self, iid):
        return self.inputs.training(iid)

    def induction_messages(self, iid, trace_id=None):
        return self.inputs.induction_messages(iid, trace_id)

    @staticmethod
    def success(row):
        return row["outcome"]["task_success"]

    def trace_text(self, name):
        if name in self.system_templates:
            return (self.analysis_prompts / name).read_text(encoding="utf-8")
        return super().trace_text(name)

    def prompt_sources(self):
        return [self.analysis_prompts / path.name if path.name in self.system_templates else path
                for path in super().prompt_sources()]

    def seed(self):
        return super().seed().replace("workflow-dependency", "component-upgrade").replace(
            "Workflow dependency skill", "Component upgrade skill")
