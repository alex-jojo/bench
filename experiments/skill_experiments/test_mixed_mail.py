"""OFFLINE_ONLY mixed mail records and real pinned Combined evolution."""
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from .adapters import create_adapter, read
from .mixed_mail_adapter import MixedMailAdapter
from .model import Settings, save
from .pipeline_test_support import OfflinePipeline as Pipeline
from .pipeline_test_support import (mail_fixture, jsonl, offline, response,
                                    temporary_directory, verified_upstream)
from .trace2skill import UpstreamTrace2Skill


def mixed_fixture(root, instances=("MX01", "MX02")):
    root = mail_fixture(root, instances=instances)
    for instance in instances:
        path = root / "instances" / instance / "training20/trajectories.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        for n, row in enumerate(rows):
            correct = n % 2 == 0
            row.update(source="synthetic_author_action_with_correctness_only_offline_replay",
                       model_calls=0, contains_native_thinking=False, task_success=correct)
            row["initial_observation"]["feedback_mode"] = "classification_correctness_only_v1"
            row["initial_observation"]["email"]["subject"] = "OFFLINE_ONLY_RAW_EMAIL_SENTINEL"
            row["steps"][0]["action"]["arguments"]["priority"] = "P1" if correct else "P2"
            row["steps"][0]["observation"].update(email_id=row["id"], label_correct=correct, task_success=correct)
        jsonl(path, rows)
        save(path.with_name("LABEL_CONTRACT.json"), {"schema": "mixed_correctness_only_synthetic_v1",
            "trajectory_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "successes": 10, "failures": 10,
            "public_feedback_version": "classification_correctness_only_v1", "source": "OFFLINE_ONLY fixture"})
    return root


class MixedMailChecks(unittest.TestCase):
    def setUp(self):
        self.temp = temporary_directory("mail-mixed-unit-")
        self.addCleanup(self.temp.cleanup)
        self.root = mixed_fixture(Path(self.temp.name) / "data")
        self.adapter = create_adapter("mail_mixed", self.root)

    def test_registration_and_success_error_routing(self):
        self.assertIsInstance(self.adapter, MixedMailAdapter)
        self.assertEqual(self.adapter.record_mode, "combined")
        for instance in self.adapter.instances():
            rows = self.adapter.training(instance)
            self.assertEqual(Counter(self.adapter.success(r) for r in rows), {True: 10, False: 10})
            for row in rows:
                kind = "success" if row["task_success"] else "error"
                messages = self.adapter.analysis_messages(row)
                self.assertEqual(messages[0]["content"], self.adapter.text(kind + "_analysis_system.txt"))
                self.assertIn(json.dumps(row, ensure_ascii=False), messages[1]["content"])
                self.assertNotRegex(messages[0]["content"], r'input\.xlsx|spreadsheet|openpyxl')

    def test_wrong_submission_excludes_only_submitted_label(self):
        wrong = next(r for r in self.adapter.training("MX01") if not r["task_success"])
        messages = self.adapter.analysis_messages(wrong)
        self.assertIn('"label_correct": false', messages[1]["content"])
        self.assertNotIn('"correct_label"', messages[1]["content"])
        self.assertIn('incorrect classification', messages[1]["content"])
        self.assertIn('False excludes only that label', messages[0]["content"])
        self.assertIn('false excludes it without revealing the correct class', self.adapter.experiences('MX01'))

    def test_learning_does_not_read_private_policy_or_test_answers(self):
        original = Path.read_bytes
        def guard(path):
            if 'author' in path.parts or 'private' in path.parts:
                raise AssertionError('Hidden policy or answer read during learning')
            return original(path)
        with patch.object(Path, 'read_bytes', guard):
            self.adapter.induction_messages('MX01')
            self.adapter.experiences('MX01')
            for row in self.adapter.training('MX01'):self.adapter.analysis_messages(row)
            self.adapter.session('MX01', self.adapter.questions('MX01')[0]).messages('none', '')

    def test_contract_hash_and_feedback_consistency(self):
        path = self.root / 'instances/MX01/training20/trajectories.jsonl'
        with path.open('a') as stream:stream.write('\n')
        with self.assertRaisesRegex(ValueError, 'contract'):self.adapter.training('MX01')
        row = self.adapter.training('MX02')[0]
        for change in ['missing', 'numeric', 'mismatch', 'corrected_label']:
            modified = deepcopy(row);observation = modified['steps'][0]['observation']
            if change == 'missing':observation.pop('label_correct')
            elif change == 'numeric':observation['label_correct'] = 1
            elif change == 'mismatch':observation['task_success'] = False
            else:observation['correct_label'] = 'P1'
            with self.assertRaises(ValueError):self.adapter.success(modified)

    def test_one_submission_returns_only_correctness_feedback(self):
        question = self.adapter.questions('MX01')[0]
        for priority, correct in [('P1', True), ('P2', False)]:
            episode = self.adapter.session('MX01', question)
            action = {'thought': 'OFFLINE_ONLY', 'action': {'name': 'submit_priority', 'arguments': {
                'email_id': question['id'], 'priority': priority, 'reason': 'OFFLINE_ONLY'}}}
            event = episode.step(json.dumps(action))
            self.assertTrue(episode.done)
            self.assertEqual(event['observation']['label_correct'], correct)
            self.assertEqual(event['observation']['task_success'], correct)
            self.assertFalse({'correct_label','reference_priority','expected'} & event['observation'].keys())
            self.assertEqual(episode.grade()['success'], correct)
        episode = self.adapter.session('MX01', question)
        self.assertNotIn('label_correct', episode.step('', usable=False)['observation'])

    def test_merge20_ignores_the_seed_runs_test_set(self):
        from .qwen_merge20 import evaluation_adapter
        from offline_skill_pyramid.mail import INSTANCES
        current = mail_fixture(Path(self.temp.name) / "current", instances=INSTANCES, questions=12)
        obsolete = {"environment": "mail_mixed", "instance": "MX01", "source_run": str(self.root / "archived_run")}
        config = {"environment": "mail_mixed", "data": str(current)}
        with patch("skill_experiments.qwen_merge20.load_config", return_value=config):
            for iid in ("MX01", "MX12"):
                adapter = evaluation_adapter({**obsolete, "instance": iid})
                self.assertEqual(adapter.data, current)
                self.assertEqual(len(adapter.questions(iid)), 12)
        with self.assertRaisesRegex(ValueError, "test12"):
            root = current / "instances/MX01"
            (root / "test12").rename(root / "test30")
            create_adapter("mail", current)

    def test_core_split_is_used_for_questions_and_grading(self):
        from email_classification_env import MailDataset, instance_names

        root = self.root / 'instances/MX01'
        self.assertTrue((root / 'test12/public/questions.jsonl').is_file())
        self.assertEqual(instance_names(self.root), ['MX01', 'MX02'])
        questions = self.adapter.questions('MX01')
        self.assertEqual(MailDataset(self.root, instance='MX01').messages(),
                         [row['initial_observation']['email'] for row in questions])
        question = questions[0]
        episode = self.adapter.session('MX01', question)
        event = episode.step(json.dumps({'thought': 'OFFLINE_ONLY', 'action': {
            'name': 'submit_priority', 'arguments': {'email_id': question['id'], 'priority': 'P1'}}}))
        self.assertTrue(event['observation']['label_correct'])
        self.assertEqual(episode.grade()['expected'], 'P1')

    def test_profile_freezes_both_analysis_branches_without_evidence_injection(self):
        names = {p.name for p in self.adapter.prompt_sources()}
        for name in ['success_analysis_system.txt','error_analysis_system.txt','error_analysis_user.txt',
                     'map_system.txt','merge_system.txt','translation_system.txt','verification_system.txt',
                     'shared_public_semantics.txt','profile_manifest.json']:self.assertIn(name, names)
        self.assertTrue(all(p.is_file() for p in self.adapter.prompt_sources()))
        self.assertFalse(hasattr(self.adapter, 'evolution_evidence'))
        for stage in ['map','merge','translation','verification']:self.assertTrue(self.adapter.evolution_system(stage).strip())


class MixedMailUpstreamIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.upstream, _ = verified_upstream(cls)

    def test_six_conditions_real_combined_evolver_and_raw_replay(self):
        with temporary_directory('mail-mixed-integration-') as temp:
            root = Path(temp);adapter = create_adapter('mail_mixed', mixed_fixture(root / 'data'))
            counts = Counter();settings = Settings(analysis_tokens=16384, verification_tokens=16384)
            def transport(payload, metadata):
                phase = metadata['phase']
                if metadata['condition'] == 'trace2skill':counts[phase.split('/')[0]] += 1
                if metadata['endpoint'] == 'test':
                    final = json.dumps({'thought': 'OFFLINE_ONLY', 'action': {'name': 'submit_priority',
                        'arguments': {'email_id': metadata['case'], 'priority': 'P1', 'reason': 'OFFLINE_ONLY'}}})
                elif phase.startswith('analysis/'):
                    ident = phase.split('/')[1]
                    row = next(r for r in adapter.training(metadata['instance']) if r['id'] == ident)
                    good = adapter.success(row)
                    self.assertEqual(payload['max_tokens'], 16384)
                    original = adapter.analysis_messages(row)
                    self.assertEqual(payload['messages'][1:], original[1:])
                    self.assertIn(original[0]['content'], payload['messages'][0]['content'])
                    self.assertIn('Write every output field in English', payload['messages'][0]['content'])
                    counts['success_analysis' if good else 'error_analysis'] += 1
                    title = 'Success Memory' if good else 'Failure Memory'
                    final = f'# {title} Item 1\n\n## Title\nOFFLINE_ONLY\n\n## Description\nFixture only\n\n## Content\nA recorded classification observation.\n'
                elif phase.startswith('induction/'):final = '# OFFLINE_ONLY generated skill\n'
                else:
                    user = payload['messages'][-1]['content']
                    self.assertNotIn('OFFLINE_ONLY_RAW_EMAIL_SENTINEL', user)
                    self.assertNotIn('public_evidence', user)
                    if phase == 'map':
                        is_error = '### Error Record:' in user
                        self.assertTrue(is_error or '### Success Record:' in user)
                        counts['error_map' if is_error else 'success_map'] += 1
                    edits = [{'file':'SKILL.md','op':'append_to_section','target_section':'## Learning objective',
                              'content':'OFFLINE_ONLY [guide](guide.md).'},
                             {'file':'guide.md','op':'create','content':'# OFFLINE_ONLY guide\n'}]
                    if phase == 'translation':edits = json.loads(re.findall(r'```json\s*\n(.*?)\n```', user, re.S)[-1])
                    final = '```json\n' + json.dumps({'reasoning':'OFFLINE_ONLY','edits':edits,'changelog_entries':['OFFLINE_ONLY']}) + '\n```'
                return response(final, payload['max_tokens'])
            pipeline = Pipeline(adapter, root / 'run', settings, lambda _:17, transport,
                                trace_extractor=UpstreamTrace2Skill(self.upstream))
            with offline():results = pipeline.run()
            self.assertEqual(len(results), 2)
            for instance, conditions in results.items():
                self.assertEqual(len(conditions), 6)
                self.assertTrue(all(m['status']=='complete' and m['correct']==3 for m in conditions.values()))
                folder = pipeline.out / 'conditions/trace2skill/instances' / instance / 'trace2skill'
                records = read(folder / 'parsed_records.json')
                self.assertEqual(Counter(r['record_source'] for r in records), {'error':10,'success':10})
                self.assertTrue(all(set(r)=={'record_source','instance_id','source_file','items'} for r in records))
                self.assertTrue((folder/'skill/guide.md').is_file())
            self.assertEqual({k:counts[k] for k in ['success_analysis','error_analysis','success_map','error_map','merge','translation']},
                {'success_analysis':20,'error_analysis':20,'success_map':20,'error_map':20,'merge':10,'translation':2})
            self.assertTrue(read(pipeline.out/'AUDIT.json')['passed'])
            self.assertEqual(read(pipeline.out/'COMPLETE.json')['actual_model_calls'], 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
