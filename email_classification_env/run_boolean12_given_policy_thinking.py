"""Fresh given-policy/native-thinking baseline on all12 frozen Boolean mail tasks."""
from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from bench import classify, read_json, score, write_json
from one_step_mail import OneStepEmailEnvironment, build_prompt, run
from react_qwen import completion_payload, split_native_thinking


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path, value):
    temporary = path.with_name(path.name + '.tmp')
    write_json(temporary, value)
    temporary.replace(path)


def archive(root, filename):
    target = root / filename
    assert not target.exists()
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob('*')):
            if p.is_file() and p.suffix != '.zip':
                z.write(p, p.relative_to(root).as_posix())
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
    return {'name': filename, 'bytes': target.stat().st_size, 'sha256': sha(target)}


def evaluate(rows, expected):
    predictions = [dict(row['action']['arguments']) for row in rows if row['predicted'] != 'MISSING']
    metrics = score({'items': predictions}, expected)
    metrics.update(model_calls=len(rows), skill_extraction_calls=0,
        format_errors=sum(row['run_summary']['format_errors'] for row in rows),
        runner_errors=sum('runner_error' in row['run_summary'] for row in rows),
        thinking_closed_count=sum(row['thinking_block_closed'] for row in rows),
        unclosed_thinking_count=sum(row['incomplete_native_thinking'] for row in rows),
        truncated_response_count=sum(row['finish_reason'] == 'length' for row in rows))
    return metrics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Never overwrite or relaunch an experiment'
    dataset = args.data.resolve()
    assert read_json(dataset / 'manifest.json')['dataset'] == 'boolean12-natural-mail-suite-v2'
    assert read_json(dataset / 'OFFLINE_AUDIT.json')['passed']
    dataset_hashes = read_json(dataset / 'FILE_HASHES.json')['files']
    assert all(sha(dataset / name) == digest for name, digest in dataset_hashes.items())
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as f:
        health = json.load(f)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    for name in ['manifest.json', 'instances.json', 'FILE_HASHES.json', 'OFFLINE_AUDIT.json', 'TOKENIZER_PREFLIGHT.json']:
        (provenance / ('dataset_' + name)).write_bytes((dataset / name).read_bytes())
    write_json(provenance / 'model_service_health.json', health)
    (provenance / 'code').mkdir()
    code_names = ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]
    for name in code_names:
        (provenance / 'code' / name).write_bytes(Path(__file__).with_name(name).read_bytes())
    generation = {'enable_thinking': True, 'temperature': 0.6, 'top_p': 0.95,
        'effective_top_k': 20, 'max_output_tokens': 4096, 'api_timeout_seconds': 600,
        'seed': None, 'fixed_seed_supported_by_backend': False}
    write_json(args.out / 'GENERATION_CONFIG.json', generation)
    write_json(args.out / 'manifest.json', {'experiment': 'boolean12-v2-given-policy-native-thinking',
        'source': 'actual_model_api', 'created_at': now(), 'dataset': str(dataset),
        'launch_cwd': str(Path.cwd()), 'code_directory': str(Path(__file__).resolve().parent),
        'model': 'Qwen3-4B', 'physical_gpu_index': 8,
        'physical_gpu_uuid': health['cuda_visible_devices'], 'generation': generation,
        'instance_count': 12, 'planned_classification_calls': 360, 'skill_extraction_calls': 0,
        'policy_provided': True, 'skill_provided': False, 'demonstrations_provided': False,
        'context_reset_per_email': True, 'no_retries': True, 'fresh_m01_calls_not_historical_reuse': True,
        'dataset_file_hashes_sha256': sha(dataset / 'FILE_HASHES.json'),
        'code_sha256': {name: sha(Path(__file__).with_name(name)) for name in code_names}})
    atomic_json(args.out / 'progress.json', {'status': 'preflight', 'completed': 0, 'total': 360})
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    cases, expected_all, expected_by_instance = [], {}, {}
    for i in range(1, 13):
        instance = f'M{i:02d}'
        source = dataset / 'instances' / instance
        folder = args.out / 'instances' / instance
        prov = folder / 'provenance'
        prov.mkdir(parents=True)
        for name, p in [('questions.jsonl', source / 'test30/public/questions.jsonl'),
                        ('answer_key.json', source / 'test30/author/answer_key.json'),
                        ('instruction.md', source / 'test30/public/instruction.md'),
                        ('policy.md', source / 'test30/author/policy.md'),
                        ('policy.json', source / 'author/policy.json'),
                        ('dataset_instance_manifest.json', source / 'manifest.json')]:
            (prov / name).write_bytes(p.read_bytes())
        questions = [json.loads(s) for s in (prov / 'questions.jsonl').read_text(encoding='utf-8').splitlines()]
        answers = {a['id']: a for a in read_json(prov / 'answer_key.json')['answers']}
        policy = read_json(prov / 'policy.json')
        assert len(questions) == len(answers) == 30
        expected_by_instance[instance] = {qid: answer['correct_label'] for qid, answer in answers.items()}
        for q in questions:
            qid = q['id']; answer = answers[qid]
            assert classify(answer['features'], policy) == answer['correct_label']
            assert ''.join(map(str, (answer['features'][v] for v in 'abcdef'))) == answer['bits']
            key = instance + '/' + qid
            expected_all[key] = answer['correct_label']
            data = folder / 'inputs' / qid
            write_json(data / 'public/mailbox.json', {'instance': instance, 'messages': [q['initial_observation']['email']]})
            write_json(data / 'designer/answer_key.json', {'expected_priorities': {qid: answer['correct_label']}})
            for dest, src in [('public/instruction.md', 'instruction.md'), ('designer/policy.md', 'policy.md')]:
                p = data / dest; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes((prov / src).read_bytes())
            options = argparse.Namespace(data=data, out=folder / 'runs' / qid, policy_mode='given',
                task_instruction=data / 'public/instruction.md', model='Qwen3-4B', base_url='http://127.0.0.1:18008/v1',
                timeout=600, api_key_env='MAILBENCH_API_KEY', enable_thinking=True, temperature=0.6, top_p=0.95,
                max_tokens=4096)
            initial = OneStepEmailEnvironment(data).observation()
            assert initial == q['initial_observation']
            system, context, _, examples = build_prompt(options)
            assert context == (prov / 'policy.md').read_text(encoding='utf-8') and not examples
            messages = [{'role': 'system', 'content': system},
                        {'role': 'user', 'content': '初始Observation：' + json.dumps(initial, ensure_ascii=False)}]
            request = completion_payload('Qwen3-4B', messages, 4096, enable_thinking=True, temperature=0.6, top_p=0.95)
            tokens = len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True))
            assert tokens + 4096 <= health['max_model_len']
            cases.append({'instance': instance, 'id': qid, 'answer': answer, 'options': options,
                          'prompt_tokens': tokens, 'expected_request': request, 'policy_sha256': sha(prov / 'policy.md')})
    assert len(cases) == 360 and len(expected_all) == 360
    write_json(args.out / 'PREFLIGHT.json', {'all360_checked_before_inference': True,
        'complete_policy_and_current_mail_only': True, 'no_skill_or_demonstrations': True,
        'no_input_truncation': True, 'max_model_len': health['max_model_len'], 'output_budget': 4096,
        'prompt_token_range': [min(c['prompt_tokens'] for c in cases), max(c['prompt_tokens'] for c in cases)],
        'per_case_prompt_tokens': {c['instance'] + '/' + c['id']: c['prompt_tokens'] for c in cases}})
    print(json.dumps({'event': 'preflight_complete', 'cases': 360}), flush=True)
    started = time.perf_counter()
    rows, inventory, completed_instances, archives = [], [], [], []
    short, full = [], []
    for c in cases:
        instance, qid, options = c['instance'], c['id'], c['options']
        key = instance + '/' + qid
        in_instance = [r for r in rows if r['instance'] == instance]
        atomic_json(args.out / 'progress.json', {'status': 'running', 'completed': len(rows), 'total': 360,
            'current_instance': instance, 'current': qid, 'current_started_at': now(),
            'correct': sum(r['correct'] for r in rows), 'missing': sum(r['predicted'] == 'MISSING' for r in rows),
            'current_instance_completed': len(in_instance), 'current_instance_correct': sum(r['correct'] for r in in_instance),
            'completed_instances': completed_instances})
        # Durable start marker: an interrupted request is never silently replayed.
        ledger = args.out / 'call_ledger' / (instance + '_' + qid + '.json')
        assert not ledger.exists()
        write_json(ledger, {'status': 'started', 'key': key, 'started_at': now(), 'attempt': 1})
        print(json.dumps({'event': 'question_start', 'key': key}), flush=True)
        summary = run(options)
        folder = options.out
        assert read_json(folder / 'request.json') == c['expected_request']
        assert sha(folder / 'frozen_context.md') == c['policy_sha256']
        assert not (folder / 'frozen_skill.md').exists() and not (folder / 'frozen_demonstrations.jsonl').exists()
        raw_path = folder / 'raw_response.json'
        raw = read_json(raw_path) if raw_path.exists() else {}
        content = raw['choices'][0]['message']['content'] if raw else ''
        if raw:
            assert raw['local_runtime']['physical_gpu_index'] == 8 and raw['local_runtime']['enable_thinking'] is True
            assert raw['usage']['prompt_tokens'] == c['prompt_tokens']
        reasoning, final = split_native_thinking(content)
        incomplete = '<think>' in content and '</think>' not in content
        if incomplete:
            reasoning, final = content.split('<think>', 1)[1], ''
            (folder / 'native_thinking_incomplete.txt').write_bytes(reasoning.encode('utf-8'))
        for name, text in [('model_output.txt', content), ('separated_reasoning.txt', reasoning), ('separated_final_answer.txt', final)]:
            (folder / name).write_bytes(text.encode('utf-8'))
        steps = read_json(folder / 'react_steps.json')['steps']; step = steps[0] if steps else {}
        submitted = read_json(folder / 'predictions.json')['items']
        assert summary['model_calls'] == 1 and len(submitted) <= 1
        if incomplete: assert not submitted
        predicted = submitted[0]['priority'] if submitted else 'MISSING'
        row = {'instance': instance, 'id': qid, 'key': key, 'bits': c['answer']['bits'],
            'expected': c['answer']['correct_label'], 'predicted': predicted,
            'correct': predicted == c['answer']['correct_label'], 'thought': step.get('thought'),
            'action': step.get('action'), 'observation': step.get('observation'),
            'native_thinking_characters': len(reasoning), 'thinking_block_closed': '</think>' in content,
            'incomplete_native_thinking': incomplete, 'finish_reason': raw['choices'][0]['finish_reason'] if raw else None,
            'usage': raw.get('usage'), 'run_summary': summary}
        rows.append(row)
        inventory.append({'key': key, 'raw_response_sha256': sha(raw_path) if raw else None,
                          'request_sha256': sha(folder / 'request.json')})
        atomic_json(args.out / 'results_partial.json', {'items': rows})
        write_json(ledger, {'status': 'complete', 'key': key, 'attempt': 1,
            'completed_at': now(), 'predicted': predicted, 'finish_reason': row['finish_reason']})
        short += [f'## {key}', '', (folder / 'react_trace.md').read_text(encoding='utf-8'), '']
        fence = chr(96) * 4
        full += [f'## {key}', '', '### 初始Observation', '', fence+'json',
            json.dumps(read_json(folder / 'initial_observation.json'), ensure_ascii=False, indent=2), fence, '',
            '### Native reasoning' + ('（未闭合，截断）' if incomplete else ''), '', fence+'text', reasoning or '[无]', fence, '',
            '### 最终回答', '', fence+'text', final or '[没有最终动作，不推测标签]', fence, '',
            '### 实际动作和环境返回', '', fence+'json',
            json.dumps({'action': row['action'], 'observation': row['observation']}, ensure_ascii=False, indent=2), fence, '']
        print(json.dumps({'event': 'question_complete', 'key': key, 'expected': row['expected'],
            'predicted': predicted, 'correct': row['correct'], 'output_tokens': raw.get('usage', {}).get('completion_tokens')}, ensure_ascii=False), flush=True)
        if qid == 'T30':
            inst_rows = [r for r in rows if r['instance'] == instance]
            inst_root = args.out / 'instances' / instance
            metrics = evaluate(inst_rows, expected_by_instance[instance])
            write_json(inst_root / 'metrics.json', metrics)
            write_json(inst_root / 'results.json', {'items': inst_rows})
            (inst_root / 'TRAJECTORIES_30.md').write_text('# '+instance+'：给规则＋thinking\n\n'+'\n'.join(short), encoding='utf-8')
            (inst_root / 'OUTPUTS_30.md').write_text('# '+instance+'：完整thinking与最终提交\n\n'+'\n'.join(full), encoding='utf-8')
            short, full = [], []
            completed_instances.append({'instance': instance, 'correct': metrics['correct'], 'total': 30,
                                        'missing': metrics['missing'], 'accuracy': metrics['accuracy']})
            archives.append({'instance': instance, **archive(inst_root, instance + '_given_policy_thinking30.zip')})
            atomic_json(args.out / 'instance_scores.json', {'items': completed_instances})
            print(json.dumps({'event': 'instance_complete', **completed_instances[-1]}), flush=True)
    # Prefix IDs only for global scoring, while preserving actual per-mail actions above.
    global_rows = copy_rows_for_global_score(rows)
    metrics = evaluate(global_rows, expected_all)
    metrics.update(instance_macro_accuracy=statistics.mean(x['accuracy'] for x in completed_instances),
        mean_instance_balanced_accuracy=statistics.mean(read_json(args.out / 'instances' / x['instance'] / 'metrics.json')['balanced_accuracy'] for x in completed_instances),
        elapsed_seconds=round(time.perf_counter() - started, 3))
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'results.json', {'items': rows})
    write_json(args.out / 'OUTPUT_INVENTORY.json', {'items': inventory})
    write_json(args.out / 'INSTANCE_ARCHIVES.json', {'items': archives})
    write_json(args.out / 'verification.json', {'classification_calls': 360, 'skill_extraction_calls': 0,
        'first_outputs_no_retries': True, 'physical_gpu8_native_thinking': True,
        'all_12_frozen_policies_used_without_rewrite': True, 'no_examples_or_skills_in_context': True,
        'same_frozen_boolean12_v2_test360': True, 'fresh_m01_run': True})
    summary_lines = ['# 12实例：给真实规则＋thinking baseline', '',
        f"总计{metrics['correct']}/360（{metrics['accuracy']:.2%}），未提交{metrics['missing']}题；12实例宏平均{metrics['instance_macro_accuracy']:.2%}。", '',
        '全部为本轮新调用，包括M01。Qwen3-4B，GPU8，enable_thinking=true，temperature=0.6、top_p=0.95、后端top_k=20、max_tokens=4096，采样seed未固定。', '',
        '一封邮件独立一次调用，只给本实例政策和当前邮件；无训练示例、skill、提取、重试或人工修正。未完成推理保留，未提交计为错误。不同实例共用部分邮件素材，360题不等于360套独立政策。', '',
        '| 实例 | 正确数 | 准确率 | 未提交 | 输出截断 |', '| --- | --- | --- | --- | --- |']
    for x in completed_instances:
        m = read_json(args.out / 'instances' / x['instance'] / 'metrics.json')
        summary_lines.append(f"| {x['instance']} | {x['correct']}/30 | {x['accuracy']:.2%} | {x['missing']} | {m['truncated_response_count']} |")
    summary_lines += ['', '## 本轮全部失分', '']
    summary_lines += [f"- {r['key']}：正确{r['expected']}，实际{r['predicted']}；{r['thought']}" for r in rows if not r['correct']]
    summary_lines += ['', '逐实例OUTPUTS_30.md包含完整thinking和最终回答；runs/Txx保存原始request.json和raw_response.json。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(summary_lines), encoding='utf-8')
    atomic_json(args.out / 'progress.json', {'status': 'complete', 'completed': 360, 'total': 360,
        'correct': metrics['correct'], 'missing': metrics['missing'], 'completed_instances': completed_instances})
    receipt = archive(args.out, 'boolean12_v2_given_policy_thinking360.zip')
    print(json.dumps({'event': 'complete', 'metrics': metrics, 'archive': receipt}, ensure_ascii=False), flush=True)


def copy_rows_for_global_score(rows):
    copied = []
    for row in rows:
        out = dict(row)
        if row['action'] is not None:
            out['action'] = {**row['action'], 'arguments': {**row['action']['arguments'], 'email_id': row['key']}}
        copied.append(out)
    return copied


if __name__ == '__main__':
    main()
