"""OFFLINE_ONLY: pinned upstream with synthetic replies; no GPU or network."""
from collections import Counter
import contextlib
from dataclasses import asdict
import io
import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from skill_experiments.model import RecordedModel, Settings, save
from skill_experiments.pipeline_test_support import offline, response, verified_upstream
from workflow_dependency_env import command, load_mechanism, make_task
from workflow_dependency_env.adapter import SuiteAdapter
from workflow_dependency_env.cli import audit_output, execute, load_config, phases, preflight, token_checks
from workflow_dependency_env.core import shortest_plan
from workflow_dependency_env.runner import Runner, audit_run, read
from workflow_dependency_env.runtime_guard import snapshot
from workflow_dependency_env.trace2skill import runtime_sources
from workflow_dependency_env.tests import test_runner as fixtures


class Trace2SkillTests(unittest.TestCase):
    def setUp(self):
        fixtures.RunnerTests.setUp(self)
        guard = offline()
        guard.__enter__()
        self.addCleanup(guard.__exit__, None, None, None)

    def test_all_twelve_use_public_success_and_failure_inputs(self):
        shared = self.data / 'public/TRAINING_SHARED.json'
        save(shared, {'OFFLINE_ONLY': 'public interface marker'})
        for n in range(1, 13):
            iid = f'W{n:02d}'
            if iid not in self.iids:
                # Independent test fixtures, never copied to a benchmark dataset.
                rows = self.adapter.training('W12')
                body = ''.join(json.dumps(row) + '\n' for row in rows)
                from workflow_dependency_env.runner import text_sha
                save(self.data / 'public/instances' / iid / 'TRAINING20.jsonl', body)
                save(self.data / 'public/instances' / iid / 'TRAINING_CONTRACT.json', {'trajectory_sha256': text_sha(body)})
                save(self.data / 'private' / iid / 'MECHANISM.json', load_mechanism(iid))
                task = make_task(iid, 'T01', [], 'V', 'OFFLINE_ONLY')
                save(self.data / 'private' / iid / 'TEST_TASKS.json', [task])
                save(self.data / 'evaluation' / iid / 'QUESTIONS_12.json', [{'id': 'T01'}])
        iids = [f'W{n:02d}' for n in range(1, 13)]
        save(self.data / 'public/INDEX.json', [{'instance': iid} for iid in iids])
        original = Path.read_text
        def public_only(path, *args, **kwargs):
            self.assertNotIn('private', path.parts)
            return original(path, *args, **kwargs)
        with patch.object(Path, 'read_text', public_only):
            for iid in iids:
                rows = self.adapter.training(iid)
                self.assertEqual(Counter(self.adapter.success(r) for r in rows), {True: 10, False: 10})
                for row in rows:
                    messages = self.adapter.analysis_messages(row)
                    body = json.loads(messages[1]['content'].split('<agent_log>\n', 1)[1].split('\n</agent_log>', 1)[0])
                    self.assertEqual(body['trajectories'], [row])
                    self.assertEqual(body['shared'], {'OFFLINE_ONLY': 'public interface marker'})
                    self.assertIn('Success Memory Items' if self.adapter.success(row) else 'Failure Cause Items', messages[0]['content'])
                    self.assertNotRegex(messages[0]['content'], r'spreadsheet|input\.xlsx|openpyxl|recalc\.py')
        checked = token_checks(self.adapter, {'conditions': ['trace2skill'], 'instances': iids,
                               'settings': asdict(self.settings)}, lambda _: 17)
        self.assertEqual(checked['summary']['trace2skill_analysis']['count'], 240)
        self.assertFalse(hasattr(self.adapter, 'evolution_evidence'))

    def run_upstream(self, mode='complete'):
        source, _ = verified_upstream(self)
        settings = Settings(extraction_tokens=8192, analysis_tokens=16384, verification_tokens=12288)
        config = {**self.config, 'instances': ['W12'], 'conditions': ['trace2skill'],
                  'settings': asdict(settings), 'upstream': str(source), 'trace_max_calls': 200}
        phases_seen = Counter()
        def transport(payload, meta):
            rules = self.adapter.public_rules('W12')
            if meta['endpoint'] == 'test':
                interface = json.loads(rules)
                self.assertIn(interface['common_instructions'], payload['messages'][0]['content'])
                self.assertEqual(interface['tools'], json.loads(payload['messages'][1]['content'])['tools'])
            else:
                self.assertIn(rules, payload['messages'][0]['content'])
            phase = meta['phase']
            phases_seen[phase.split('/')[0]] += 1
            if meta['endpoint'] == 'test':
                self.assertEqual(payload['max_tokens'], settings.test_tokens)
                self.assertIn('OFFLINE_ONLY complete reference body', payload['messages'][1]['content'])
                q = next(q for q in self.adapter.questions('W12') if q['id'] == meta['case'])
                task = self.adapter.session('W12', q).task
                plan = shortest_plan(load_mechanism('W12'), set(task['initial_nodes']), task['goal_key'])
                text = json.dumps(command(plan[meta['step'] - 1], task['work_order_id'], task['goal_key']))
            elif phase.startswith('analysis/'):
                self.assertEqual(payload['max_tokens'], 16384)
                ident = phase.split('/')[1]
                if mode == 'incomplete_analysis' and ident == 'R02':
                    return response('', payload['max_tokens'], closed=False)
                row = next(r for r in self.adapter.training('W12') if r['id'] == ident)
                kind = 'Success Memory' if self.adapter.success(row) else 'Failure Memory'
                text = f'# {kind} Item 1\n\n## Title\nRecorded behavior\n\n## Description\nOFFLINE_ONLY fixture.\n\n## Content\nPreserve the observed output.\n'
            else:
                self.assertEqual(payload['max_tokens'], settings.trace_budget(phase))
                # MAP/MERGE contain upstream parsed items, never original rows.
                self.assertNotIn('"synthetic": true', payload['messages'][1]['content'])
                self.assertNotIn('"terminal":', payload['messages'][1]['content'])
                if mode == 'incomplete_map' and phase == 'map':
                    return response('', payload['max_tokens'], closed=False)
                edits = [{'file': 'SKILL.md', 'op': 'append_to_section', 'target_section': '## Learning objective',
                          'content': 'OFFLINE_ONLY [reference](offline.md).'},
                         {'file': 'references/offline.md', 'op': 'create', 'content': '# OFFLINE_ONLY complete reference body\n'}]
                if phase == 'translation':
                    edits = json.loads(re.findall(r'```json\s*\n(.*?)\n```', payload['messages'][1]['content'], re.DOTALL)[-1])
                if phase == 'verification':
                    self.assertIn('OFFLINE_ONLY complete reference body', payload['messages'][1]['content'])
                    edits = [{'file': 'SKILL.md', 'op': 'replace_in_section', 'target_section': '## Learning objective',
                              'old_text': '[reference](offline.md)', 'content': '[reference](references/offline.md)'}]
                text = '```json\n' + json.dumps({'reasoning': 'OFFLINE_ONLY fixture', 'edits': edits, 'changelog_entries': []}) + '\n```'
            return response(text, payload['max_tokens'])
        self.out.mkdir()
        model = RecordedModel(self.out, settings, lambda _: 17, transport)
        runner = Runner(self.adapter, model, self.out, config)
        with contextlib.redirect_stdout(io.StringIO()):
            runner.run()
        return config, model, runner, phases_seen

    def test_real_combined_evolver_reference_bundle_and_workflow_score(self):
        config, model, runner, seen = self.run_upstream()
        self.assertEqual({p: seen[p] for p in ('analysis', 'map', 'merge', 'translation', 'verification')},
                         {'analysis': 20, 'map': 20, 'merge': 5, 'translation': 1, 'verification': 1})
        self.assertEqual(len(runner.case_rows), 2)
        self.assertTrue(all(r['success_and_optimal'] for r in runner.case_rows))
        self.assertEqual(audit_run(self.adapter, self.out, config)['cases_replayed'], 2)
        self.assertEqual(len(read(self.out / 'CALL_LEDGER.json')), len(model.calls))
        base = self.out / 'conditions/trace2skill/instances/W12/trace2skill'
        records = read(base / 'parsed_records.json')
        self.assertEqual(Counter(r['record_source'] for r in records), {'success': 10, 'error': 10})
        original = read(base / 'parsed_records.json')
        records[0]['extra_raw_evidence'] = 'must not be added'
        save(base / 'parsed_records.json', records)
        with self.assertRaisesRegex(RuntimeError, 'Evolution records differ'):
            audit_run(self.adapter, self.out, config)
        save(base / 'parsed_records.json', original)
        save(base / 'skill/references/offline.md', 'Changed body')
        with self.assertRaisesRegex(RuntimeError, 'skill files changed'):
            audit_run(self.adapter, self.out, config)

    def test_unclosed_analysis_preserved_no_tests_or_retry(self):
        config, model, runner, _ = self.run_upstream('incomplete_analysis')
        self.assertEqual(len(model.calls), 2)
        self.assertEqual(runner.case_rows, [])
        self.assertEqual(runner.results['W12']['trace2skill']['status'], 'skipped_extraction_failed')
        self.assertTrue(audit_run(self.adapter, self.out, config)['passed'])

    def test_failed_map_never_tests_partial_bundle(self):
        config, model, runner, _ = self.run_upstream('incomplete_map')
        self.assertEqual(runner.case_rows, [])
        self.assertTrue(all(r['endpoint'] == 'extraction' for r in model.calls))
        self.assertTrue(audit_run(self.adapter, self.out, config)['passed'])

    def test_trace_only_config_requires_extraction_endpoint_and_pins_sources(self):
        source, _ = verified_upstream(self)
        path = fixtures.RunnerTests.config_file(self)
        config = read(path)
        config.update(conditions=['trace2skill'], upstream=str(source))
        save(path, config)
        loaded = load_config(path)
        self.assertEqual(phases(loaded), ['test', 'extraction'])
        sources = runtime_sources(loaded)
        self.assertIn(source / 'skill_evolver/parallel_success_evolving_agent.py', sources)
        self.assertIn(source / 'skill_evolver/prompts/parallel_evolving_agent/original_skill_folder_header.txt', sources)
        self.assertTrue(set(self.adapter.prompt_sources()) <= set(sources))
        del config['endpoints']['extraction']
        save(path, config)
        with self.assertRaisesRegex(RuntimeError, 'Configure endpoint extraction'):
            load_config(path)

    def test_service_cap_includes_analysis_and_verification_budgets(self):
        settings = Settings(extraction_tokens=8192, individual_tokens=8192,
                            analysis_tokens=16384, verification_tokens=24576)
        config = {'conditions': ['trace2skill'], 'model_path': '/OFFLINE_ONLY/model', 'settings': asdict(settings),
                  'endpoints': {'extraction': {'base_url': 'http://127.0.0.1:18000/v1', 'gpu_index': 8, 'gpu_uuid': 'GPU-OFFLINE_ONLY'}}}
        health = {'status': 'ready', 'physical_gpu_index': 8, 'physical_gpu_uuid': 'GPU-OFFLINE_ONLY',
                  'model_path': '/OFFLINE_ONLY/model', 'dtype': 'torch.bfloat16', 'max_model_len': 32768,
                  'max_output_tokens': 16384, 'effective_top_k': 20}
        with patch('urllib.request.urlopen', return_value=io.BytesIO(json.dumps(health).encode())), patch('subprocess.check_output') as gpu:
            with self.assertRaisesRegex(RuntimeError, 'settings do not match'):
                snapshot(config, 'extraction')
            gpu.assert_not_called()

    def test_trace_only_preflight_run_archive_and_standalone_audit(self):
        config, model, _, _ = self.run_upstream()
        path = fixtures.RunnerTests.config_file(self)
        source = read(path)
        source.update(conditions=['trace2skill'], instances=['W12'], upstream=config['upstream'],
                      settings=config['settings'], out='cli-output')
        save(path, source)
        (self.base / 'model').mkdir()
        save(self.base / 'model/tokenizer_config.json', {'OFFLINE_ONLY': True})
        def transport(payload, meta):
            raw = model.transport(payload, meta)
            endpoint = source['endpoints'][meta['endpoint']]
            raw['local_runtime'] = {'physical_gpu_index': endpoint['gpu_index'], 'physical_gpu_uuid': endpoint['gpu_uuid'],
                                    'enable_thinking': True, 'effective_top_k': 20, 'max_output_tokens': payload['max_tokens']}
            return raw
        snap = {'identity': {}, 'health': {'max_output_tokens': 16384}, 'memory_ready': True}
        receipt = self.base / 'receipt.json'
        with patch('workflow_dependency_env.runtime_guard.snapshot', return_value=snap), patch(
                'workflow_dependency_env.cli.real_counter', return_value=lambda _: 17), patch(
                'workflow_dependency_env.cli.HttpTransport', return_value=transport) as http, patch(
                'workflow_dependency_env.runtime_guard.time.sleep'), contextlib.redirect_stdout(io.StringIO()):
            checked = preflight(path, receipt)
            http.assert_not_called()
            self.assertEqual(checked['new_model_calls'], 0)
            self.assertEqual(checked['summary']['trace2skill_analysis']['count'], 20)
            self.assertEqual(execute(path, receipt)['cases_replayed'], 2)
        out = self.base / 'cli-output'
        self.assertTrue((out / 'evidence.zip').is_file())
        self.assertTrue(audit_output(out)['passed'])

    def test_pr01_twelve_config_enables_original_trace2skill(self):
        config = read(Path(__file__).resolve().parents[5] / 'experiments/skill_experiments/configs/pr01_af_twelve.example.json')
        self.assertEqual(config['conditions'], ['direct20', 'qwen_one', 'qwen_twenty', 'trace2skill'])
        self.assertEqual(config['instances'], [f'PR{i:02d}' for i in range(1, 13)])
        self.assertEqual(config['upstream'], '../../../baselines/upstream/Trace2Skill')
        self.assertEqual(config['settings']['analysis_tokens'], 16384)


if __name__ == '__main__':
    unittest.main(verbosity=2)
