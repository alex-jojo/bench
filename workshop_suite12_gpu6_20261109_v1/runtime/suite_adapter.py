"""Run the rules supplied with the versioned workshop dataset."""
from pathlib import Path
from workflow_dependency_env.adapter import SuiteAdapter as WorkshopAdapter, read
from workflow_dependency_env.core import Episode


class SuiteAdapter(WorkshopAdapter):
    def __init__(self, data=None):
        super().__init__(data if data is not None else Path(__file__).resolve().parent.parent)

    def session(self, instance, question):
        config = read(self.data / 'private' / instance / 'MECHANISM.json')
        task = next(t for t in read(self.data / 'private' / instance / 'TEST_TASKS.json') if t['id'] == question['id'])
        return Episode(config, task)
