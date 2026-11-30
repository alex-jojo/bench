"""Shared environment adapter; skill-extraction methods stay outside this module."""
from copy import deepcopy
import json
from pathlib import Path

from state_transition_protocol import prediction_question

from . import puzzle_prompts
from .dataset import PuzzleDataset, instance_names
from .scoring import grade_submission
from .session import PredictionSession


class PuzzleAdapter:
    name = 'puzzle'

    def __init__(self, data):
        self.data = Path(data)

    def instances(self):
        return instance_names(self.data)

    def root(self, instance):
        return PuzzleDataset(self.data, instance=instance).root

    def pack(self, instance):
        return PuzzleDataset(self.data, instance=instance).training()

    def training(self, instance):
        return [{'id': trace['id'], 'instance_id': instance, 'trace': trace}
                for trace in sorted(self.pack(instance)['trajectories'], key=lambda row: row['id'])]

    def training_id(self, row):
        return row['id']

    def success(self, row):
        reward = row['trace']['terminal_reward']
        if type(reward) is not int or reward not in (0, 1):
            raise ValueError('invalid recorded terminal reward')
        return reward == 1

    def questions(self, instance):
        return PuzzleDataset(self.data, instance=instance).questions()

    def induction_messages(self, instance, trace_id=None):
        return puzzle_prompts.induction_messages(self.root(instance), trace_id)

    def experiences(self, instance):
        return puzzle_prompts.render_log(self.pack(instance), include_context=False)

    def complete_rules(self, instance):
        return json.dumps(puzzle_prompts.rule_context(self.root(instance)), indent=2)

    def session(self, instance, question):
        return PuzzleEpisode(self, instance, question)

    def runtime_sources(self):
        root = Path(__file__).parent
        return [root.parent / 'tasks/state_prediction/state_transition_protocol.py'] + [root / name for name in ('__init__.py', 'adapter.py', 'core.py', 'dataset.py',
            'instances.py', 'puzzle_prompts.py', 'scoring.py', 'session.py')] + sorted((root / 'configs').glob('*.json'))


class PuzzleEpisode:
    max_calls = 1

    def __init__(self, adapter, instance, question):
        self.adapter, self.instance = adapter, instance
        self.question = prediction_question(deepcopy(question), "button")
        initial = PredictionSession.load(adapter.root(instance), question['id'])
        if initial.question != self.question:
            raise ValueError('question differs from frozen dataset')
        self.env, self.done, self.error = initial, False, None

    def messages(self, kind, context):
        return puzzle_prompts.messages_with_reference(
            self.adapter.root(self.instance), self.question["id"], kind, context)

    def step(self, final, usable=True):
        if self.done:
            raise RuntimeError('puzzle allows one independent submission')
        if usable:
            event = self.env.submit_text(final)
            self.error = event.get('error')
        else:
            self.error = 'incomplete or missing model submission'
            event = {'recorded': False, 'terminal': True, 'error': self.error}
        self.done = True
        return {'call': deepcopy(self.env.prediction), 'parse_error': self.error, 'observation': event}

    def grade(self):
        if not self.done:
            raise RuntimeError('cannot grade an unfinished puzzle question')
        return grade_submission(self.adapter.root(self.instance), self.question['id'], self.env.prediction)
