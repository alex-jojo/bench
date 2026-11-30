"""Protocol tests with temporary OFFLINE_ONLY fixtures; no model calls."""
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from email_classification_env import MailDataset, OneStepEmailEnvironment, classify, instance_names, score
from email_classification_env.io_utils import write_json
from email_classification_env.session import EmailEnvironment


class SharedMailTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=os.environ.get('MAIL_ENV_TEST_TMPDIR'))
        self.base = Path(self.temp.name)
        self.suite = self.base / 'OFFLINE_ONLY_suite'
        for number in range(1, 13):
            root = self.suite / 'instances' / f'M{number:02d}'
            self.write_instance(root, number)
        self.episode = self.base / 'OFFLINE_ONLY_episode'
        self.mail = MailDataset(self.suite, instance='M01').messages('T01')[0]
        write_json(self.episode / 'public/mailbox.json', {'messages': [self.mail]})
        write_json(self.episode / 'designer/answer_key.json', {'expected_priorities': {'T01': 'P1'}})

    def tearDown(self):
        self.temp.cleanup()

    @staticmethod
    def write_instance(root, number):
        rows = [{'id': f'T{i:02d}', 'initial_observation': {'email': {
            'id': f'T{i:02d}', 'body': 'OFFLINE_ONLY protocol fixture',
            'subject': 'OFFLINE_ONLY', 'from': 'fixture@example.invalid'}}} for i in (1, 2)]
        public = root / 'test30/public/questions.jsonl'
        public.parent.mkdir(parents=True)
        public.write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
        write_json(root / 'test30/author/answer_key.json', {'answers': [
            {'id': row['id'], 'correct_label': f'P{number % 4}'} for row in rows]})
        write_json(root / 'author/policy.json', {'rules': [], 'default': f'P{number % 4}'})

    def cli(self, *args, input=None):
        env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONDONTWRITEBYTECODE='1')
        return subprocess.run([sys.executable, '-B', '-m', 'email_classification_env', *map(str, args)],
            cwd=Path(__file__).resolve().parents[5], input=input, text=True, encoding='utf-8',
            capture_output=True, env=env)

    def test_single_and_twelve_use_the_same_environment(self):
        self.assertEqual(instance_names(self.suite), [f'M{i:02d}' for i in range(1, 13)])
        single = OneStepEmailEnvironment(self.episode)
        for number in range(1, 13):
            env = OneStepEmailEnvironment(self.suite, instance=f'M{number:02d}', case='T01')
            self.assertEqual(type(single), type(env))
            self.assertEqual(single.observation(), env.observation())
            result = env.call('submit_priority', {'email_id': 'T01', 'priority': 'P1'})
            self.assertEqual(result, {'recorded': True, 'email_id': 'T01', 'submitted_count': 1, 'terminal': True})
            self.assertEqual(env.save()['correct'], int(number % 4 == 1))

    def test_instance_and_split_paths_resolve_without_materializing_episodes(self):
        source = self.suite / 'instances/M02'
        original_files = sorted(p.relative_to(self.base) for p in self.base.rglob('*'))
        a = OneStepEmailEnvironment(source, case='T02')
        b = OneStepEmailEnvironment(source / 'test30', case='T02')
        self.assertEqual(a.observation(), b.observation())
        self.assertEqual(MailDataset(source).policy(), MailDataset(source / 'test30').policy())
        self.assertEqual(sorted(p.relative_to(self.base) for p in self.base.rglob('*')), original_files)

    def test_explicit_instance_and_case_are_required_when_ambiguous(self):
        for kwargs in ({}, {'instance': 'M00'}, {'instance': '../M01'}, {'instance': 'M01'},
                       {'instance': 'M01', 'case': 'UNKNOWN'}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                OneStepEmailEnvironment(self.suite, **kwargs)

    def test_public_loading_never_reads_author_files(self):
        original = Path.read_text
        def guarded(path, *args, **kwargs):
            if 'author' in path.parts or 'designer' in path.parts:
                raise AssertionError('private file was read')
            return original(path, *args, **kwargs)
        with patch.object(Path, 'read_text', guarded):
            self.assertEqual(len(instance_names(self.suite)), 12)
            self.assertEqual(MailDataset(self.suite, instance='M01').messages('T01'), [self.mail])

    def test_wrong_submission_is_kept_without_correctness_feedback(self):
        env = OneStepEmailEnvironment(self.episode)
        result = env.call('submit_priority', {'email_id': 'T01', 'priority': 'P3', 'reason': 'OFFLINE_ONLY'})
        self.assertNotIn('reference_priority', result)
        self.assertNotIn('correct', result)
        self.assertEqual(env.save()['correct'], 0)
        self.assertEqual(env.predictions['T01']['priority'], 'P3')
        self.assertTrue(env.call('submit_priority', {'email_id': 'T01', 'priority': 'P1'})['terminal'])
        self.assertEqual(env.calls, 1)

    def test_invalid_actions_end_the_one_step_episode(self):
        for name, args in [('read_email', {'email_id': 'T01'}), ('submit_priority', {}),
                           ('submit_priority', {'email_id': 'T02', 'priority': 'P1'}),
                           ('submit_priority', {'email_id': 'T01', 'priority': 'P9'}),
                           ('submit_priority', {'email_id': 'T01', 'priority': 'P1', 'reason': 3})]:
            with self.subTest(name=name, args=args):
                env = OneStepEmailEnvironment(self.episode)
                self.assertIn('error', env.call(name, args))
                self.assertTrue(env.closed)
                self.assertEqual(env.save()['submitted'], 0)

    def test_observation_copy_and_session_isolation(self):
        a = OneStepEmailEnvironment(self.episode)
        observation = a.observation()
        observation['email']['body'] = 'changed'
        self.assertEqual(a.observation()['email']['body'], self.mail['body'])
        a.call('submit_priority', {'email_id': 'T01', 'priority': 'P1'})
        b = OneStepEmailEnvironment(self.episode)
        self.assertFalse(b.closed)
        self.assertEqual(b.predictions, {})

    def test_batch_interface_and_optional_label_feedback_are_preserved(self):
        env = EmailEnvironment(self.episode, feedback='label_after_submit')
        self.assertEqual(env.call('submit_priority', {'email_id': 'T01', 'priority': 'P0'})['reference_priority'], 'P1')
        self.assertFalse(env.closed)
        env.call('finish', {})
        self.assertTrue(env.closed)

    def test_scoring_missing_wrong_and_rejected_duplicate(self):
        expected = {'a': 'P0', 'b': 'P1', 'c': 'P2', 'd': 'P3'}
        report = score({'items': [{'email_id': 'a', 'priority': 'P0'}, {'email_id': 'b', 'priority': 'P3'}]}, expected)
        self.assertEqual((report['correct'], report['missing'], report['accuracy']), (1, 2, .25))
        with self.assertRaises(ValueError):
            score({'items': [{'email_id': 'a', 'priority': 'P0'}] * 2}, expected)

    def test_ordered_rules_remain_data_driven(self):
        policy = {'rules': [{'label': 'P0', 'any_of': ['abc']},
                            {'label': 'P1', 'any_of': ['ab', 'd']},
                            {'label': 'P2', 'any_of': ['a', 'b']}], 'default': 'P3'}
        for a, b, c, d, e, f in itertools.product((0, 1), repeat=6):
            expected = 'P0' if a and b and c else 'P1' if a and b or d else 'P2' if a or b else 'P3'
            self.assertEqual(classify(dict(zip('abcdef', (a,b,c,d,e,f))), policy), expected)
        self.assertEqual(classify(dict.fromkeys('abcdef', 0), MailDataset(self.suite, instance='M02').policy()), 'P2')

    def test_cli_twelve_instances_and_single_submission(self):
        result = self.cli('--data', self.suite, 'instances')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(json.loads(result.stdout)['instances']), 12)
        request = json.dumps({'tool': 'submit_priority', 'arguments': {'email_id': 'T01', 'priority': 'P2'}})
        result = self.cli('--data', self.suite, '--instance', 'M02', '--case', 'T01', 'serve', input=request+'\n'+request+'\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]['observation']['email']['id'], 'T01')
        self.assertNotIn('correct', rows[1])

    def test_cli_invalid_or_missing_input_and_log_directory(self):
        for value in ('not-json\n', ''):
            result = self.cli('--data', self.episode, 'serve', input=value)
            self.assertEqual(result.returncode, 2, result.stderr)
        out = self.base / 'run'
        env = OneStepEmailEnvironment(self.episode, out)
        env.call('submit_priority', {'email_id': 'T01', 'priority': 'P1'})
        self.assertEqual(json.loads((out / 'report.json').read_text())['correct'], 1)
        with self.assertRaises(ValueError):
            OneStepEmailEnvironment(self.episode, out)

    def test_environment_import_has_no_model_dependencies(self):
        code = "import sys, email_classification_env; assert not any(x in sys.modules for x in ('torch','transformers','react_qwen','email_classification_env.react_qwen','one_step_mail'))"
        result = subprocess.run([sys.executable, '-B', '-c', code], cwd=Path(__file__).resolve().parents[5], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_core_episode_preserves_public_observation_and_correctness_feedback(self):
        root = self.suite / "instances/M01/test12"
        initial = {"task": "Classify once", "email": self.mail, "email_count": 1,
                   "feedback_mode": "classification_correctness_only_v1", "terminal": False}
        (root / "public").mkdir(parents=True)
        (root / "public/questions.jsonl").write_text(json.dumps({"id": "T01", "initial_observation": initial}))
        write_json(root / "author/answer_key.json", {"answers": [{"id": "T01", "correct_label": "P1"}]})
        for priority in ("P0", "P1"):
            env = OneStepEmailEnvironment(self.suite, instance="M01", case="T01")
            self.assertEqual(env.observation(), initial)
            result = env.call("submit_priority", {"email_id": "T01", "priority": priority})
            self.assertEqual(result["label_correct"], priority == "P1")
            self.assertEqual(result["task_success"], result["label_correct"])
            self.assertTrue(result["terminal"])
            self.assertFalse({"correct_label", "reference_priority"} & result.keys())


if __name__ == '__main__':
    unittest.main()
