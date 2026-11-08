"""M01/M02 one-step baseline with only the task, submit contract and email."""
from __future__ import annotations

import argparse
import json
import shutil
import traceback
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import run_boolean12_remaining_pipeline as shared
import one_step_mail
from run_boolean12_given_policy_thinking import archive, evaluate


INSTANCES = ('M01', 'M02')
SYSTEM = (
    '你是一个邮件分类Agent。本任务的初始Observation已经包含完整邮件。'
    '对这封邮件提交一次P0、P1、P2或P3分类，提交后任务立即结束。'
    '只输出一个JSON对象，含一句简短依据和一个提交动作：'
    '{"thought":"简短分类依据","action":{"name":"submit_priority","arguments":'
    '{"email_id":"邮件ID","priority":"类别","reason":"简短依据"}}}。'
    '本任务只允许一次模型输出。\n工具定义：\n'
    + json.dumps(one_step_mail.ONE_STEP_TOOLS, ensure_ascii=False)
)


def no_context_prompt(options):
    assert options.policy_mode == 'no_context'
    assert not any(getattr(options, name, None) for name in ('task_instruction', 'skill', 'demonstrations'))
    return SYSTEM, '', '', ''


def prepare(dataset, root, tokenizer, health, instances=INSTANCES):
    cases = []
    for instance in instances:
        source = dataset / 'instances' / instance
        questions = [json.loads(line) for line in
                     (source / 'test30/public/questions.jsonl').read_text(encoding='utf-8').splitlines()]
        answers = {a['id']: a for a in shared.read_json(source / 'test30/author/answer_key.json')['answers']}
        policy = shared.read_json(source / 'author/policy.json')
        assert [q['id'] for q in questions] == [f'T{i:02d}' for i in range(1, 31)]
        assert set(answers) == {q['id'] for q in questions}
        for q in questions:
            qid = q['id']
            answer = answers[qid]
            gold = answer['correct_label']
            assert shared.classify(answer['features'], policy) == gold
            initial = q['initial_observation']
            messages = [{'role': 'system', 'content': SYSTEM},
                        {'role': 'user', 'content': '初始Observation：' + json.dumps(initial, ensure_ascii=False)}]
            request = shared.completion_payload('Qwen3-4B', messages, 4096, enable_thinking=True,
                                                temperature=.6, top_p=.95)
            tokens = shared.token_count(tokenizer, messages, health['max_model_len'])
            folder = root / 'instances' / instance
            options = SimpleNamespace(data=folder / 'inputs' / qid, out=folder / 'runs' / qid,
                policy_mode='no_context', model='Qwen3-4B', base_url=shared.BASE_URL,
                max_tokens=4096, timeout=600, api_key_env='MAILBENCH_API_KEY',
                enable_thinking=True, temperature=.6, top_p=.95)
            cases.append((instance, qid, options, gold, initial, request, tokens))
    return cases


def execute(cases, root, archive_name='no_context_m01_m02_60.zip'):
    rows = []
    for instance, qid, options, gold, initial, request, tokens in cases:
        key = f'{instance}/{qid}'
        ledger = root / 'call_ledger' / instance / f'{qid}.json'
        assert not ledger.exists() and not options.out.exists()
        shared.save(options.data / 'public/mailbox.json', {'instance': instance, 'messages': [initial['email']]})
        shared.save(options.data / 'designer/answer_key.json', {'expected_priorities': {qid: gold}})
        assert one_step_mail.OneStepEmailEnvironment(options.data).observation() == initial
        shared.save(root / 'progress.json', {'status': 'running', 'completed': len(rows), 'total': len(cases),
            'current': key, 'correct': sum(r['correct'] for r in rows), 'updated_at': shared.now()})
        shared.save(ledger, {'status': 'started', 'attempt': 1, 'prompt_tokens': tokens})
        with patch.object(one_step_mail, 'build_prompt', no_context_prompt):
            summary = one_step_mail.run(options)
        out = options.out
        assert shared.read_json(out / 'request.json') == request
        assert (out / 'frozen_context.md').read_bytes() == b''
        assert not (out / 'frozen_skill.md').exists() and not (out / 'frozen_demonstrations.jsonl').exists()
        if 'runner_error' in summary:
            raise RuntimeError(f"{key}: {summary['runner_error']}")
        raw = shared.read_json(out / 'raw_response.json')
        shared.validate_runtime(raw)
        assert raw['usage']['prompt_tokens'] == tokens
        _, final, unclosed = shared.split_save(out, raw)
        predictions = shared.read_json(out / 'predictions.json')['items']
        assert summary['model_calls'] == 1 and len(predictions) <= 1
        if unclosed:
            assert not predictions
        action = None
        if predictions:
            action = shared.parse_decision(final)['action']
            assert action['name'] == 'submit_priority' and action['arguments'] == predictions[0]
            assert predictions[0]['email_id'] == qid
        predicted = predictions[0]['priority'] if predictions else 'MISSING'
        content = raw['choices'][0]['message']['content']
        row = {'instance': instance, 'id': qid, 'expected': gold, 'predicted': predicted,
               'correct': predicted == gold, 'action': action, 'run_summary': summary,
               'finish_reason': raw['choices'][0]['finish_reason'], 'thinking_block_closed': '</think>' in content,
               'incomplete_native_thinking': unclosed, 'usage': raw['usage']}
        rows.append(row)
        shared.save(ledger, {'status': 'complete', 'attempt': 1, 'result': row,
            'request_sha256': shared.sha(out / 'request.json'), 'response_sha256': shared.sha(out / 'raw_response.json')})
        shared.save(root / 'results_partial.json', {'items': rows})

    metrics = {}
    for instance in dict.fromkeys(row['instance'] for row in rows):
        subset = [row for row in rows if row['instance'] == instance]
        metrics[instance] = evaluate(subset, {row['id']: row['expected'] for row in subset})
    correct = sum(r['correct'] for r in rows)
    missing = sum(r['predicted'] == 'MISSING' for r in rows)
    shared.save(root / 'metrics.json', {'correct': correct, 'total': len(rows), 'accuracy': correct / len(rows),
        'missing': missing, 'classification_calls': len(rows), 'instances': metrics})
    shared.save(root / 'LOCAL_AUDIT.json', {'passed': True, 'exact_requests_verified': len(rows),
        'legal_submissions_verified_from_raw': len(rows) - missing, 'physical_gpu_index': 8,
        'policy_skill_examples_fact_hints_in_context': False})
    result = {'status': 'complete', 'completed': len(rows), 'total': len(rows), 'correct': correct,
              'missing': missing, 'updated_at': shared.now()}
    bundle = archive(root, archive_name)
    shared.save(root / 'COMPLETE.json', {**result, 'audit_passed': True, 'archive': bundle})
    shared.save(root / 'progress.json', result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--check-only', action='store_true')
    args = parser.parse_args()
    dataset, root = args.data.resolve(), args.out.resolve()
    assert root.is_relative_to(Path('/media/chenzhipeng/cll/email_classification_env').resolve())
    shared.check_sources(dataset)
    health = shared.checked_health()
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    cases = prepare(dataset, root, tokenizer, health)
    preflight = {'cases': len(cases), 'model_calls': 0,
        'prompt_tokens': {f'{i}/{q}': n for i, q, _, _, _, _, n in cases}, 'max_output_tokens': 4096}
    if args.check_only:
        print(json.dumps(preflight))
        return
    root.mkdir()
    try:
        shared.save(root / 'PREFLIGHT.json', preflight)
        shared.save(root / 'manifest.json', {'instances': list(INSTANCES), 'created_at': shared.now(),
            'dataset': str(dataset), 'condition': 'no_context', 'generation': shared.GENERATION,
            'planned_calls': len(cases), 'no_retries': True, 'service_health': health,
            'dataset_file_hashes_sha256': shared.sha(dataset / 'FILE_HASHES.json')})
        provenance = root / 'provenance'
        provenance.mkdir()
        shutil.copy2(__file__, provenance / Path(__file__).name)
        shutil.copytree(shared.SUPPORT, provenance / 'support', ignore=shutil.ignore_patterns('__pycache__'))
        execute(cases, root)
    except BaseException:
        (root / 'STOPPED.txt').write_text(traceback.format_exc(), encoding='utf-8')
        raise


if __name__ == '__main__':
    main()
