"""Serial, resumable direct20 -> Trace2Skill -> one-shot skill experiments.

No inference is performed by --check-only. The shell launcher is the user entry.
The existing given-policy run is a prerequisite, never relaunched by this file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import statistics
import sys
import time
import traceback
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
SUPPORT = Path(os.environ.get('BENCH_BOOLEAN12_SUPPORT', HERE / 'boolean12_pipeline_support_20261102_v1')).resolve()
sys.path.insert(0, str(SUPPORT))
from bench import classify, read_json, score
from one_step_mail import OneStepEmailEnvironment, build_prompt, run
from react_qwen import completion, completion_payload, parse_decision, split_native_thinking

GPU = 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
BASE_URL = 'http://127.0.0.1:18008/v1'
CONDITIONS = ('direct20', 'trace2skill', 'qwen_skill')
GENERATION = {'enable_thinking': True, 'temperature': 0.6, 'top_p': 0.95,
              'effective_top_k': 20, 'max_output_tokens': 4096,
              'api_timeout_seconds': 600, 'seed': None}
EXTRACTION_MAX_TOKENS = 8192
EXTRACTION_BASE_URL = 'http://127.0.0.1:18002/v1'
# Byte-identical generic induction instruction used for the previous one-shot trial.
INDUCTION_SYSTEM = (
    '你是一名从已标注经验中归纳可复用技能的助手。请仅根据提供的邮件分类历史轨迹总结分类skill。'
    '这些轨迹由人工构造，Action中的priority是该邮件的正确标签，Thought和reason是解释材料，Observation是提交确认。'
    '没有提供组织政策，请勿声称知道未提供的政策。请写一份简洁、可直接放进另一个邮件分类Agent提示词中的skill，'
    '说明如何识别邮件事实、P0/P1/P2/P3的判定条件、执行顺序，以及经验支持的注意事项。'
    '检查总结是否与所给正确标签一致；证据不足之处明确注明不确定，不要凭一般邮件常识补充政策。'
    '只输出skill正文，可以用Markdown或简短伪代码，不要逐条复述轨迹，也不要输出其他内容。'
)


class UncertainCall(RuntimeError):
    """Never automatically replay a request interrupted before a durable result."""


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(path)


def freeze(destination, content):
    destination = Path(destination)
    if destination.exists():
        assert destination.read_bytes() == content, f'Frozen input changed: {destination}'
    else:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)


def split_save(folder, raw):
    text = raw['choices'][0]['message']['content'] if raw else ''
    reasoning, final = split_native_thinking(text)
    unclosed = '<think>' in text and '</think>' not in text
    if unclosed:
        reasoning, final = text.split('<think>', 1)[1], ''
        freeze(folder / 'native_thinking_incomplete.txt', reasoning.encode('utf-8'))
    for name, value in [('model_output.txt', text), ('separated_reasoning.txt', reasoning),
                        ('separated_final_answer.txt', final)]:
        freeze(folder / name, value.encode('utf-8'))
    return reasoning, final, unclosed


def validate_runtime(raw):
    runtime = raw['local_runtime']
    assert runtime['physical_gpu_index'] == 8 and runtime['enable_thinking'] is True


def checked_health():
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=10) as response:
        value = json.load(response)
    assert value['physical_gpu_index'] == 8 and value['cuda_visible_devices'] == GPU
    assert value.get('top_k', 20) == 20
    return value


def token_count(tokenizer, messages, limit, max_output_tokens=4096):
    n = len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                          enable_thinking=True))
    if n + max_output_tokens > limit:
        raise ValueError(f'Full input {n}+{max_output_tokens} exceeds {limit}; refusing input truncation')
    return n


def checked_extraction_health(base_url, max_output_tokens):
    with urllib.request.urlopen(base_url.rstrip('/').removesuffix('/v1') + '/health', timeout=10) as response:
        value = json.load(response)
    expected_gpus = {8: GPU, 2: 'GPU-d8b6ef96-03d7-b75a-a2a1-a0f186c84073'}
    assert value['cuda_visible_devices'] == expected_gpus[value['physical_gpu_index']]
    assert value.get('max_output_tokens', 4096) >= max_output_tokens, 'Extraction service output cap is too small'
    assert value.get('effective_top_k', 20) == 20
    return value


def induction_messages(actors):
    return [{'role': 'system', 'content': INDUCTION_SYSTEM},
            {'role': 'user', 'content': '以下是完整的20条已标注历史轨迹（JSONL）：\n' + actors}]


def check_sources(data):
    source = read_json(SUPPORT / 'SOURCE_HASHES.json')
    for name, digest in source['files'].items():
        assert sha(SUPPORT / name) == digest, f'Changed support snapshot: {name}'
    assert read_json(data / 'manifest.json')['dataset'] == 'boolean12-natural-mail-suite-v2'
    assert read_json(data / 'OFFLINE_AUDIT.json')['passed']
    for name, digest in read_json(data / 'FILE_HASHES.json')['files'].items():
        assert sha(data / name) == digest, f'Changed dataset: {name}'
    return source


class Pipeline:
    def __init__(self, data, root, baseline, upstream, tokenizer, health, *,
                 extraction_max_tokens=EXTRACTION_MAX_TOKENS, extraction_base_url=None,
                 extraction_health=None):
        self.data, self.root, self.baseline, self.upstream = data, root, baseline, upstream
        self.tokenizer, self.health = tokenizer, health
        self.condition, self.instance = '', ''
        self.started_at = now()
        self.extraction_max_tokens = extraction_max_tokens
        self.extraction_base_url = extraction_base_url or EXTRACTION_BASE_URL
        self.extraction_health = extraction_health or health

    def validate_extraction_runtime(self, raw):
        runtime = raw['local_runtime']
        assert runtime['physical_gpu_index'] == self.extraction_health.get('physical_gpu_index', 8)
        assert runtime['enable_thinking'] is True
        if 'max_output_tokens' in runtime:
            assert runtime['max_output_tokens'] == self.extraction_max_tokens

    def progress(self, **extra):
        completed = skipped = correct = missing = truncated = extraction_calls = 0
        for path in self.root.glob('*/instances/M*/case_ledger/T*.json'):
            state = read_json(path)
            if state['status'] == 'complete':
                completed += 1
                correct += state['result']['correct']
                missing += state['result']['predicted'] == 'MISSING'
                truncated += state['result']['finish_reason'] == 'length'
        for path in self.root.glob('*/instances/M*/INSTANCE_STATE.json'):
            state = read_json(path)
            if state['status'] == 'extraction_failed':
                skipped += 30
        extraction_calls = len(list(self.root.glob('*/instances/M*/extraction/calls/*/status.json')))
        extraction_calls += len(list(self.root.glob('qwen_skill/instances/M*/extraction/request.json')))
        value = {'status': 'running', 'phase': 'classification', 'condition': self.condition,
                 'instance': self.instance, 'completed': completed, 'skipped': skipped,
                 'resolved': completed + skipped, 'total': 1080, 'correct': correct,
                 'missing': missing, 'truncated': truncated, 'extraction_calls': extraction_calls,
                 'updated_at': now()}
        value.update(extra)
        save(self.root / 'progress.json', value)

    def extraction(self, folder, actors_path):
        state_path = folder / 'EXTRACTION_STATE.json'
        if state_path.exists():
            state = read_json(state_path)
            if state['status'] == 'complete':
                assert sha(folder / 'SKILL.md') == state['skill_sha256']
                return folder / 'SKILL.md'
            if state['status'] == 'failed':
                return None
            raise UncertainCall(f'Interrupted extraction at {folder}; no calls are replayed automatically')
        save(state_path, {'status': 'started', 'started_at': now(), 'condition': self.condition})
        self.progress(phase='extraction', current='skill extraction', current_started_at=now())
        try:
            if self.condition == 'qwen_skill':
                self.one_shot(folder, actors_path)
            else:
                self.trace2skill(folder, actors_path)
            skill = folder / 'SKILL.md'
            assert skill.is_file() and skill.read_text(encoding='utf-8').strip()
            save(state_path, {'status': 'complete', 'skill_sha256': sha(skill),
                              'completed_at': now(), 'manual_edits': False})
            return skill
        except Exception as error:
            save(state_path, {'status': 'failed', 'completed_at': now(),
                              'error': f'{type(error).__name__}: {error}', 'no_retry': True})
            (folder / 'extraction_error.txt').write_text(traceback.format_exc(), encoding='utf-8')
            print(json.dumps({'event': 'extraction_failed', 'condition': self.condition,
                              'instance': self.instance, 'error': str(error)}, ensure_ascii=False), flush=True)
            # Transport errors stop the job; a model/format failure skips this instance only.
            if isinstance(error, (OSError, urllib.error.URLError)):
                raise
            return None

    def one_shot(self, folder, actors_path):
        extraction = folder / 'extraction'
        messages = induction_messages(actors_path.read_text(encoding='utf-8'))
        n = token_count(self.tokenizer, messages, self.extraction_health['max_model_len'], self.extraction_max_tokens)
        request = completion_payload('Qwen3-4B', messages, self.extraction_max_tokens, enable_thinking=True,
                                     temperature=.6, top_p=.95)
        save(extraction / 'request.json', request)
        save(extraction / 'status.json', {'status': 'started', 'attempt': 1, 'prompt_tokens': n})
        raw = completion(self.extraction_base_url + '/chat/completions', 'Qwen3-4B', messages, self.extraction_max_tokens,
                         os.environ.get('MAILBENCH_API_KEY', ''), 600,
                         enable_thinking=True, temperature=.6, top_p=.95)
        save(extraction / 'raw_response.json', raw)
        self.validate_extraction_runtime(raw)
        assert raw['usage']['prompt_tokens'] == n
        _, skill, unclosed = split_save(extraction, raw)
        save(extraction / 'status.json', {'status': 'complete', 'attempt': 1,
             'finish_reason': raw['choices'][0]['finish_reason'], 'thinking_closed': not unclosed})
        if unclosed or not skill.strip() or raw['choices'][0]['finish_reason'] != 'stop':
            raise ValueError('No complete final skill; preserve first output and skip tests')
        freeze(folder / 'SKILL.md', skill.encode('utf-8'))

    def trace2skill(self, folder, actors_path):
        from mail_trace2skill_upstream import extract_instance
        label_source = self.data / 'instances' / self.instance / 'training20/author/answer_key.json'
        labels = {row['id']: row['correct_label'] for row in read_json(label_source)['answers']}
        save(folder / 'verified_training_labels.json', labels)

        def before_request(messages, output_budget):
            token_count(self.tokenizer, messages, self.extraction_health['max_model_len'], output_budget)
            self.progress(phase='extraction', current='upstream Trace2Skill', current_started_at=now())

        def on_response(call, raw):
            self.validate_extraction_runtime(raw)
            request = read_json(call / 'request.json')
            expected = token_count(self.tokenizer, request['messages'],
                                   self.extraction_health['max_model_len'], self.extraction_max_tokens)
            assert raw['usage']['prompt_tokens'] == expected
            split_save(call, raw)

        return extract_instance(folder, actors_path, labels, self.upstream,
            base_url=self.extraction_base_url,
            generation={'temperature': .6, 'top_p': .95, 'max_tokens': self.extraction_max_tokens,
                'extra_body': {'chat_template_kwargs': {'enable_thinking': True}, 'top_k': 20}},
            before_request=before_request, on_response=on_response)

    def options(self, folder, question, gold, context):
        qid = question['id']
        data = folder / 'inputs' / qid
        content = (self.data / 'instances' / self.instance / 'test30/public/instruction.md').read_bytes()
        freeze(data / 'public/instruction.md', content)
        frozen_mail = {'instance': self.instance, 'messages': [question['initial_observation']['email']]}
        freeze(data / 'public/mailbox.json', (json.dumps(frozen_mail, ensure_ascii=False, indent=2) + '\n').encode())
        freeze(data / 'designer/answer_key.json', (json.dumps({'expected_priorities': {qid: gold}}, indent=2) + '\n').encode())
        options = SimpleNamespace(data=data, out=folder / 'runs' / qid, policy_mode='hidden',
            task_instruction=data / 'public/instruction.md', model='Qwen3-4B', base_url=BASE_URL,
            timeout=600, api_key_env='MAILBENCH_API_KEY', enable_thinking=True,
            temperature=.6, top_p=.95, max_tokens=4096)
        if self.condition == 'direct20':
            options.demonstrations = context
        else:
            options.skill = context
        return options

    def expected_request(self, options, initial):
        system, policy, _, examples = build_prompt(options)
        assert not policy
        assert bool(examples) == (self.condition == 'direct20')
        messages = [{'role': 'system', 'content': system},
                    {'role': 'user', 'content': '初始Observation：' + json.dumps(initial, ensure_ascii=False)}]
        return completion_payload('Qwen3-4B', messages, 4096, enable_thinking=True,
                                   temperature=.6, top_p=.95)

    def case(self, folder, question, gold, context):
        qid = question['id']
        ledger = folder / 'case_ledger' / (qid + '.json')
        options = self.options(folder, question, gold, context)
        request = self.expected_request(options, question['initial_observation'])
        if ledger.exists():
            state = read_json(ledger)
            if state['status'] != 'complete':
                raise UncertainCall(f'{self.condition}/{self.instance}/{qid} was started; refusing replay')
            for name, digest in state['file_sha256'].items():
                assert sha(options.out / name) == digest
            self.audit_case(options, request, question, gold, state['result'])
            return state['result']
        if options.out.exists():
            raise UncertainCall(f'Orphan output at {options.out}; refusing overwrite')
        tokens = token_count(self.tokenizer, request['messages'], self.health['max_model_len'])
        initial = OneStepEmailEnvironment(options.data).observation()
        assert initial == question['initial_observation']
        self.progress(current=qid, current_started_at=now())
        save(ledger, {'status': 'started', 'attempt': 1, 'started_at': now(), 'prompt_tokens': tokens})
        print(json.dumps({'event': 'case_start', 'condition': self.condition,
                          'instance': self.instance, 'id': qid}), flush=True)
        summary = run(options)
        raw = read_json(options.out / 'raw_response.json') if (options.out / 'raw_response.json').exists() else {}
        _, _, unclosed = split_save(options.out, raw)
        steps = read_json(options.out / 'react_steps.json')['steps']
        predictions = read_json(options.out / 'predictions.json')['items']
        predicted = predictions[0]['priority'] if predictions else 'MISSING'
        row = {'id': qid, 'instance': self.instance, 'condition': self.condition, 'expected': gold,
            'predicted': predicted, 'correct': predicted == gold,
            'action': steps[0].get('action') if steps else None,
            'finish_reason': raw['choices'][0]['finish_reason'] if raw else None,
            'unclosed_thinking': unclosed, 'usage': raw.get('usage'), 'summary': summary}
        self.audit_case(options, request, question, gold, row)
        if raw:
            assert raw['usage']['prompt_tokens'] == tokens
        files = {p.name: sha(p) for p in options.out.iterdir() if p.is_file()}
        save(ledger, {'status': 'complete', 'attempt': 1, 'completed_at': now(),
                      'result': row, 'file_sha256': files, 'prompt_tokens': tokens})
        self.progress(current=qid + ' saved')
        if 'runner_error' in summary:
            raise ConnectionError('Classification transport failure saved; fix service before resuming')
        return row

    def audit_case(self, options, request, question, gold, row):
        p = options.out
        assert read_json(p / 'request.json') == request
        assert read_json(p / 'initial_observation.json') == question['initial_observation']
        assert (p / 'frozen_context.md').read_text(encoding='utf-8') == ''
        if self.condition == 'direct20':
            assert sha(p / 'frozen_demonstrations.jsonl') == sha(options.demonstrations)
            assert not (p / 'frozen_skill.md').exists()
        else:
            assert sha(p / 'frozen_skill.md') == sha(options.skill)
            assert not (p / 'frozen_demonstrations.jsonl').exists()
        predictions = read_json(p / 'predictions.json')['items']
        assert len(predictions) <= 1 and row['summary']['model_calls'] == 1
        raw = read_json(p / 'raw_response.json') if (p / 'raw_response.json').exists() else {}
        if raw:
            validate_runtime(raw)
            _, final, unclosed = split_save(p, raw)
            if unclosed:
                assert not predictions
            if predictions:
                action = parse_decision(final)['action']
                assert action['name'] == 'submit_priority' and action['arguments'] == predictions[0]
                assert action == row['action']
                assert predictions[0]['email_id'] == question['id']
        else:
            assert not predictions
        predicted = predictions[0]['priority'] if predictions else 'MISSING'
        assert row['predicted'] == predicted and row['expected'] == gold and row['correct'] == (predicted == gold)

    def instance_run(self):
        source = self.data / 'instances' / self.instance
        folder = self.root / self.condition / 'instances' / self.instance
        actors = folder / 'provenance/actors20.jsonl'
        freeze(actors, (source / 'training20/trajectories.jsonl').read_bytes())
        actor_rows = list(map(json.loads, actors.read_text(encoding='utf-8').splitlines()))
        assert len(actor_rows) == 20 and all(r['synthetic'] and r['model_calls'] == 0 for r in actor_rows)
        # Per-instance extraction receives training actors only, never test data or policy.
        context = actors if self.condition == 'direct20' else self.extraction(folder, actors)
        if context is None:
            gold = {r['id']: r['correct_label'] for r in read_json(source / 'test30/author/answer_key.json')['answers']}
            result = score({'items': []}, gold)
            result.update(condition=self.condition, instance=self.instance, status='extraction_failed',
                      classification_calls=0, missing_submissions=0, skipped_extraction_failed=30, truncated=0)
            save(folder / 'INSTANCE_STATE.json', result)
            save(folder / 'metrics.json', result)
            self.progress()
            return result
        questions = [json.loads(s) for s in (source / 'test30/public/questions.jsonl').read_text(encoding='utf-8').splitlines()]
        answers = {r['id']: r['correct_label'] for r in read_json(source / 'test30/author/answer_key.json')['answers']}
        assert len(questions) == len(answers) == 30
        for name in ['public/questions.jsonl', 'public/instruction.md', 'author/answer_key.json']:
            freeze(folder / 'provenance/test30' / name, (source / 'test30' / name).read_bytes())
        # Preflight all 30 complete prompts before this instance's first test call.
        prompts = {}
        for q in questions:
            options = self.options(folder, q, answers[q['id']], context)
            request = self.expected_request(options, q['initial_observation'])
            prompts[q['id']] = token_count(self.tokenizer, request['messages'], self.health['max_model_len'])
        save(folder / 'PREFLIGHT.json', {'all30_prompts_checked': True, 'prompt_tokens': prompts,
                                        'output_budget': 4096, 'no_input_truncation': True})
        rows = [self.case(folder, q, answers[q['id']], context) for q in questions]
        metrics = score({'items': [dict(r['action']['arguments']) for r in rows if r['predicted'] != 'MISSING']}, answers)
        metrics.update(condition=self.condition, instance=self.instance, status='complete',
            classification_calls=30, missing_submissions=sum(r['predicted'] == 'MISSING' for r in rows),
            skipped_extraction_failed=0, truncated=sum(r['finish_reason'] == 'length' for r in rows),
            runner_errors=sum('runner_error' in r['summary'] for r in rows),
            unclosed_thinking=sum(r['unclosed_thinking'] for r in rows))
        save(folder / 'results.json', {'items': rows})
        save(folder / 'metrics.json', metrics)
        save(folder / 'INSTANCE_STATE.json', metrics)
        short, full = [], []
        for row in rows:
            p = folder / 'runs' / row['id']
            short += ['## ' + row['id'], '', (p / 'react_trace.md').read_text(encoding='utf-8'), '']
            full += ['## ' + row['id'], '', '### Native reasoning', '', '````text',
                     (p / 'separated_reasoning.txt').read_text(encoding='utf-8'), '````', '',
                     '### Final answer', '', '````text',
                     (p / 'separated_final_answer.txt').read_text(encoding='utf-8') or '[MISSING]', '````', '']
        (folder / 'TRAJECTORIES_30.md').write_text('\n'.join(short), encoding='utf-8')
        (folder / 'OUTPUTS_30.md').write_text('\n'.join(full), encoding='utf-8')
        self.progress()
        print(json.dumps({'event': 'instance_complete', 'condition': self.condition,
                          'instance': self.instance, 'correct': metrics['correct'], 'total': 30}), flush=True)
        return metrics

    def condition_summary(self, condition):
        values = [read_json(self.root / condition / 'instances' / f'M{i:02d}' / 'metrics.json') for i in range(1, 13)]
        expected, predictions = {}, []
        for i in range(1, 13):
            instance = f'M{i:02d}'
            for a in read_json(self.data / 'instances' / instance / 'test30/author/answer_key.json')['answers']:
                expected[instance + '/' + a['id']] = a['correct_label']
            for ledger in (self.root / condition / 'instances' / instance / 'case_ledger').glob('T*.json'):
                row = read_json(ledger)['result']
                if row['predicted'] != 'MISSING':
                    prediction = dict(row['action']['arguments'])
                    prediction['email_id'] = instance + '/' + row['id']
                    predictions.append(prediction)
        result = score({'items': predictions}, expected)
        result.update({'condition': condition,
            'classification_calls': sum(v['classification_calls'] for v in values),
            'missing_submissions': sum(v['missing_submissions'] for v in values),
            'skipped_extraction_failed': sum(v['skipped_extraction_failed'] for v in values),
            'extraction_failed_instances': [v['instance'] for v in values if v['status'] == 'extraction_failed'],
            'truncated': sum(v['truncated'] for v in values), 'instances': values})
        assert result['correct'] == sum(v['correct'] for v in values)
        result['instance_macro_accuracy'] = statistics.mean(v['accuracy'] for v in values)
        result['mean_instance_balanced_accuracy'] = statistics.mean(v['balanced_accuracy'] for v in values)
        result['evaluated_questions'] = result['classification_calls']
        result['accuracy_after_successful_extraction'] = (
            result['correct'] / result['evaluated_questions'] if result['evaluated_questions'] else None)
        result['extraction_calls'] = len(list((self.root / condition).glob('instances/M*/extraction/calls/*/status.json')))
        result['extraction_calls'] += len(list((self.root / condition).glob('instances/M*/extraction/request.json')))
        save(self.root / condition / 'metrics.json', result)
        return result

    def audit_all(self):
        checked = calls = 0
        for condition in CONDITIONS:
            self.condition = condition
            for i in range(1, 13):
                self.instance = f'M{i:02d}'
                source = self.data / 'instances' / self.instance
                folder = self.root / condition / 'instances' / self.instance
                assert sha(folder / 'provenance/actors20.jsonl') == sha(source / 'training20/trajectories.jsonl')
                state = read_json(folder / 'INSTANCE_STATE.json')
                if state['status'] == 'extraction_failed':
                    assert read_json(folder / 'EXTRACTION_STATE.json')['status'] == 'failed'
                    assert not list((folder / 'case_ledger').glob('*.json'))
                    checked += 30
                    continue
                skill = folder / 'SKILL.md'
                if condition != 'direct20':
                    assert sha(skill) == read_json(folder / 'EXTRACTION_STATE.json')['skill_sha256']
                    if condition == 'qwen_skill':
                        extraction = folder / 'extraction'
                        request = completion_payload('Qwen3-4B', induction_messages(
                            (folder / 'provenance/actors20.jsonl').read_text(encoding='utf-8')),
                            self.extraction_max_tokens, enable_thinking=True, temperature=.6, top_p=.95)
                        assert read_json(extraction / 'request.json') == request
                        raw = read_json(extraction / 'raw_response.json'); self.validate_extraction_runtime(raw)
                        _, final, unclosed = split_save(extraction, raw)
                        assert not unclosed and skill.read_bytes() == final.encode('utf-8')
                    else:
                        run_manifest = folder / 'extraction/run_manifest.json'
                        if run_manifest.exists() and read_json(run_manifest).get('method') == 'Trace2Skill_upstream_prompts_mail_minimal_v1':
                            from mail_trace2skill_upstream import audit_instance
                            audit_instance(folder, folder / 'provenance/actors20.jsonl')
                        else:
                            # Read-only compatibility for completed historical runs and offline fixtures.
                            from mail_trace2skill.core import load_prepared
                            load_prepared(folder / 'prepared')
                            assert sha(folder / 'prepared/provenance/source_traces.jsonl') == sha(folder / 'provenance/actors20.jsonl')
                            assert sha(skill) == sha(folder / 'extraction/working_skill/SKILL.md')
                policy = read_json(source / 'author/policy.json')
                answers = {r['id']: r for r in read_json(source / 'test30/author/answer_key.json')['answers']}
                questions = map(json.loads, (source / 'test30/public/questions.jsonl').read_text(encoding='utf-8').splitlines())
                for q in questions:
                    qid = q['id']; answer = answers[qid]
                    assert classify(answer['features'], policy) == answer['correct_label']
                    context = folder / 'provenance/actors20.jsonl' if condition == 'direct20' else skill
                    options = self.options(folder, q, answer['correct_label'], context)
                    ledger = read_json(folder / 'case_ledger' / (qid + '.json'))
                    assert ledger['status'] == 'complete' and ledger['attempt'] == 1
                    for name, digest in ledger['file_sha256'].items():
                        assert sha(options.out / name) == digest
                    request = self.expected_request(options, q['initial_observation'])
                    self.audit_case(options, request, q, answer['correct_label'], ledger['result'])
                    calls += 1; checked += 1
                for p in (folder / 'extraction').glob('calls/*/raw_response.json'):
                    raw = read_json(p); self.validate_extraction_runtime(raw); split_save(p.parent, raw)
        assert checked == 1080
        receipt = {'passed': True, 'audited_at': now(), 'test_slots_checked': checked,
                   'classification_calls': calls, 'first_outputs_preserved': True,
                   'one_call_per_test_no_retries': True, 'instance_contexts_isolated': True,
                   'raw_final_actions_verified': True, 'native_reasoning_kept_separate': True,
                   'note': 'Skipped slots are extraction failures, not model submissions. '
                           'Skill semantic correctness is not asserted.'}
        save(self.root / 'LOCAL_AUDIT.json', receipt)
        return receipt

    def execute(self):
        results = []
        for condition in CONDITIONS:
            self.condition = condition
            for i in range(1, 13):
                self.instance = f'M{i:02d}'
                self.instance_run()
            results.append(self.condition_summary(condition))
        self.progress(status='auditing', phase='audit', current='offline verification')
        audit = self.audit_all()
        baseline_metrics = read_json(self.baseline / 'metrics.json')
        header = ['# Boolean12：四组对照', '', '全部使用 thinking；每个实例独立处理。', '',
                  '| 条件 | 正确/实际测试题数 | 准确率 | 测试调用 | 未提交 | 提取失败跳过 | 提取调用 |',
                  '|---|---:|---:|---:|---:|---:|---:|',
                  f"| 原规则（先前完整运行） | {baseline_metrics['correct']}/360 | {baseline_metrics['accuracy']:.2%} | 360 | {baseline_metrics['missing']} | 0 | 0 |"]
        for item in results:
            accuracy = item['accuracy_after_successful_extraction']
            rendered_accuracy = f'{accuracy:.2%}' if accuracy is not None else '无成功抽取实例'
            header.append(f"| {item['condition']} | {item['correct']}/{item['evaluated_questions']} | {rendered_accuracy} | "
                          f"{item['classification_calls']} | {item['missing_submissions']} | "
                          f"{item['skipped_extraction_failed']} | {item['extraction_calls']} |")
        header += ['', '## 各实例正确数（每组30题）', '',
                   '| 实例 | 原规则 | 20条轨迹 | Trace2Skill | Qwen一次总结 |', '|---|---:|---:|---:|---:|']
        for i in range(1, 13):
            instance = f'M{i:02d}'
            b = read_json(self.baseline / 'instances' / instance / 'metrics.json')
            values = [read_json(self.root / c / 'instances' / instance / 'metrics.json') for c in CONDITIONS]
            cells = [str(v['correct']) if v['status'] == 'complete' else '提取失败（跳过）' for v in values]
            header.append('| ' + instance + ' | ' + str(b['correct']) + ' | ' + ' | '.join(cells) + ' |')
        header += ['', '所有测试组使用冻结的同一批题。提取输入仅含本实例20条训练轨迹；无政策、测试题、答案或其他实例经验。',
                   '报告准确率时排除skill抽取失败的实例；成功抽取后的测试未提交计错。单次未固定随机种子的结果不代表稳定优劣。',
                   'Trace2Skill使用固定上游版本、最终邮件适配器、从开始启用UTF8合并；其内部有界格式修复调用单独计数。']
        (self.root / 'SUMMARY.md').write_text('\n'.join(header) + '\n', encoding='utf-8')
        save(self.root / 'results.json', {'conditions': results, 'given_policy_reference': str(self.baseline),
                                         'given_policy_metrics': baseline_metrics})
        self.progress(status='packaging', phase='archive', current='creating archive')
        archive = self.root / 'boolean12_remaining_thinking.zip'
        if archive.exists():
            # Only produced after the complete offline audit; never select or modify model outputs.
            archive.unlink()
        with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
            for p in sorted(self.root.rglob('*')):
                if p.is_file() and p.suffix not in ('.zip', '.tmp') and p.name not in ('progress.json', 'COMPLETE.json'):
                    z.write(p, p.relative_to(self.root))
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
        save(self.root / 'COMPLETE.json', {'status': 'complete', 'completed_at': now(), 'audit_passed': audit['passed'],
            'archive_name': archive.name, 'archive_sha256': sha(archive), 'archive_bytes': archive.stat().st_size})
        self.progress(status='complete', phase='complete', current='all three conditions finished')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--upstream', type=Path, default=HERE.parent / 'Trace2Skill')
    parser.add_argument('--extraction-max-tokens', type=int, default=EXTRACTION_MAX_TOKENS)
    parser.add_argument('--extraction-base-url', default=EXTRACTION_BASE_URL)
    parser.add_argument('--check-only', action='store_true')
    args = parser.parse_args()
    args.data, args.out, args.baseline, args.upstream = [p.resolve() for p in (args.data, args.out, args.baseline, args.upstream)]
    sources = check_sources(args.data)
    from mail_trace2skill_upstream import load_mail_evolver
    load_mail_evolver(args.upstream)  # Verify clean pinned upstream; zero model calls.
    health = checked_health()
    assert args.extraction_max_tokens > 0
    extraction_health = checked_extraction_health(args.extraction_base_url, args.extraction_max_tokens)
    for key in ('model_path', 'dtype', 'torch_version', 'transformers_version'):
        assert extraction_health[key] == health[key], f'Extraction/test model backend differs: {key}'
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    if args.check_only:
        cases = []; extraction_tokens = []
        for i in range(1, 13):
            source = args.data / 'instances' / f'M{i:02d}'
            actors = source / 'training20/trajectories.jsonl'
            extraction_tokens.append(token_count(tokenizer, induction_messages(actors.read_text(encoding='utf-8')),
                                                 extraction_health['max_model_len'], args.extraction_max_tokens))
            for q in map(json.loads, (source / 'test30/public/questions.jsonl').read_text(encoding='utf-8').splitlines()):
                options = SimpleNamespace(data=source / 'episodes' / q['id'], policy_mode='hidden',
                    task_instruction=source / 'test30/public/instruction.md', demonstrations=actors)
                system, policy, _, demos = build_prompt(options)
                assert not policy and demos == actors.read_text(encoding='utf-8')
                messages = [{'role': 'system', 'content': system}, {'role': 'user', 'content':
                             '初始Observation：' + json.dumps(q['initial_observation'], ensure_ascii=False)}]
                cases.append(token_count(tokenizer, messages, health['max_model_len']))
        print(json.dumps({'check_only': True, 'model_calls': 0, 'direct20_cases': len(cases),
            'direct20_prompt_tokens': [min(cases), max(cases)],
            'one_shot_prompt_tokens': [min(extraction_tokens), max(extraction_tokens)],
            'extraction_max_output_tokens': args.extraction_max_tokens,
            'test_max_output_tokens': GENERATION['max_output_tokens'],
            'extraction_gpu': extraction_health['physical_gpu_index'],
            'test_gpu': health['physical_gpu_index'],
            'extraction_max_model_len': extraction_health['max_model_len'],
            'test_max_model_len': health['max_model_len'],
            'trace2skill': 'upstream MAP/MERGE/TRANSLATION/VERIFICATION prompts; minimal mail analysis; full skill directory context',
            'conditions': list(CONDITIONS)}, ensure_ascii=False), flush=True)
        return
    import fcntl
    args.out.parent.mkdir(parents=True, exist_ok=True)
    lock = args.out.with_name(args.out.name + '.lock').open('a')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit('Another driver owns this output; no duplicate job launched')
    finalized = args.baseline / 'FINALIZED.json'
    if not finalized.exists() or not read_json(finalized).get('offline_audit_passed'):
        raise SystemExit('Given-policy baseline must finish and pass its offline audit before starting this script')
    assert read_json(finalized)['status'] == 'complete'
    assert read_json(args.baseline / 'LOCAL_AUDIT.json')['passed']
    assert read_json(args.baseline / 'progress.json')['completed'] == 360
    assert read_json(args.baseline / 'metrics.json')['model_calls'] == 360
    baseline_health = read_json(args.baseline / 'provenance/model_service_health.json')
    # A larger service context is allowed; every actual prompt reserves its output budget.
    for key in ('model', 'model_path', 'physical_gpu_index', 'cuda_visible_devices', 'dtype'):
        assert health[key] == baseline_health[key], f'Model service changed since baseline: {key}'
    for i in range(1, 13):
        p = Path('instances') / f'M{i:02d}'
        assert sha(args.baseline / p / 'provenance/questions.jsonl') == sha(args.data / p / 'test30/public/questions.jsonl')
    args.out.mkdir(parents=True, exist_ok=True)
    manifest_path = args.out / 'manifest.json'
    invariants = {'dataset_file_hashes_sha256': sha(args.data / 'FILE_HASHES.json'),
        'runner_sha256': sha(Path(__file__)), 'support_manifest_sha256': sha(SUPPORT / 'SOURCE_HASHES.json'),
        'trace2skill_method': 'Trace2Skill_upstream_prompts_mail_minimal_v1',
        'trace2skill_current_sources': {name: sha(HERE / name) for name in (
            'mail_trace2skill_upstream.py', 'mail_trace2skill/prompts/analysis_system.txt',
            'mail_trace2skill/prompts/analysis_user.txt', 'mail_trace2skill/templates/initial_SKILL.md')},
        'generation': GENERATION, 'condition_order': list(CONDITIONS), 'dataset': str(args.data),
        'extraction_generation': {**GENERATION, 'max_output_tokens': args.extraction_max_tokens},
        'extraction_base_url': args.extraction_base_url,
        'extraction_gpu_uuid': extraction_health['cuda_visible_devices'],
        'given_policy_reference': str(args.baseline), 'upstream_revision': sources['upstream_revision'],
        'model': 'Qwen3-4B', 'physical_gpu_uuid': GPU, 'planned_classification_slots': 1080,
        'planned_one_shot_extractions': 12, 'trace2skill_max_calls_per_instance': 200,
        'fresh_all12_instances': True, 'no_test_call_retries': True}
    if manifest_path.exists():
        old = read_json(manifest_path)
        assert all(old[k] == v for k, v in invariants.items()), 'Refuse to resume with changed code/data/config'
    else:
        save(manifest_path, {**invariants, 'created_at': now(), 'cwd': str(Path.cwd())})
        shutil.copytree(SUPPORT, args.out / 'provenance/support', ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        freeze(args.out / 'provenance/runner.py', Path(__file__).read_bytes())
        save(args.out / 'provenance/service_health.json', health)
        save(args.out / 'provenance/extraction_service_health.json', extraction_health)
        freeze(args.out / 'provenance/given_policy_FINALIZED.json', finalized.read_bytes())
    if (args.out / 'COMPLETE.json').exists():
        assert read_json(args.out / 'COMPLETE.json')['audit_passed']
        print('Already complete; no inference calls made', flush=True)
        return
    pipeline = Pipeline(args.data, args.out, args.baseline, args.upstream, tokenizer, health,
                        extraction_max_tokens=args.extraction_max_tokens,
                        extraction_base_url=args.extraction_base_url, extraction_health=extraction_health)
    try:
        pipeline.execute()
    except BaseException as error:
        pipeline.progress(status='stopped', phase='error', error=f'{type(error).__name__}: {error}')
        (args.out / 'STOPPED.txt').write_text(traceback.format_exc(), encoding='utf-8')
        raise


if __name__ == '__main__':
    main()
