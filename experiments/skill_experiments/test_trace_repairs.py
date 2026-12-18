"""Regression tests for real upstream patches; every model response is mocked."""
from collections import Counter
import contextlib
import json
import os
from pathlib import Path
import re
import socket
import tempfile
import unittest
from unittest.mock import patch

from email_classification_env.mail_trace2skill_upstream import load_mail_evolver, validate_skill
from email_classification_env.skill_references import reference_issues, SkillPatchError
from .adapters import create_adapter
from .model import Generation, IncompleteSkill, Settings, HttpTransport
from .pipeline_test_support import OfflinePipeline as Pipeline
from .trace2skill import UpstreamTrace2Skill, checked_output

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = ROOT / 'baselines/upstream/Trace2Skill'
DATA = Path(os.environ.get('TRACE2SKILL_REPAIR_DATA', str(
    ROOT / 'storage/datasets/puzzle12_repaired_v4')))
SEED = '---\nname: fixture\ndescription: Offline fixture\n---\n## Rules\n'


class Client:
    def __init__(self, text=''):
        self.text, self.calls = text, 0

    def scope(self, phase):
        return contextlib.nullcontext()

    def chat(self, messages, settings=None):
        self.calls += 1
        self.messages = messages
        return self.text


class ReferenceRepairChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='trace-references-')
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.skill = self.folder / 'skill'
        self.skill.mkdir()
        (self.skill / 'SKILL.md').write_text(SEED)
        self.client = Client()
        base = load_mail_evolver(UPSTREAM, record_mode='combined')
        self.evolver = base(client=self.client, skill_dir=self.skill, output_dir=self.folder / 'evolution',
                            batch_size=1, max_workers=1, verbose=False)
        from skill_evolver.parallel_evolving_agent import Patch, PatchEdit
        self.Patch, self.Edit = Patch, PatchEdit

    def pair(self, created, linked):
        return self.Patch(reasoning='offline fixture', changelog_entries=[], edits=[
            self.Edit(file='SKILL.md', op='append_to_section', target_section='## Rules',
                      content=f'See [Evidence]({linked}).'),
            self.Edit(file=created, op='create', content='# Exact original evidence\n')])

    def stage(self, candidate):
        state = self.evolver.read_skill_state()
        result = self.evolver._enforce_create_pairing([candidate], state)[0]
        self.assertEqual(len(result.edits), len(candidate.edits))
        result.edits = self.evolver._sanitize_translated_edits(state, result.edits)
        files, _, _ = self.evolver.run_apply_phase_programmatic(state, result)
        self.evolver._evolver.apply_edits(files)
        return self.evolver._evolver.validate_skill()

    def test_root_pair_keeps_body_and_link(self):
        self.assertTrue(self.stage(self.pair('x.md', 'x.md'))[0])
        self.assertEqual((self.skill / 'x.md').read_text(), '# Exact original evidence\n')

    def reply(self, *edits):
        self.client.text = '```json\n' + json.dumps(dict(
            reasoning='fixture', edits=edits, changelog_entries=[])) + '\n```'

    def test_merge_can_remove_dangerous_map_proposal_without_a_call(self):
        state = self.evolver.read_skill_state()
        proposed = self.pair('SKILL.md', 'references/proof.md')
        self.evolver._enforce_create_pairing([proposed], state)
        self.assertEqual(self.client.calls, 0)
        merged = self.pair('references/proof.md', 'references/proof.md')
        safe = self.evolver._sanitize_translated_edits(state, merged.edits)
        self.assertEqual(safe, merged.edits)
        self.assertEqual(self.client.calls, 0)

    def test_redirect_reference_before_overwrite_and_keep_sibling_edits(self):
        candidate = self.pair('./SKILL.md', 'references/proof.md')
        candidate.edits.append(self.Edit(file='SKILL.md', op='append_to_section',
                                         target_section='## Rules', content='Retain this instruction.'))
        self.reply(dict(file='references/proof.md', op='create', content=candidate.edits[1].content))
        self.assertTrue(self.stage(candidate)[0])
        self.assertEqual(self.client.calls, 1)
        self.assertIn('blocked edits', self.client.messages[-1]['content'])
        body = (self.skill / 'SKILL.md').read_text()
        self.assertTrue(body.startswith(SEED))
        self.assertIn('Retain this instruction.', body)
        self.assertIn('[Evidence](references/proof.md)', body)
        self.assertEqual((self.skill / 'references/proof.md').read_text(), candidate.edits[1].content)
        audit = json.loads((self.folder / 'evolution/PATCH_GUARD.json').read_bytes())
        self.assertEqual(audit[0]['indices'], [1])
        self.assertEqual(audit[1]['replacements'][0]['file'], 'references/proof.md')

    def test_repeated_root_operations_and_lost_content_fail_before_writing(self):
        for op in ('create', 'createFile', 'delete_file', 'deleteFile'):
            with self.subTest(op=op):
                self.reply(dict(file='./SKILL.md', op='create', content='Invalid fix'))
                edits = [self.Edit(file='SKILL.md', op=op, content='Original body')]
                before = self.client.calls
                with self.assertRaises(SkillPatchError):
                    self.evolver._sanitize_translated_edits(self.evolver.read_skill_state(), edits)
                self.assertEqual(self.client.calls, before + 1)
                self.assertEqual((self.skill / 'SKILL.md').read_text(), SEED)
        self.reply(dict(file='references/proof.md', op='create', content='Different body'))
        with self.assertRaisesRegex(SkillPatchError, 'preserve'):
            self.stage(self.pair('SKILL.md', 'references/proof.md'))
        candidate = self.pair('SKILL.md', 'references/proof.md')
        self.reply(dict(file='SKILL.md', op='append_to_section', target_section='## Absent',
                        content=candidate.edits[1].content))
        with self.assertRaisesRegex(SkillPatchError, 'missing from the corrected draft'):
            self.stage(candidate)
        self.assertEqual((self.skill / 'SKILL.md').read_text(), SEED)

    def test_verification_cannot_destroy_root_or_change_frontmatter(self):
        from skill_evolver.skill_evolving_agent import FileEdit
        valid, _ = self.stage(self.pair('references/proof.md', 'wrong.md'))
        self.assertFalse(valid)
        before = self.evolver.read_skill_state()
        self.reply(dict(file='SKILL.md', op='delete_file'))
        with self.assertRaises(SkillPatchError):
            self.evolver.run_verification_phase(max_rounds=1)
        self.assertEqual(self.client.calls, 2)
        with self.assertRaises(SkillPatchError):
            self.evolver._evolver.apply_edits([
                FileEdit('references/uncommitted.md', 'No partial writes', 'create'),
                FileEdit('SKILL.md', SEED.replace('fixture', 'wrong'), 'modify')])
        self.assertEqual(self.evolver.read_skill_state(), before)

    def test_verification_resolves_only_unique_heading_level_mismatch(self):
        from email_classification_env.skill_references import match_heading
        self.assertEqual(match_heading('## Rules\n#### Rules\n', '### Rules'), '### Rules')
        self.assertEqual(match_heading('~~~\n## Rules\n~~~\n', '### Rules'), '### Rules')
        self.assertEqual(match_heading('## Rules\n', '### Other'), '### Other')
        root = self.skill / 'SKILL.md'
        root.write_text(SEED + '\n## Learning objective\n')
        candidate = self.pair('references/proof.md', 'references/proof.md')
        candidate.edits = candidate.edits[1:]
        self.assertFalse(self.stage(candidate)[0])
        self.reply(dict(file='SKILL.md', op='append_to_section', target_section='### Learning objective',
                        content='See [Proof](references/proof.md).'))
        self.evolver.run_verification_phase(max_rounds=1)
        self.assertIn('["## Rules", "## Learning objective"]', self.client.messages[-1].content)
        self.assertTrue(self.evolver._evolver.validate_skill()[0])
        self.assertEqual(self.evolver.patch_audit[-1]['actual'], '## Learning objective')

    def test_upstream_map_merge_and_default_verification_prompts(self):
        from skill_evolver.parallel_success_evolving_agent import CombinedParallelSkillEvolver
        from skill_evolver.parallel_evolving_agent import ParallelSkillEvolver
        wrapper = type(self.evolver)
        for name in ('_build_map_user_message', '_build_merge_user_message'):
            self.assertNotIn(name, wrapper.__dict__)
            self.assertIs(getattr(wrapper, name), getattr(CombinedParallelSkillEvolver, name))
        state = self.evolver.read_skill_state()
        error = 'Local reference validation failed: []'
        self.assertEqual(self.evolver._build_verification_user_message(state, error),
                         ParallelSkillEvolver._build_verification_user_message(self.evolver, state, error))
        self.assertFalse(hasattr(wrapper, '_with_evidence'))

    def test_reference_verification_examples_use_current_draft(self):
        self.evolver._verification_system_prompt = 'Review the current skill.'
        state = {'SKILL.md': SEED + 'See [Guide](references/gone.md) and [More](references/gone.md).',
                 'references/notes.md': 'Notes'}
        issues = reference_issues(state, {'references/notes.md'})
        message = self.evolver._build_verification_user_message(
            state, 'Local reference validation failed: ' + json.dumps(issues))
        examples = json.loads(message.split('Check all reported occurrences:\n')[1])
        self.assertEqual(examples, [
            dict(file='SKILL.md', op='replace_in_section', old_text='[Guide](references/gone.md)', content='Guide'),
            dict(file='SKILL.md', op='replace_in_section', old_text='[More](references/gone.md)', content='More'),
            dict(file='SKILL.md', op='append_to_section', target_section='## Rules',
                 content='- [notes](references/notes.md)')])
        result, _, _ = self.evolver.run_apply_phase_programmatic(
            state, self.Patch(reasoning='check suggested edits', changelog_entries=[],
                              edits=[self.Edit(**edit) for edit in examples]))
        patched = {f.relative_path: f.content for f in result}
        self.assertEqual(reference_issues(patched, {'references/notes.md'}), [])
        self.assertEqual(patched['references/notes.md'], 'Notes')

    def test_verification_leaves_literal_examples_and_ambiguous_targets_for_review(self):
        from email_classification_env.skill_references import verification_edits
        body = SEED + '\n`[Guide](missing.md)`\n\n[Guide](missing.md) and [Notes](notes.md).'
        state = {'SKILL.md': body, 'a/notes.md': 'A', 'b/notes.md': 'B'}
        self.assertEqual(verification_edits(state, reference_issues(state)), [])

    def apply_translation(self, map_patches, final_edits):
        state = self.evolver.read_skill_state()
        self.evolver._enforce_create_pairing(map_patches, state)
        edits = self.evolver._sanitize_translated_edits(state, final_edits)
        final = self.Patch(reasoning='merged', edits=edits, changelog_entries=[])
        files, _, _ = self.evolver.run_apply_phase_programmatic(state, final)
        self.evolver._evolver.apply_edits(files)
        return self.evolver._evolver.validate_skill()[0]

    def test_translation_restores_dropped_create_without_verification_call(self):
        candidate = self.pair('references/proof.txt', 'references/proof.txt')
        self.assertTrue(self.apply_translation([candidate], candidate.edits[:1]))
        self.evolver.run_verification_phase(max_rounds=1)
        self.assertEqual(self.client.calls, 0)
        # Compare the restored bytes to a direct upstream creation on this platform.
        from skill_evolver.skill_evolving_agent import FileEdit
        self.evolver._evolver.apply_edits([FileEdit('control.txt', candidate.edits[1].content, 'create')])
        self.assertEqual((self.skill / 'references/proof.txt').read_bytes(), (self.skill / 'control.txt').read_bytes())
        repairs = self.evolver.reference_audit[-1]['local_repairs']
        self.assertEqual(repairs, [{'action': 'restore_create', 'target': 'references/proof.txt',
                                    'source': 'map_patches/patch_0001.json'}])

    def test_intermediate_merge_body_is_considered_even_if_final_merge_drops_it(self):
        path = 'references/merge.md'
        candidate = self.pair(path, path)
        state = self.evolver.read_skill_state()
        self.evolver._enforce_create_pairing([], state)
        from skill_evolver.parallel_evolving_agent import ParallelSkillEvolver
        with patch.object(ParallelSkillEvolver, '_run_single_merge', return_value=[candidate]):
            self.evolver._run_single_merge(state, [], 1, 1)
        restored = self.evolver._sanitize_translated_edits(state, candidate.edits[:1])
        self.assertEqual(restored[-1].content, candidate.edits[-1].content)
        conflict = self.pair(path, path)
        conflict.edits[-1].content = '# Conflicting intermediate body'
        with patch.object(ParallelSkillEvolver, '_run_single_merge', return_value=[conflict]):
            self.evolver._run_single_merge(state, [], 1, 2)
        self.assertEqual(self.evolver._sanitize_translated_edits(state, candidate.edits[:1]), candidate.edits[:1])

    def test_declines_conflicting_sources_and_explicit_deletion(self):
        first = self.pair('references/proof.md', 'references/proof.md')
        second = self.pair('references/proof.md', 'references/proof.md')
        second.edits[-1].content = '# Another version'
        self.assertFalse(self.apply_translation([first, second], first.edits[:1]))
        delete = self.Edit(file='references/proof.md', op='delete_file')
        self.assertFalse(self.apply_translation([first], [delete]))
        self.assertFalse((self.skill / 'references/proof.md').exists())

    def test_plain_mentions_and_named_references_use_real_markdown(self):
        a, b = 'references/a.md', 'references/b.md'
        root = self.Edit(file='SKILL.md', op='append_to_section', target_section='## Rules',
                         content='Use **this**: ' + a + '.\n\n## References\n\n### b.md')
        first, second = self.pair(a, a), self.pair(b, b)
        self.assertTrue(self.apply_translation([first, second], [root, first.edits[1], second.edits[1]]))
        text = (self.skill / 'SKILL.md').read_text()
        self.assertIn('[' + a + '](' + a + ')', text)
        self.assertIn('### [b.md](' + b + ')', text)

    def test_literals_and_ambiguous_basenames_are_left_for_verification(self):
        a, b = 'references/proof.md', 'other/proof.md'
        root = self.Edit(file='SKILL.md', op='append_to_section', target_section='## Rules',
                         content=f'## References\n\n### proof.md\n\n`{a}`\n\n~~~\n{a}\n~~~'
                                 f'\n\nA longer path: other/{a}')
        first, second = self.pair(a, a), self.pair(b, b)
        self.assertFalse(self.apply_translation([first, second], [root, first.edits[1], second.edits[1]]))
        self.assertEqual(self.evolver.reference_audit[-1]['local_repairs'], [])

    def test_standard_pair_and_canonical_dot_path(self):
        self.assertTrue(self.stage(self.pair('./references/x.md', './references/x.md#proof'))[0])

    def test_mismatch_is_preserved_and_existing_verification_can_repair(self):
        valid, error = self.stage(self.pair('references/x.md', 'x.md'))
        self.assertFalse(valid)
        self.assertIn('SKILL.md', error)
        self.assertIn('references/x.md', error)
        self.assertTrue((self.skill / 'references/x.md').is_file())
        user = self.evolver._build_verification_user_message(self.evolver.read_skill_state(), error)
        self.assertIn('Exact original evidence', user)
        self.client.text = '```json\n' + json.dumps({'reasoning': 'fix link', 'edits': [{
            'file': 'SKILL.md', 'op': 'replace_in_section', 'target_section': '## Rules',
            'old_text': '[Evidence](x.md)', 'content': '[Evidence](references/x.md)'}],
            'changelog_entries': ['fixed link']}) + '\n```'
        self.evolver.run_verification_phase(max_rounds=1)
        self.assertEqual(self.client.calls, 1)
        self.assertTrue(self.evolver._evolver.validate_skill()[0])

    def test_missing_and_orphaned_targets_are_rejected(self):
        self.assertTrue(reference_issues({'SKILL.md': SEED + '\n[Missing](x.md)'}))
        self.assertTrue(reference_issues({'SKILL.md': SEED, 'x.md': '# Orphan'}, {'x.md'}))

    def test_reference_links_titles_nested_paths_and_code_fences(self):
        state = {'SKILL.md': SEED + '\n[x][id]\n\n[id]: <references/a%20b.md#proof> "title"\n'
                 '\n```md\n[not a link](missing.md)\n```\n',
                 'references/a b.md': '# Proof\n[home](../SKILL.md)'}
        self.assertEqual(reference_issues(state, {'references/a b.md'}), [])

    def test_escape_paths_and_deleted_targets_do_not_pass(self):
        self.assertTrue(reference_issues({'SKILL.md': SEED + '\n[x](../outside.md)'}))
        candidate = self.pair('../outside.md', '../outside.md')
        with self.assertRaises(SkillPatchError):
            self.evolver._enforce_create_pairing([candidate], {'SKILL.md': SEED})
        self.assertFalse((self.folder / 'outside.md').exists())

    def test_valid_directory_uses_same_resolver_as_candidates(self):
        self.stage(self.pair('x.md', 'x.md'))
        self.assertTrue(validate_skill(self.skill)[0])
        (self.skill / 'x.md').unlink()
        self.assertFalse(validate_skill(self.skill)[0])

    def test_unrepaired_new_file_remains_invalid_after_verification(self):
        candidate = self.Patch(reasoning='orphan', changelog_entries=[], edits=[
            self.Edit(file='x.md', op='create', content='# Retain this body')])
        self.assertFalse(self.stage(candidate)[0])
        self.client.text = '```json\n{"reasoning":"no repair","edits":[],"changelog_entries":[]}\n```'
        self.evolver.run_verification_phase(max_rounds=1)
        self.assertFalse(self.evolver._evolver.validate_skill()[0])


class PhaseBudgetChecks(unittest.TestCase):
    def test_incomplete_output_is_recorded_without_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            truncated = Generation({'usage': {'completion_tokens': 16384}}, '', 'unfinished', False, 'length')
            with self.assertRaisesRegex(IncompleteSkill, 'merge: token_limit'):
                checked_output(truncated, Path(tmp), 'merge', 16384)
            receipt, = (Path(tmp) / 'incomplete_outputs').glob('*.json')
            self.assertEqual(json.loads(receipt.read_bytes()), dict(
                phase='merge', reason='token_limit', finish_reason='length', thinking_closed=False,
                requested_tokens=16384, completion_tokens=16384, no_retry=True))

    def test_non_english_intermediate_is_rejected_at_its_source(self):
        for content in ['work\u6a21\u5f0f', r'{"reasoning":"\u6a21\u5f0f"}']:
            with self.assertRaisesRegex(IncompleteSkill, 'Non-English Trace2Skill output in map'):
                checked_output(Generation({}, content, '', True, 'stop'), None, 'map', 16384)

    def test_service_cap_is_checked_for_trace_only_runs(self):
        import io
        settings = Settings(analysis_tokens=16384, verification_tokens=16384)
        health = {'status': 'ready', 'physical_gpu_index': 8, 'physical_gpu_uuid': 'fixture',
                  'max_model_len': 32768, 'max_output_tokens': 8192}
        transport = HttpTransport({'extraction': {'base_url': 'http://unused/v1', 'gpu_index': 8,
                                                'gpu_uuid': 'fixture'}}, settings)
        with patch('urllib.request.urlopen', side_effect=lambda *a, **k: io.BytesIO(json.dumps(health).encode())):
            with self.assertRaises(RuntimeError):
                transport.check(['extraction'], {'extraction': settings.extraction_cap(['trace2skill'])})
            health['max_output_tokens'] = 16384
            self.assertTrue(transport.check(['extraction']))

    def test_explicit_phase_caps_and_16k_defaults(self):
        settings = Settings(extraction_tokens=8192, analysis_tokens=16384, verification_tokens=16384)
        self.assertEqual([settings.trace_budget(p) for p in ['analysis/H01', 'map', 'merge', 'translation', 'verification']],
                         [16384, 8192, 8192, 8192, 16384])
        self.assertEqual(settings.extraction_cap(['trace2skill']), 16384)
        defaults = Settings()
        self.assertEqual(defaults.extraction_tokens, 16384)
        self.assertEqual(defaults.individual_tokens, 16384)
        self.assertEqual(defaults.test_tokens, 8192)
        self.assertEqual([defaults.trace_budget(p) for p in ['analysis/H01', 'map', 'merge', 'translation', 'verification']],
                         [16384] * 5)
        for value in [0, -1, True, 1.5]:
            with self.assertRaises(ValueError):
                Settings(analysis_tokens=value)


@unittest.skipUnless(DATA.is_dir(), 'public Puzzle regression data unavailable')
class PuzzleRepairIntegration(unittest.TestCase):
    def test_real_upstream_original_inputs_budgets_repair_and_raw_replay(self):
        adapter = create_adapter('puzzle', DATA)
        self.assertFalse(hasattr(adapter, 'evolution_evidence'))
        settings = Settings(analysis_tokens=16384, verification_tokens=16384)
        phases = Counter()

        def transport(payload, metadata):
            phase = metadata['phase']
            system = payload['messages'][0]['content']
            if metadata['endpoint'] == 'test':
                # The solver template inserts task guidance between the public rule blocks.
                for block in adapter.public_rules('P01').split('\n\n'):
                    self.assertIn(block, system)
            else:
                self.assertIn(adapter.public_rules('P01'), system)
                self.assertIn('Write every output field in English', system)
                if phase in ('map', 'merge', 'translation', 'verification'):
                    self.assertIn('Never use create or delete_file on SKILL.md', system)
            phases[phase.split('/')[0]] += 1
            if metadata['endpoint'] == 'test':
                self.assertEqual(payload['max_tokens'], 8192)
                self.assertNotIn('Public transition evidence (recorded observations)', payload['messages'][0]['content'])
                final = '{"next_state":"000000000"}'
            elif phase.startswith('analysis/'):
                self.assertEqual(payload['max_tokens'], 16384)
                row = next(r for r in adapter.training('P01') if r['id'] == phase.split('/')[1])
                title = 'Success Memory' if adapter.success(row) else 'Failure Memory'
                final = f'# {title} Item 1\n\n## Title\nFixture\n\n## Description\nOffline only\n\n## Content\nNo raw states here.\n'
            else:
                self.assertEqual(payload['max_tokens'], 16384)
                if phase in ('map', 'merge', 'verification'):
                    self.assertNotIn('Public transition evidence (recorded observations)',
                                     payload['messages'][-1]['content'])
                    self.assertNotIn('public_evidence', payload['messages'][-1]['content'])
                edits = [{'file': 'SKILL.md', 'op': 'append_to_section', 'target_section': '## Learning objective',
                          'content': 'Offline [Evidence](evidence.md).'},
                         {'file': 'references/evidence.md', 'op': 'create', 'content': '# Original body retained\n'}]
                if phase == 'translation':
                    edits = json.loads(re.findall(r'```json\s*\n(.*?)\n```', payload['messages'][-1]['content'], re.DOTALL)[-1])
                if phase == 'verification':
                    self.assertIn('Original body retained', payload['messages'][-1]['content'])
                    edits = [{'file': 'SKILL.md', 'op': 'replace_in_section', 'target_section': '## Learning objective',
                              'old_text': '[Evidence](evidence.md)', 'content': '[Evidence](references/evidence.md)'}]
                final = '```json\n' + json.dumps({'reasoning': 'offline fixture', 'edits': edits,
                                                  'changelog_entries': ['offline fixture']}) + '\n```'
            return {'model': settings.model, 'choices': [{'message': {'content': '<think>offline</think>\n' + final},
                    'finish_reason': 'stop'}], 'usage': {'prompt_tokens': 17, 'completion_tokens': 8, 'total_tokens': 25}}

        with tempfile.TemporaryDirectory(prefix='trace-puzzle-integration-') as temp:
            pipeline = Pipeline(adapter, Path(temp) / 'run', settings, lambda _: 17, transport,
                                instances=['P01'], conditions=['trace2skill'], trace_extractor=UpstreamTrace2Skill(UPSTREAM))
            with patch.object(socket.socket, 'connect', side_effect=AssertionError('network forbidden')):
                result = pipeline.run()['P01']['trace2skill']
            self.assertEqual(result['status'], 'complete')
            self.assertEqual({p: phases[p] for p in ['analysis', 'map', 'merge', 'translation', 'verification', 'test']},
                             {'analysis': 20, 'map': 20, 'merge': 5, 'translation': 1, 'verification': 1, 'test': 12})
            self.assertTrue(json.loads((pipeline.out / 'AUDIT.json').read_text())['passed'])
            preflight = json.loads((pipeline.out / 'PREFLIGHT.json').read_text())
            self.assertTrue(all(r['output_budget'] == 16384 for r in preflight['fixed_requests']))
            bundle = pipeline.out / 'conditions/trace2skill/instances/P01/trace2skill'
            records = json.loads((bundle / 'parsed_records.json').read_text())
            self.assertTrue(all(set(r) == {'record_source', 'instance_id', 'source_file', 'items'}
                                for r in records))
            policy = json.loads((bundle / 'SKILL_BUNDLE.json').read_text())
            self.assertEqual(policy['evolution_input_policy'], 'upstream_analysis_items_only')
            self.assertFalse((bundle / 'skill/parsed_records.json').exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
