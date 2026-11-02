"""Run the unchanged 20-trajectory condition with native thinking on 30 emails."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from bench import read_json, score, write_json
from one_step_mail import OneStepEmailEnvironment, build_prompt, run
from react_qwen import completion_payload, split_native_thinking


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--demonstrations', type=Path, required=True)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Refusing to overwrite an experiment'
    assert sha(args.demonstrations) == '62db3ca46f6006c4bad84b7d67cf5343c26a9211cb2acc8ff8b7f4a0bba16dae'
    demo_text = args.demonstrations.read_text(encoding='utf-8')
    demos = [json.loads(s) for s in demo_text.splitlines() if s.strip()]
    assert len(demos) == 20 and [x['id'] for x in demos] == [f'H{i:02d}' for i in range(1, 21)]
    data_manifest = read_json(args.data / 'manifest.json')
    assert data_manifest['question_count'] == 30
    assert sha(args.data / 'public/questions.jsonl') == data_manifest['questions_sha256'] == 'fa58d25a09f6abe470846ea97173c24d6a0e045f4c2fa1ade30042d5583e60c6'
    assert sha(args.data / 'author/answer_key.json') == data_manifest['answers_sha256']
    questions = [json.loads(s) for s in (args.data / 'public/questions.jsonl').read_text(encoding='utf-8').splitlines()]
    answers = {x['id']: x for x in read_json(args.data / 'author/answer_key.json')['answers']}
    previous = {x['id']: x for x in read_json(args.reference / 'results.json')['items']}
    assert len(questions) == len(answers) == len(previous) == 30
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as f:
        health = json.load(f)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    sources = [('questions.jsonl', args.data / 'public/questions.jsonl'),
               ('answer_key.json', args.data / 'author/answer_key.json'),
               ('dataset_manifest.json', args.data / 'manifest.json'),
               ('instruction.md', args.data / 'public/instruction.md'),
               ('demonstrations_20.jsonl', args.demonstrations),
               ('thinking_off_results.json', args.reference / 'results.json'),
               ('thinking_off_metrics.json', args.reference / 'metrics.json')]
    for name, source in sources:
        (provenance / name).write_bytes(source.read_bytes())
    write_json(provenance / 'model_service_health.json', health)
    (provenance / 'code').mkdir()
    names = ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]
    for name in names:
        (provenance / 'code' / name).write_bytes((Path(__file__).parent / name).read_bytes())
    config = {'enable_thinking': True, 'temperature': 0.6, 'top_p': 0.95,
              'effective_top_k': 20, 'max_output_tokens': 4096, 'api_timeout_seconds': 600,
              'seed': None, 'fixed_seed_supported_by_backend': False}
    write_json(args.out / 'GENERATION_CONFIG.json', config)
    manifest = {'experiment': 'direct20_holdout30_native_thinking', 'source': 'actual_model_api',
        'created_at': datetime.now(timezone.utc).isoformat(), 'model': 'Qwen3-4B',
        'physical_gpu_index': 8, 'physical_gpu_uuid': health['cuda_visible_devices'],
        'question_count': 30, 'class_counts': data_manifest['class_counts'],
        'generation': config, 'planned_model_calls': 30, 'skill_extraction_calls': 0,
        'policy_provided': False, 'skill_provided': False, 'demonstrations_count': 20,
        'one_model_call_per_email': True, 'context_reset_per_question': True,
        'retry_incorrect_answers': False, 'questions_sha256': data_manifest['questions_sha256'],
        'answers_sha256': data_manifest['answers_sha256'], 'demonstrations_sha256': sha(args.demonstrations),
        'instruction_sha256': sha(provenance / 'instruction.md'),
        'reference': str(args.reference),
        'comparison_note': 'Messages unchanged from prior direct20; thinking, sampling and output budget differ. Both skill tests used the same new generation configuration.',
        'code_sha256': {n: sha(Path(__file__).parent / n) for n in names}}
    write_json(args.out / 'manifest.json', manifest)
    write_json(args.out / 'progress.json', {'status': 'preflight', 'completed': 0, 'total': 30})
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    cases = []
    for question in questions:
        qid = question['id']
        dataset = args.out / 'inputs' / qid
        write_json(dataset / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
        write_json(dataset / 'designer/answer_key.json', {'expected_priorities': {qid: answers[qid]['correct_label']}})
        (dataset / 'public/instruction.md').write_bytes((provenance / 'instruction.md').read_bytes())
        options = argparse.Namespace(data=dataset, out=args.out / 'runs' / qid, policy_mode='hidden',
            task_instruction=dataset / 'public/instruction.md', demonstrations=args.demonstrations,
            base_url='http://127.0.0.1:18008/v1', model='Qwen3-4B', max_tokens=4096,
            timeout=600, api_key_env='MAILBENCH_API_KEY', enable_thinking=True, temperature=0.6, top_p=0.95)
        initial = OneStepEmailEnvironment(dataset).observation()
        system, policy, _, frozen_demos = build_prompt(options)
        assert policy == '' and frozen_demos == demo_text
        assert initial == read_json(args.reference / 'runs' / qid / 'initial_observation.json')
        messages = [{'role': 'system', 'content': system},
                    {'role': 'user', 'content': '初始Observation：' + json.dumps(initial, ensure_ascii=False)}]
        assert messages == read_json(args.reference / 'runs' / qid / 'conversation.json')[:2]
        tokens = len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True))
        assert tokens + 4096 <= health['max_model_len'], f'Would truncate {qid}'
        cases.append((qid, options, tokens))
    write_json(args.out / 'PREFLIGHT.json', {'all_30_messages_equal_previous_direct20': True,
        'all_20_demonstrations_preserved': True, 'no_input_truncation': True,
        'max_model_len': health['max_model_len'], 'max_output_tokens': 4096,
        'prompt_token_range': [min(x[2] for x in cases), max(x[2] for x in cases)],
        'per_case_prompt_tokens': {qid: n for qid, _, n in cases}})
    print(json.dumps({'event': 'preflight_complete', 'cases': 30, 'prompt_token_max': max(x[2] for x in cases)}), flush=True)
    rows, predictions, reasoning_inventory = [], [], []
    short = ['# 20条轨迹直接分类：thinking实际轨迹', '']
    full = ['# 20条轨迹直接分类：含完整或明确标注截断reasoning的实际轨迹', '',
            '原始输出不改写；未完成的推理不作为分类提交。', '']
    started = time.perf_counter()
    for qid, options, prompt_tokens in cases:
        write_json(args.out / 'progress.json', {'status': 'running', 'completed': len(rows), 'total': 30,
            'correct': sum(x['correct'] for x in rows), 'missing': sum(x['predicted'] == 'MISSING' for x in rows),
            'current': qid, 'current_started_at': datetime.now(timezone.utc).isoformat()})
        print(json.dumps({'event': 'question_start', 'id': qid}), flush=True)
        summary = run(options)
        p = options.out
        request = read_json(p / 'request.json')
        assert request['messages'] == read_json(args.reference / 'runs' / qid / 'conversation.json')[:2]
        assert request['chat_template_kwargs']['enable_thinking'] is True
        assert request['max_tokens'] == 4096 and request['temperature'] == 0.6 and request['top_p'] == 0.95
        assert (p / 'frozen_context.md').read_bytes() == b'' and not (p / 'frozen_skill.md').exists()
        assert sha(p / 'frozen_demonstrations.jsonl') == sha(args.demonstrations)
        source = p / 'raw_response.json'
        raw = read_json(source) if source.exists() else {}
        content = raw['choices'][0]['message']['content'] if raw else ''
        if raw:
            assert raw['local_runtime']['enable_thinking'] is True and raw['local_runtime']['physical_gpu_index'] == 8
            assert raw['usage']['prompt_tokens'] == prompt_tokens
        reasoning, final = split_native_thinking(content)
        closed = '</think>' in content
        incomplete = '<think>' in content and not closed
        if incomplete:
            reasoning, final = content.split('<think>', 1)[1], ''
            (p / 'native_thinking_incomplete.txt').write_bytes(reasoning.encode('utf-8'))
        step_rows = read_json(p / 'react_steps.json')['steps']
        step = step_rows[0] if step_rows else {}
        submitted = read_json(p / 'predictions.json')['items']
        assert len(submitted) <= 1 and summary['model_calls'] == 1
        predictions.extend(submitted)
        predicted = submitted[0]['priority'] if submitted else 'MISSING'
        row = {'id': qid, 'bits': answers[qid]['bits'], 'expected': answers[qid]['correct_label'],
            'predicted': predicted, 'correct': predicted == answers[qid]['correct_label'],
            'thinking_off_predicted': previous[qid]['predicted'], 'thought': step.get('thought'),
            'action': step.get('action'), 'observation': step.get('observation'),
            'native_thinking_characters': len(reasoning), 'thinking_block_closed': closed,
            'incomplete_native_thinking': incomplete,
            'finish_reason': raw['choices'][0]['finish_reason'] if raw else None,
            'usage': raw.get('usage'), 'run_summary': summary}
        rows.append(row)
        write_json(args.out / 'results_partial.json', {'items': rows})
        reasoning_inventory.append({'id': qid, 'reasoning_closed': closed, 'incomplete_reasoning': incomplete,
            'reasoning_characters': len(reasoning), 'raw_response_sha256': sha(source) if raw else None})
        short += [f'## {qid}', '', (p / 'react_trace.md').read_text(encoding='utf-8'), '']
        state = '已闭合' if closed else '未闭合，保留截断文本' if incomplete else '没有可分离的推理'
        full += [f'## {qid}', '', '### 初始 Observation', '', '```json',
            json.dumps(read_json(p / 'initial_observation.json'), ensure_ascii=False, indent=2), '```', '',
            f'### Native reasoning：{state}', '', '````text', reasoning or '[无]', '````', '',
            '### 最终回答', '', '````text', final or '[未产生最终回答，未推测分类]', '````', '',
            '### 记录的动作与程序返回', '', '```json',
            json.dumps({'action': row['action'], 'observation': row['observation']}, ensure_ascii=False, indent=2), '```', '']
        print(json.dumps({'event': 'question_complete', 'id': qid, 'predicted': predicted,
            'correct': row['correct'], 'finish_reason': row['finish_reason'], 'usage': row['usage']}, ensure_ascii=False), flush=True)
    metrics = score({'items': predictions}, {qid: x['correct_label'] for qid, x in answers.items()})
    metrics.update(model_calls=30, skill_extraction_calls=0,
        format_errors=sum(x['run_summary']['format_errors'] for x in rows),
        runner_errors=sum('runner_error' in x['run_summary'] for x in rows),
        native_thinking_closed_count=sum(x['thinking_block_closed'] for x in rows),
        truncated_response_count=sum(x['finish_reason'] == 'length' for x in rows),
        elapsed_seconds=round(time.perf_counter() - started, 3))
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'results.json', {'items': rows})
    write_json(args.out / 'predictions.json', {'items': predictions})
    write_json(args.out / 'REASONING_EXPORT.json', {'items': reasoning_inventory})
    write_json(args.out / 'verification.json', {'actual_classification_calls': 30, 'skill_extraction_calls': 0,
        'same_30_emails_and_original_20_trajectories': True, 'same_messages_as_previous_direct20': True,
        'true_policy_and_skills_not_supplied': True, 'context_reset_per_question': True,
        'one_model_call_per_case': True, 'all_native_thinking_responses_on_gpu8': True,
        'no_input_truncation': True, 'no_retries_or_manual_corrections': True})
    (args.out / 'TRAJECTORIES_30.md').write_text('\n'.join(short), encoding='utf-8')
    (args.out / 'TRAJECTORIES_WITH_REASONING_30.md').write_text('\n'.join(full), encoding='utf-8')
    old_metrics = read_json(args.reference / 'metrics.json')
    fixed = [x['id'] for x in rows if x['correct'] and not previous[x['id']]['correct']]
    regressed = [x['id'] for x in rows if not x['correct'] and previous[x['id']]['correct']]
    lines = ['# 原20条轨迹直接分类：thinking重测30题', '',
        '仅提供原H01–H20人工轨迹和通用事实说明；不提供真实规则或skill，不做skill提取。每题独立一次模型调用。', '',
        'thinking=true，temperature=0.6，top_p=0.95，后端top_k=20，max_tokens=4096；采样未固定seed。', '',
        f"正确{metrics['correct']}/30（{metrics['accuracy']:.2%}）；标签判错{metrics['submitted']-metrics['correct']}题，未提交{metrics['missing']}题，输出预算截断{metrics['truncated_response_count']}条。未提交按错误计分。", '',
        '| 直接提供20条轨迹 | 正确数 | 准确率 |', '| --- | --- | --- |',
        f"| 原非thinking配置，历史结果 | {old_metrics['correct']}/30 | {old_metrics['accuracy']:.2%} |",
        f"| 本次thinking配置 | {metrics['correct']}/30 | {metrics['accuracy']:.2%} |", '',
        '历史非thinking配置使用temperature=0、max_tokens=512；消息和邮件不变，生成配置同时改变thinking、采样和输出上限，不能把差异单独归因于thinking开关。', '',
        f"修正历史错误：{', '.join(fixed) or '无'}；新增错误：{', '.join(regressed) or '无'}。", '',
        '| 题号 | abcdef | 正确标签 | 原非thinking提交 | 本次thinking提交 |', '| --- | --- | --- | --- | --- |']
    for x in rows:
        lines.append(f"| {x['id']} | {x['bits']} | {x['expected']} | {x['thinking_off_predicted']} | {x['predicted']} |")
    lines += ['', 'TRAJECTORIES_WITH_REASONING_30.md包含逐题完整或标注截断的reasoning；各题raw_response.json保存原始输出。未闭合reasoning另存native_thinking_incomplete.txt，不从中补写动作。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    write_json(args.out / 'progress.json', {'status': 'complete', 'completed': 30, 'total': 30,
        'correct': metrics['correct'], 'missing': metrics['missing']})
    archive = args.out / 'holdout30_direct20_thinking.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(args.out.rglob('*')):
            if p.is_file() and p != archive:
                z.write(p, p.relative_to(args.out).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
    print(json.dumps({'event': 'complete', 'metrics': metrics, 'archive_sha256': sha(archive),
        'archive_bytes': archive.stat().st_size}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
