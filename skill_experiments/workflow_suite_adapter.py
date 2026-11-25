"""Public histories and the execution backend paired with the English workflow suite."""
import json
from pathlib import Path

from workshop_suite12_gpu6_20261109_v1.runtime import suite_adapter, workshop
from workflow_dependency_env import adapter as workflow


class WorkflowAdapter(suite_adapter.SuiteAdapter):
    name = "workflow_dependency"
    prompt_dir = Path(__file__).resolve().parents[1] / "workflow_dependency_env/prompts/trace2skill_v1"

    def induction_messages(self, instance, trace_id=None):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [row for row in rows if self.training_id(row) == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown training record")
        return workflow.workshop_induction(self.render(rows), single=trace_id is not None)

    def seed(self):
        return (self.prompt_dir / "initial_SKILL.md").read_text(encoding="utf-8")

    def refinement_history(self, instance, record):
        return json.loads(self.render([record]))

    def prompt_sources(self):
        return [self.prompt_dir / "initial_SKILL.md"]

    def runtime_sources(self):
        return [Path(__file__), Path(suite_adapter.__file__), Path(workshop.__file__),
                Path(workflow.__file__)]
