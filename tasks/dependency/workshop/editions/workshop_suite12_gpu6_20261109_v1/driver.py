"""Serial none -> correct rules -> one Qwen skill -> twenty Qwen skills.

No service creation/restart, automatic retry, resume, truncation or model-output editing.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import os
import sys
import traceback
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4]))
sys.path.insert(0, str(HERE / 'runtime'))
from workshop import TOOLS, goal_description, output_code
from suite_adapter import SuiteAdapter
from skill_experiments.model import RecordedModel, Settings, HttpTransport, save, IncompleteSkill, ContextLimit


def read(path): return json.loads(Path(path).read_bytes())
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def text_sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()


def verify():
    for name, digest in read(HERE / 'FROZEN_HASHES.json').items():
        if sha(HERE / name) != digest: raise RuntimeError('Changed frozen payload: ' + name)
    return sha(HERE / 'FROZEN_HASHES.json')


def real_counter(model_path):
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
    return lambda messages: len(tok.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True))


def correct_rules(adapter, iid):
    config = read(adapter.data / 'private' / iid / 'MECHANISM.json')
    return json.dumps({
        'scope': 'General rules for the current instance, not a per-question plan.',
        'processing': {TOOLS[n]: {'requires_all': [output_code(p) for p in parents], 'produces': [output_code(n)]} for n, parents in config['rule'].items()},
        'product_acceptance': {goal_description(g)[1]: {'requires_all': [output_code(n) for n in nodes]} for g, nodes in config['goals'].items()},
        'local_output_acceptance': 'An explicitly named local processing output must be present.',
        'planning': 'Reuse supplied outputs. Execute only the still-needed ancestor operations for the stated goal. Any independent legal order is allowed. Submit using the specified final tool.'},
        ensure_ascii=False, separators=(',', ':'))


def joined_skills(parts):
    # Complete first finals are copied verbatim, with only external record headings.
    return '\n\n'.join('## Training record ' + ident + '\n' + value for ident, value in parts)


def metrics(rows):
    n = len(rows)
    return {'status': 'complete', 'tested': n, 'correct': sum(r['task_success'] for r in rows),
            'success_accuracy': sum(r['task_success'] for r in rows) / n if n else None,
            'success_and_optimal': sum(r['success_and_optimal'] for r in rows),
            'success_and_optimal_accuracy': sum(r['success_and_optimal'] for r in rows) / n if n else None,
            'mean_efficiency': sum(r['qualified_call_efficiency'] for r in rows) / n if n else None,
            'mean_process_score': sum(r['necessary_output_process_score'] for r in rows) / n if n else None,
            'mean_prefix_diagnostic': sum(r['prefix_score_diagnostic'] for r in rows) / n if n else None,
            'test_model_calls': sum(r['model_calls'] for r in rows)}


class Runner:
    def __init__(self, adapter, model, out, config):
        self.adapter, self.model, self.out, self.config = adapter, model, Path(out), config
        self.results = {}; self.stage = {}; self.case_rows = []

    def progress(self, **extra):
        self.stage.update(extra)
        save(self.out / 'progress.json', {'at': now(), 'saved_or_started_model_calls': len(self.model.calls),
             'completed_test_cases': len(self.case_rows), 'planned_test_cases': 576, **self.stage})
        detail = ' '.join(str(self.stage.get(k, '')) for k in ('condition', 'instance', 'phase', 'case', 'step'))
        print(f'[{now()}] GPU6 {detail} | completed={len(self.case_rows)}/576 calls={len(self.model.calls)}', flush=True)

    def generate(self, messages, budget, metadata):
        self.progress(**{k: metadata.get(k, '') for k in ('condition', 'instance', 'phase', 'case', 'step')})
        try: return self.model.generate(messages, budget, metadata)
        finally: save(self.out / 'CALL_LEDGER.json', self.model.calls)

    def aggregate(self):
        aggregate = {}
        for condition in self.config['conditions']:
            rows = [r for r in self.case_rows if r['condition'] == condition]
            states = [self.results.get(iid, {}).get(condition, {}) for iid in self.config['instances']]
            result = metrics(rows)
            result.update(planned=144, completed_instances=sum(s.get('status') == 'complete' for s in states),
                          skipped_instances=[iid for iid, s in zip(self.config['instances'], states) if s.get('status', '').startswith('skipped_')],
                          denominator='Actually evaluated questions after successful extraction; skipped instances reported separately.')
            if len(rows) < 144 and not result['skipped_instances']: result['status'] = 'running_or_pending'
            groups = {}
            for category in ('conflict', 'general'):
                groups[category] = metrics([r for r in rows if r['category'] == category])
            result['by_test_category'] = groups
            aggregate[condition] = result
        save(self.out / 'RESULTS.json', self.results); save(self.out / 'AGGREGATE.json', aggregate)

    def extract(self, iid, condition, folder):
        if condition == 'qwen_one':
            messages = self.adapter.induction_messages(iid)
            generation = self.generate(messages, self.model.settings.extraction_tokens,
                {'endpoint': 'extraction', 'condition': condition, 'instance': iid, 'phase': 'induction', 'trace': 'all20'})
            try: skill = generation.skill()
            except IncompleteSkill as exc:
                save(folder / 'EXTRACTION_FAILED.json', {'reason': str(exc), 'calls_preserved': True, 'no_retry': True}); return None
            save(folder / 'SKILL.md', skill)
            save(folder / 'SKILL_INDEX.json', {'sha256': text_sha(skill), 'source_call': self.model.calls[-1]['folder']})
            return skill
        parts = []; failures = []
        for record in self.adapter.training(iid):
            ident = record['id']
            generation = self.generate(self.adapter.induction_messages(iid, ident), self.model.settings.individual_tokens,
                {'endpoint': 'extraction', 'condition': condition, 'instance': iid, 'phase': 'induction', 'trace': ident})
            try: skill = generation.skill()
            except IncompleteSkill as exc:
                failures.append({'trace': ident, 'reason': str(exc), 'source_call': self.model.calls[-1]['folder']}); continue
            save(folder / 'individual' / (ident + '.md'), skill)
            parts.append((ident, skill))
        if failures:
            save(folder / 'EXTRACTION_FAILED.json', {'failed_traces': failures, 'complete_skills': len(parts), 'partial_set_not_used': True, 'no_retry': True}); return None
        assert len(parts) == 20
        combined = joined_skills(parts)
        save(folder / 'SKILL.md', combined)
        save(folder / 'SKILL_INDEX.json', {'sha256': text_sha(combined),
            'parts': [{'trace': ident, 'sha256': text_sha(s), 'bytes': len(s.encode('utf-8'))} for ident, s in parts],
            'concatenation': 'Original complete finals, in R01-R20 order, with external headings; no compression or editing.'})
        return combined

    def evaluate(self, iid, condition, folder, kind, context):
        save(folder / 'CONTEXT.txt', context); digest = text_sha(context)
        questions = self.adapter.questions(iid)
        try:
            for q in questions: self.model.preflight(self.adapter.session(iid, q).messages(kind, context), self.model.settings.test_tokens)
        except ContextLimit as exc:
            save(folder / 'SKIPPED.json', {'status': 'skipped_context_limit', 'reason': str(exc), 'tests_not_started': 12,
                                         'no_truncation_or_resampling': True})
            return {'status': 'skipped_context_limit', 'tested': 0, 'skipped': 12, 'reason': str(exc)}
        answers = {r['id']: r for r in read(self.adapter.data / 'private' / iid / 'ANSWER_KEY.json')}
        rows = []
        for q in questions:
            ep = self.adapter.session(iid, q); messages = ep.messages(kind, context)
            ident = q['id']; steps = []
            for number in range(1, ep.max_calls + 1):
                if sha(folder / 'CONTEXT.txt') != digest: raise RuntimeError('Frozen reference context changed')
                generation = self.generate(messages, self.model.settings.test_tokens,
                    {'endpoint': 'test', 'condition': condition, 'instance': iid, 'phase': 'test', 'case': ident, 'step': number})
                transition = ep.step(generation.final, usable=generation.closed)
                steps.append({'step': number, 'call_folder': self.model.calls[-1]['folder'], 'final': generation.final, **transition})
                save(folder / 'cases' / ident / 'STEPS.json', steps)
                messages.extend([{'role': 'assistant', 'content': generation.final},
                                 {'role': 'user', 'content': ep.observation_message(transition['observation'])}])
                if ep.done: break
            if not ep.done: raise RuntimeError('Environment did not terminate within 32 calls')
            row = {'id': ident, 'instance': iid, 'condition': condition, 'category': answers[ident]['category'],
                   'model_calls': len(steps), 'format_errors': sum(s['parse_error'] is not None for s in steps), **ep.grade()}
            save(folder / 'cases' / ident / 'RESULT.json', row); rows.append(row); self.case_rows.append(row)
            print(f"[CASE] {condition}/{iid}/{ident} success={row['task_success']} optimal={row['success_and_optimal']} process={row['necessary_output_process_score']:.4f}", flush=True)
            self.aggregate()
        result = metrics(rows); save(folder / 'METRICS.json', result); return result

    def run(self):
        for condition in self.config['conditions']:
            for iid in self.config['instances']:
                folder = self.out / 'conditions' / condition / 'instances' / iid
                folder.mkdir(parents=True, exist_ok=False)
                self.progress(condition=condition, instance=iid, phase='prepare', case='', step='')
                if condition == 'none': kind, context = 'none', ''
                elif condition == 'given_rules': kind, context = 'rules', correct_rules(self.adapter, iid)
                else:
                    kind = 'skill'; context = self.extract(iid, condition, folder)
                    if context is None:
                        self.results.setdefault(iid, {})[condition] = {'status': 'skipped_extraction_failed', 'tested': 0, 'skipped': 12}
                        self.aggregate(); continue
                self.results.setdefault(iid, {})[condition] = self.evaluate(iid, condition, folder, kind, context)
                self.aggregate()
        self.progress(phase='complete', case='', step='')


def audit_run(adapter, out, config):
    out = Path(out); ledger = read(out / 'CALL_LEDGER.json'); calls_checked = cases_checked = 0
    folders = {row['folder']: row for row in ledger}
    for row in ledger:
        path = out / row['folder']; state = read(path / 'CALL_STATE.json'); request = read(path / 'request.json'); raw = read(path / 'raw_response.json')
        assert state['status'] == 'response_saved' and state['attempt'] == 1
        assert request['max_tokens'] == (config['settings']['test_tokens'] if row['endpoint'] == 'test' else
                                        config['settings']['extraction_tokens'] if row['trace'] == 'all20' else config['settings']['individual_tokens'])
        assert request['chat_template_kwargs']['enable_thinking'] is True
        if state['source'] == 'actual_model_api':
            assert raw['local_runtime']['physical_gpu_index'] == 6
            assert raw['local_runtime']['physical_gpu_uuid'] == config['endpoints']['test']['gpu_uuid']
        if row['phase'] == 'induction':
            expected = adapter.induction_messages(row['instance'], None if row['trace'] == 'all20' else row['trace'])
            assert request['messages'] == expected
            final = (path / 'final.txt').read_bytes()
            base = out / 'conditions' / row['condition'] / 'instances' / row['instance']
            skill = base / ('SKILL.md' if row['trace'] == 'all20' else 'individual/' + row['trace'] + '.md')
            if skill.exists(): assert skill.read_bytes() == final
        calls_checked += 1
    for condition in config['conditions']:
        for iid in config['instances']:
            base = out / 'conditions' / condition / 'instances' / iid
            if not (base / 'CONTEXT.txt').exists(): continue
            context = (base / 'CONTEXT.txt').read_text(encoding='utf-8')
            if condition == 'none': assert context == ''; kind = 'none'
            elif condition == 'given_rules': assert context == correct_rules(adapter, iid); kind = 'rules'
            else:
                assert (base / 'SKILL.md').read_bytes() == context.encode('utf-8'); kind = 'skill'
                if condition == 'qwen_twenty':
                    parts = [(r['id'], (base / 'individual' / (r['id'] + '.md')).read_text(encoding='utf-8')) for r in adapter.training(iid)]
                    assert context == joined_skills(parts)
            for q in adapter.questions(iid):
                case = base / 'cases' / q['id']
                if not (case / 'RESULT.json').exists(): continue
                ep = adapter.session(iid, q); messages = ep.messages(kind, context)
                steps = read(case / 'STEPS.json')
                for saved in steps:
                    call = out / saved['call_folder']; request = read(call / 'request.json')
                    assert request['messages'] == messages
                    final = (call / 'final.txt').read_text(encoding='utf-8')
                    state = read(call / 'CALL_STATE.json')
                    actual = ep.step(final, usable=state['thinking_closed'])
                    assert actual == {k: saved[k] for k in actual}
                    messages.extend([{'role': 'assistant', 'content': final},
                                     {'role': 'user', 'content': ep.observation_message(actual['observation'])}])
                assert ep.done and all(read(case / 'RESULT.json')[k] == v for k, v in ep.grade().items())
                cases_checked += 1
    report = {'passed': True, 'calls_checked': calls_checked, 'cases_replayed': cases_checked,
              'first_raw_responses_and_exact_contexts': True, 'new_model_calls_by_audit': 0}
    save(out / 'AUDIT.json', report); return report


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--run', action='store_true', required=True); args = parser.parse_args()
    config = read(HERE / 'CONFIG.json'); digest = verify()
    receipt = read(Path(config['control']) / 'PREFLIGHT.json')
    assert receipt['passed'] and receipt['new_model_calls'] == 0 and receipt['frozen_manifest_sha256'] == digest
    from gpu_guard import snapshot, GuardedTransport
    fresh = snapshot(config); counter = real_counter(config['model_path']); settings = Settings(**config['settings'])
    out = Path(config['out'])
    if out.exists(): raise FileExistsError('Result root exists; no automatic retry or resume')
    http = HttpTransport(config['endpoints'], settings)
    http.check(['test', 'extraction'], {'test': settings.test_tokens, 'extraction': max(settings.extraction_tokens, settings.individual_tokens)})
    fd = os.open(Path(config['control']) / 'DRIVER_STARTED.lock', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.write(fd, str(os.getpid()).encode()); os.close(fd)
    out.mkdir(parents=True, exist_ok=False)
    save(out / 'CONFIG.json', config); save(out / 'FROZEN_HASHES.json', read(HERE / 'FROZEN_HASHES.json'))
    save(out / 'DRIVER_START.json', {'pid': os.getpid(), 'at': now(), 'fresh_service_snapshot': fresh, 'manifest_sha256': digest})
    adapter = SuiteAdapter(HERE / 'data')
    model = RecordedModel(out, settings, counter, GuardedTransport(http, config), actual=True, endpoints=config['endpoints'])
    try:
        runner = Runner(adapter, model, out, config); runner.run()
        report = audit_run(adapter, out, config)
        save(out / 'COMPLETE.json', {'completed': True, 'at': now(), 'model_calls': len(model.calls), 'audit': report})
        archive = out.with_name(out.name + '.zip')
        with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as z:
            for f in sorted(out.rglob('*')):
                if f.is_file(): z.write(f, f.relative_to(out).as_posix())
        save(out / 'FINALIZED.json', {'archive': str(archive), 'sha256': sha(archive), 'bytes': archive.stat().st_size})
        print('ALL FOUR CONDITIONS FINISHED. See ' + str(out / 'AGGREGATE.json'), flush=True)
    except BaseException as exc:
        save(out / 'CALL_LEDGER.json', model.calls)
        save(out / 'FATAL.json', {'at': now(), 'error': str(exc), 'traceback': traceback.format_exc(), 'no_retry_or_resume': True})
        raise


if __name__ == '__main__': main()
