"""Check event-library packaging with the actual Python replay and a scripted author."""
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

from ..event_library import read
from ..llm_replay.synthesize_event_l2 import run_instance as direct_replay
from ..llm_replay.test_replay import Model
from .bucket_skills import build_tasks
from .effect_buckets import group
from .public_steps import extract_steps
from .synthesize_event_l2 import EVENT_PROTOCOL, run_instance


class PythonEventLibraryTests(unittest.TestCase):
    def test_public_library_selects_complete_priority_aware_candidate_and_resumes(self):
        steps = []
        for case, reward in [('ordinary', 0), ('fragile', 1)]:
            steps.extend(extract_steps('multi_select', 'GB01', case, {
                'work_order': {'fragile': bool(reward)},
                'step/1': {'action': {'tool': 'pack'}, 'reward': reward},
                'step/2': {'action': {'tool': 'seal'}, 'reward': 1}}))
        data = group(steps)
        tasks = build_tasks(data, 'GB01')
        cards = [{'bucket': task, 'skill': 'Observed ' + task['id']} for task in tasks]
        inputs = SimpleNamespace(family='multi_select', pyramid_context='Public packing task',
                                 training=lambda _: ['ordinary', 'fragile'], training_id=str)
        calls = Counter()

        def reply(payload, metadata):
            phase = metadata['phase']
            calls[phase] += 1
            if phase == 'verification':
                self.assertNotIn('case_outcomes', payload)
                self.assertNotIn('record', payload)
                self.assertNotIn('effect', payload)
                self.assertNotIn('observed', payload)
                return {rid: {'applies': 'yes' if r['when'] == 'Always' or payload['condition']['opening']['work_order']['fragile']
                              else 'no', 'reason': 'Checked the pre-action work order.'}
                        for rid, r in payload['rules'].items()}
            tool = payload['event_family'].split(':')[1]
            self.assertEqual(tool, 'pack')
            self.assertEqual({r['case'] for r in payload['case_outcomes']}, {'ordinary', 'fragile'})
            evidence = payload.get('buckets', payload.get('l1_cards'))
            self.assertTrue(all(card['event']['tool'] == tool for card in evidence))
            if phase == 'reflection':
                self.assertNotIn('trajectories', payload)
                failure, = payload['failures']
                self.assertEqual(failure['reason'], 'competing_predictions')
                self.assertEqual(failure['event']['tool'], tool)
            rules = []
            for card in sorted(evidence, key=lambda c: c['effect']['feedback']['value']['reward']):
                special = tool == 'pack' and card['effect']['feedback']['value']['reward'] == 1
                rules.append({'id': 'special' if special else 'general', 'event': card['event'],
                              'when': 'Fragile' if special else 'Always', 'result': {'fixed': card['effect']},
                              'overrides': ['general'] if special and phase == 'reflection' else [],
                              'supporting_buckets': [card['bucket_id']], 'contrast_buckets': []})
            return {'rules': rules, 'unresolved': ['Outside the observed orders.']}

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = SimpleNamespace(output=root / 'out', buckets=root / 'b.json', l1_root=root / 'l1',
                                   workers=1, max_reflections=1)
            args.buckets.write_text(json.dumps(data))
            (args.l1_root / 'GB01').mkdir(parents=True)
            (args.l1_root / 'GB01' / 'skills.json').write_text(json.dumps(cards))
            run_instance(inputs, 'GB01', args, lambda _: Model(reply))
            self.assertEqual(calls, {'propose': 1, 'verification': 4, 'reflection': 1})
            lib = args.output / 'L2/multi_select/GB01'
            manifest = read(lib / 'manifest.json')
            self.assertEqual(manifest['algorithm'], EVENT_PROTOCOL)
            self.assertEqual([e['selected_round'] for e in manifest['selections']], [1])
            l1 = (lib / 'L1_LIBRARY.md').read_text()
            self.assertTrue(all(c['skill'] in l1 for c in cards))
            pack = lib / manifest['selections'][0]['directory']
            rows = read(pack / 'selected-verification.json')['records']
            fragile, = [r for r in rows if r['source']['case'] == 'fragile']
            self.assertEqual(fragile['verdict'], 'support')
            general, special = fragile['assessments']
            self.assertEqual((general['result'], general['overridden'], special['result']),
                             ('counterexample', True, 'support'))
            for selected in manifest['selections']:
                folder = lib / selected['directory']
                self.assertEqual(read(folder / 'selected-policy.json'), read(folder / selected['policy_source'])['value'])
                self.assertIn((folder / 'SKILL.md').read_text(), (lib / 'SKILL_LIBRARY.md').read_text())
            self.assertEqual(read(pack / 'cost.json')['logical_pairs'], 8)
            run_instance(inputs, 'GB01', args, lambda _: Model(self.fail))
            self.assertEqual(read(pack / 'cost.json')['cache_hits_this_invocation']['verification'], 4)
            with self.assertRaisesRegex(ValueError, 'fresh output'):
                direct_replay(inputs, 'GB01', args, lambda _: Model(self.fail))
            inputs.training = lambda _: ['ordinary']
            with self.assertRaisesRegex(ValueError, 'only training cases'):
                run_instance(inputs, 'GB01', args, lambda _: Model(self.fail))
