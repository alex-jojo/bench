"""Puzzle adapter regression/isolation checks; all generation is mocked."""
from collections import Counter
import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from .adapters import create_adapter, read
from .model import Settings
from .pipeline_test_support import OfflinePipeline as Pipeline
from .trace2skill import UpstreamTrace2Skill
from .pipeline_test_support import (puzzle_fixture, response, temporary_directory, verified_upstream,
                                    optional_directory, offline)
from state_prediction_env import puzzle_prompts

class PuzzleChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = temporary_directory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.base = Path(cls.temp.name)
        cls.data = puzzle_fixture(cls.base / 'OFFLINE_ONLY_data', [f'P{i:02d}' for i in range(1, 13)])

    def setUp(self):
        guard = offline()
        guard.__enter__()
        self.addCleanup(guard.__exit__, None, None, None)

    def test_all_twelve_instances_and_exact_public_records(self):
        adapter = create_adapter('puzzle', self.data)
        self.assertEqual(adapter.instances(), [f'P{i:02d}' for i in range(1, 13)])
        for instance in adapter.instances():
            records = adapter.training(instance)
            self.assertEqual(Counter(adapter.success(row) for row in records), {True: 10, False: 10})
            self.assertEqual(len(adapter.questions(instance)), 12)
            original = read(self.data / instance / 'public/training/learner_pack.json')
            self.assertEqual([row['trace'] for row in records], sorted(original['trajectories'], key=lambda row: row['id']))
            expected = puzzle_prompts.INDUCTION_SYSTEM.replace(puzzle_prompts.PUBLIC_RULES, adapter.public_rules(instance), 1)
            self.assertEqual(adapter.induction_messages(instance)[0]['content'], expected)
            self.assertEqual(json.loads(adapter.induction_messages(instance)[1]['content'])['trajectories'], original['trajectories'])
            for row in records:
                analysis = adapter.analysis_messages(row)
                self.assertIn(puzzle_prompts.RULE_OBJECTIVE, analysis[0]['content'])
                self.assertIn(row['id'], analysis[1]['content'])
                self.assertNotRegex(analysis[0]['content'], r'spreadsheet|openpyxl|recalc\.py')

    def test_author_files_not_read_until_given_rules_or_grading(self):
        adapter = create_adapter('puzzle', self.data)
        original_read = Path.read_bytes
        original_text = Path.read_text
        touched = []
        def guarded(path):
            if 'private' in path.parts:
                touched.append(str(path))
                raise AssertionError('author file read before grading')
            return original_read(path)
        def guarded_text(path, *args, **kwargs):
            if 'private' in path.parts:
                touched.append(str(path))
                raise AssertionError('author file read before grading')
            return original_text(path, *args, **kwargs)
        with patch.object(Path, 'read_bytes', guarded), patch.object(Path, 'read_text', guarded_text):
            adapter.induction_messages('P01')
            adapter.experiences('P01')
            for row in adapter.training('P01'):
                adapter.analysis_messages(row)
            episode = adapter.session('P01', adapter.questions('P01')[0])
            for kind, context in [('none', ''), ('experiences', 'observed'), ('skill', 'learned')]:
                episode.messages(kind, context)
            episode.step('{"next_state":"000000000"}')
        self.assertEqual(touched, [])
        rules = json.loads(adapter.complete_rules('P01'))
        self.assertEqual(set(rules), {'g1', 'g2', 'g3'})
        system, user = episode.messages('rules', adapter.complete_rules('P01'))
        self.assertEqual(json.loads(user['content'])['rules'], rules)
        self.assertIn('rules[glyph]', system['content'])
        episode.grade()

    def test_single_submission_strict_parser_and_no_feedback(self):
        adapter = create_adapter('puzzle', self.data)
        q = adapter.questions('P03')[0]
        episode = adapter.session('P03', q)
        with self.assertRaises(RuntimeError):
            episode.grade()
        event = episode.step('{"next_state":"000000000"}')
        self.assertEqual(event['observation'], {'recorded': True, 'terminal': True})
        with self.assertRaises(RuntimeError):
            episode.step('{"next_state":"000000000"}')
        bad = adapter.session('P03', q)
        self.assertIsNotNone(bad.step('```json\n{"next_state":"000000000"}\n```')['parse_error'])
        missing = adapter.session('P03', q)
        self.assertIsNotNone(missing.step('', usable=False)['parse_error'])
        self.assertFalse(missing.grade()['success'])

    def test_six_conditions_real_upstream_mixed_records_and_raw_replay(self):
        source, upstream = verified_upstream(self)
        adapter = create_adapter('puzzle', self.data)
        phases = Counter()
        answers = read(self.data / 'P01/private/answers.json')
        def transport(payload, metadata):
            phase = metadata['phase']
            if metadata['condition'] == 'trace2skill':
                phases[phase.split('/')[0]] += 1
            if metadata['endpoint'] == 'test':
                text = json.dumps({'next_state': answers[metadata['case']]['next_state']})
            elif phase.startswith('analysis/'):
                row = next(row for row in adapter.training('P01') if row['id'] == phase.split('/')[1])
                title = 'Success Memory' if adapter.success(row) else 'Failure Memory'
                text = f'# {title} Item 1\n\n## Title\nObserved transition\n\n## Description\nOffline fixture.\n\n## Content\nPreserve before/action/after observations.\n'
                if not adapter.success(row):
                    text = '# Failure Memory Items\n\n## Title: Observed transition\n\n## Description\nOffline fixture.\n\n## Content\nPreserve before/action/after observations.\n'
            elif phase.startswith('induction/'):
                text = '# Literal offline skill\r\n  Keep all bytes.\r\n'
            else:
                edits = [{'file': 'SKILL.md', 'op': 'append_to_section', 'target_section': '## Learning objective',
                          'content': 'Offline fixture [evidence](references/observations.md).'},
                         {'file': 'references/observations.md', 'op': 'create', 'content': '# Offline transition evidence\n'}]
                if phase == 'translation':
                    edits = json.loads(re.findall(r'```json\s*\n(.*?)\n```', payload['messages'][1]['content'], re.DOTALL)[-1])
                text = '```json\n' + json.dumps({'reasoning': 'offline fixture', 'edits': edits, 'changelog_entries': ['offline fixture']}) + '\n```'
            return response(text, payload['max_tokens'])
        with temporary_directory() as base:
            pipeline = Pipeline(adapter, Path(base) / 'run', Settings(), lambda messages: 17, transport,
                                instances=['P01'], trace_extractor=UpstreamTrace2Skill(source))
            with offline():
                results = pipeline.run()
            self.assertEqual(len(results['P01']), 6)
            for metrics in results['P01'].values():
                self.assertEqual(metrics['correct'], 12)
                self.assertEqual({k: v['total'] for k, v in metrics['transition_groups'].items()},
                                 dict(Counter(a['diagnostics']['transition'] for a in answers.values())))
            self.assertEqual({key: phases[key] for key in ['analysis', 'map', 'merge', 'translation']},
                             {'analysis': 20, 'map': 20, 'merge': 5, 'translation': 1})
            self.assertTrue(read(pipeline.out / 'AUDIT.json')['passed'])
            skills = pipeline.out / 'conditions/qwen_twenty/instances/P01/individual_skills'
            self.assertEqual(len(list(skills.glob('*.md'))), 20)
            self.assertTrue((pipeline.out / 'conditions/trace2skill/instances/P01/trace2skill/skill/references/observations.md').is_file())
            reports = pipeline.out / 'conditions/trace2skill/instances/P01/trace2skill/analysis'
            audits = [read(path) for path in reports.glob('*.parse.json')]
            self.assertEqual(Counter(row['mode'] for row in audits), {'upstream_success': 10, 'grouped_compatible': 10})
            self.assertEqual(len(list(reports.glob('*.normalized.md'))), 10)

    def test_old_prompt_profile_remains_available_explicitly(self):
        original = optional_directory(self, 'PIPELINE_LEGACY_PUZZLE_PROMPTS')
        adapter = create_adapter('puzzle', self.data, original)
        row = next(row for row in adapter.training('P01') if not adapter.success(row))
        self.assertEqual(adapter.analysis_messages(row)[0]['content'], (original / 'error_analysis_system.txt').read_text(encoding='utf-8'))
        self.assertEqual(adapter.prompt_profile, 'english_transition_v2_repaired12_shared_pipeline')
        current = create_adapter('puzzle', self.data)
        self.assertEqual(current.prompt_profile, 'english_transition_v3_format_repaired12_shared_pipeline')


if __name__ == '__main__':
    unittest.main(verbosity=2)
