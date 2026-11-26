"""Local evaluation/induction adapter; this file does not call a model."""
from pathlib import Path
import hashlib
import json
from skill_experiments.induction_prompts import induction_system
from .core import COMMON_INSTRUCTIONS, Episode, public_tools, workshop_rules
from .instances import load_mechanism
from .history_protocol import report_history


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def workshop_induction(history, *, single):
    public = ("Infer processing dependencies and product acceptance conditions. Preserve required inputs, "
              "independent operations and the goal scope. Do not invent unobserved model reasoning.")
    system = induction_system(public, single=single, citation="Cite observed steps without copying work-order IDs.")
    return [{"role": "system", "content": system},
            {"role": "user", "content": history}]


class SuiteAdapter:
    name = 'w01_twelve_instance_suite'
    prompt_profile = 'grouped_report_v10'
    record_mode = 'combined'
    trace_prompt_dir = Path(__file__).resolve().parent / 'prompts/trace2skill_v1'

    def __init__(self, data=None):
        if data is None:
            raise ValueError('Pass an explicit matching dataset directory; code contains no trajectories.')
        self.data = Path(data)

    def instances(self):
        return [x['instance'] for x in read(self.data / 'public/INDEX.json')]

    def training(self, instance):
        directory = self.data / 'public/instances' / instance
        content = (directory / 'TRAINING20.jsonl').read_bytes()
        contract = read(directory / 'TRAINING_CONTRACT.json')
        assert hashlib.sha256(content).hexdigest() == contract['trajectory_sha256']
        rows = [json.loads(x) for x in content.splitlines() if x.strip()]
        assert len(rows) == 20 and sum(self.success(r) for r in rows) == 10
        return [report_history(row) for row in rows]

    @staticmethod
    def training_id(row): return row['id']

    @staticmethod
    def success(row):
        value = row['terminal']['task_success']
        if type(value) is not bool:
            raise ValueError('Training task_success must be an explicit boolean')
        return value

    def public_interface(self):
        shared = read(self.data / 'public/TRAINING_SHARED.json')
        if 'tool_schemas' in shared:
            names = [schema['function']['name'] for schema in shared['tool_schemas']]
            shared = {'tools': public_tools(names), 'common_instructions': COMMON_INSTRUCTIONS}
        return shared

    def public_rules(self, instance):
        return workshop_rules()

    def render(self, rows):
        return json.dumps({'shared': self.public_interface(), 'trajectories': rows},
                          ensure_ascii=False, separators=(',', ':'))

    def experiences(self, instance): return self.render(self.training(instance))

    def prompt_sources(self):
        return sorted(self.trace_prompt_dir.iterdir())

    def trace_text(self, name):
        return (self.trace_prompt_dir / name).read_text(encoding='utf-8')

    def analysis_messages(self, row):
        mode = 'success' if self.success(row) else 'error'
        return [{'role': 'system', 'content': self.trace_text(mode + '_analysis_system.txt')},
                {'role': 'user', 'content': self.trace_text(mode + '_analysis_user.txt').replace(
                    '{agent_log}', self.render([row]))}]

    def seed(self):
        return self.trace_text('initial_SKILL.md')

    def evolution_system(self, stage):
        return self.trace_text(stage + '_system.txt')

    def induction_messages(self, instance, trace_id=None):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [r for r in rows if r['id'] == trace_id]
            if len(rows) != 1: raise ValueError('Unknown training record')
        from skill_experiments.public_rules import with_public_rules
        return with_public_rules(workshop_induction(self.render(rows), single=trace_id is not None),
                                 self.public_rules(instance))

    def questions(self, instance):
        return read(self.data / 'evaluation' / instance / 'QUESTIONS_12.json')

    def session(self, instance, question):
        config = load_mechanism(instance)
        if read(self.data / 'private' / instance / 'MECHANISM.json') != config:
            raise ValueError('Dataset mechanism differs from the current environment; do not mix old W12 data.')
        task = next(t for t in read(self.data / 'private' / instance / 'TEST_TASKS.json') if t['id'] == question['id'])
        return Episode(config, task)
