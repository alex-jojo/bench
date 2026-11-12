"""Rerun the original-rule 30-email baseline with native Qwen3 thinking enabled."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from bench import RUNTIME_FILES
from bench import read_json, score, write_json
from one_step_mail import OneStepEmailEnvironment, build_prompt, run


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Refusing to overwrite previous runs'
    data_manifest = read_json(args.data / 'manifest.json')
    assert data_manifest['question_count'] == 30
    assert sha(args.data / 'public/questions.jsonl') == data_manifest['questions_sha256']
    assert sha(args.data / 'author/policy.md') == 'be55d44e8665eb49368a047707745fb457b298bb798287b39f13927c3c7b092f'
    questions = [json.loads(line) for line in (args.data / 'public/questions.jsonl').read_text(encoding='utf-8').splitlines()]
    answers = {row['id']: row for row in read_json(args.data / 'author/answer_key.json')['answers']}
    previous = {row['id']: row for row in read_json(args.reference / 'results.json')['items']}
    assert len(questions) == len(answers) == len(previous) == 30
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    for dest, source in [('questions.jsonl', args.data / 'public/questions.jsonl'),
                         ('answer_key.json', args.data / 'author/answer_key.json'),
                         ('policy.md', args.data / 'author/policy.md'),
                         ('instruction.md', args.data / 'public/instruction.md'),
                         ('thinking_off_metrics.json', args.reference / 'metrics.json'),
                         ('thinking_off_results.json', args.reference / 'results.json')]:
        (provenance / dest).write_bytes(source.read_bytes())
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as response:
        health = json.load(response)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    write_json(provenance / 'model_service_health.json', health)
    model_card = Path(health['model_path']) / 'README.md'
    if model_card.exists():
        (provenance / 'Qwen3-4B_MODEL_CARD.md').write_bytes(model_card.read_bytes())
    (provenance / 'code').mkdir()
    names = [*RUNTIME_FILES, Path(__file__).name]
    for name in names:
        (provenance / 'code' / name).write_bytes((Path(__file__).parent / name).read_bytes())
    server_source = Path(__file__).resolve().parents[1] / 'qwen3_runtime/serve_qwen3.py'
    (provenance / 'code/serve_qwen3.py').write_bytes(server_source.read_bytes())
    (provenance / 'code/gpu_device.py').write_bytes(server_source.with_name('gpu_device.py').read_bytes())
    config = {'enable_thinking': True, 'temperature': 0.6, 'top_p': 0.95,
              'effective_top_k': 20, 'top_k_fixed_by_backend': True,
              'max_output_tokens': 4096, 'api_timeout_seconds': 600,
              'seed': None, 'fixed_seed_supported_by_backend': False}
    write_json(args.out / 'GENERATION_CONFIG.json', config)
    write_json(args.out / 'manifest.json', {
        'experiment': 'original_policy_holdout30_native_thinking', 'source': 'actual_model_api',
        'created_at': datetime.now(timezone.utc).isoformat(), 'model': 'Qwen3-4B',
        'physical_gpu_index': 8, 'physical_gpu_uuid': health['cuda_visible_devices'],
        'generation': config, 'question_count': 30, 'class_counts': data_manifest['class_counts'],
        'one_model_call_per_email': True, 'one_final_submission_per_email': True,
        'context_reset_per_question': True, 'skill_or_demos_provided': False,
        'retry_incorrect_answers': False, 'new_skill_extraction_calls': 0,
        'comparison_type': 'thinking configuration versus prior greedy non-thinking configuration; not a single-switch causal comparison',
        'changes_from_reference': ['enable_thinking false to true', 'temperature 0 to 0.6 and top_p 0.95', 'max_output_tokens 512 to 4096'],
        'unchanged': ['original_policy_text', 'all_30_emails', 'system_and_user_message_text', 'grading_rule', 'model_service'],
        'questions_sha256': data_manifest['questions_sha256'], 'policy_sha256': sha(provenance / 'policy.md'),
        'code_sha256': {name: sha(Path(__file__).parent / name) for name in names},
        'server_code_sha256': sha(server_source)})
    rows, predictions = [], []
    started = time.perf_counter()
    for question in questions:
        qid = question['id']
        dataset = args.out / 'inputs' / qid
        write_json(dataset / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
        write_json(dataset / 'designer/answer_key.json', {'expected_priorities': {qid: answers[qid]['correct_label']}})
        (dataset / 'public/instruction.md').write_bytes((provenance / 'instruction.md').read_bytes())
        (dataset / 'designer/policy.md').write_bytes((provenance / 'policy.md').read_bytes())
        options = argparse.Namespace(data=dataset, out=args.out / 'runs' / qid, policy_mode='given',
            task_instruction=dataset / 'public/instruction.md', base_url='http://127.0.0.1:18008/v1',
            model='Qwen3-4B', max_tokens=4096, timeout=600, api_key_env='MAILBENCH_API_KEY',
            enable_thinking=True, temperature=0.6, top_p=0.95)
        initial = OneStepEmailEnvironment(dataset).observation()
        assert initial == read_json(args.reference / 'runs' / qid / 'initial_observation.json')
        assert build_prompt(options)[0] == (args.reference / 'runs' / qid / 'initial_prompt.md').read_text(encoding='utf-8')
        write_json(args.out / 'progress.json', {'status': 'running', 'completed': len(rows), 'total': 30,
                   'correct': sum(row['correct'] for row in rows), 'current': qid,
                   'current_started_at': datetime.now(timezone.utc).isoformat()})
        print(json.dumps({'event': 'question_start', 'id': qid}), flush=True)
        summary = run(options)
        run_dir = options.out
        request = read_json(run_dir / 'request.json')
        assert request['messages'] == read_json(args.reference / 'runs' / qid / 'conversation.json')[:2]
        assert request['chat_template_kwargs']['enable_thinking'] is True
        assert request['temperature'] == 0.6 and request['top_p'] == 0.95 and request['max_tokens'] == 4096
        raw = read_json(run_dir / 'raw_response.json') if (run_dir / 'raw_response.json').exists() else {}
        if raw:
            assert raw['local_runtime']['enable_thinking'] is True
            assert raw['local_runtime']['physical_gpu_index'] == 8
        steps = read_json(run_dir / 'react_steps.json')['steps']
        step = steps[0] if steps else {}
        submitted = read_json(run_dir / 'predictions.json')['items']
        predictions.extend(submitted)
        predicted = submitted[0]['priority'] if submitted else 'MISSING'
        reasoning_file = run_dir / 'native_thinking.txt'
        reasoning_chars = len(reasoning_file.read_text(encoding='utf-8')) if reasoning_file.exists() else 0
        row = {'id': qid, 'bits': answers[qid]['bits'], 'expected': answers[qid]['correct_label'],
               'predicted': predicted, 'correct': predicted == answers[qid]['correct_label'],
               'thinking_off_predicted': previous[qid]['predicted'],
               'thought': step.get('thought'), 'action': step.get('action'), 'observation': step.get('observation'),
               'native_thinking_characters': reasoning_chars,
               'thinking_block_closed': bool(raw) and '</think>' in raw['choices'][0]['message']['content'],
               'finish_reason': raw['choices'][0]['finish_reason'] if raw else None,
               'usage': raw.get('usage'), 'run_summary': summary}
        rows.append(row)
        write_json(args.out / 'results_partial.json', {'items': rows})
        print(json.dumps({'event': 'question_complete', 'id': qid, 'expected': row['expected'],
                          'predicted': predicted, 'correct': row['correct'], 'native_thinking_characters': reasoning_chars,
                          'finish_reason': row['finish_reason'], 'usage': row['usage']}, ensure_ascii=False), flush=True)
    expected = {qid: row['correct_label'] for qid, row in answers.items()}
    metrics = score({'items': predictions}, expected)
    fixed = [r['id'] for r in rows if r['correct'] and not previous[r['id']]['correct']]
    regressed = [r['id'] for r in rows if not r['correct'] and previous[r['id']]['correct']]
    metrics.update(model_calls=30, new_skill_extraction_calls=0,
        format_errors=sum(r['run_summary']['format_errors'] for r in rows),
        runner_errors=sum('runner_error' in r['run_summary'] for r in rows),
        native_thinking_nonempty_count=sum(r['native_thinking_characters'] > 0 for r in rows),
        native_thinking_closed_count=sum(r['thinking_block_closed'] for r in rows),
        truncated_response_count=sum(r['finish_reason'] == 'length' for r in rows),
        fixed_old_errors=fixed, new_errors=regressed, elapsed_seconds=round(time.perf_counter() - started, 3))
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'results.json', {'items': rows})
    write_json(args.out / 'predictions.json', {'items': predictions})
    write_json(args.out / 'verification.json', {'same_30_emails_and_messages_as_reference': True,
        'original_policy_unchanged': True, 'native_thinking_enabled_in_all_returned_responses': True,
        'model_gpu8_only': True, 'one_model_call_per_case': True, 'actual_model_calls': 30,
        'native_thinking_parsed_separately_from_final_action': True,
        'generation_configuration_differs_in_thinking_sampling_and_output_budget': True})
    old_metrics = read_json(args.reference / 'metrics.json')
    lines = ['# 原规则30题：native thinking配置对照', '',
             f"本轮正确{metrics['correct']}/30，准确率{metrics['accuracy']:.2%}。", '',
             '| 配置 | 正确数 | 准确率 |', '| --- | --- | --- |',
             f"| 原非thinking配置 | {old_metrics['correct']}/30 | {old_metrics['accuracy']:.2%} |",
             f"| thinking配置 | {metrics['correct']}/30 | {metrics['accuracy']:.2%} |", '',
             '两轮使用相同原规则、相同30封邮件、相同system/user消息及评分。均为一次模型调用、一次最终提交。', '',
             '本轮开启thinking，temperature=0.6，top_p=0.95，后端top_k=20，max_tokens=4096；原配置关闭thinking、temperature=0、max_tokens=512。因此这是生成配置对照，不能把差异只归因于单个开关。采样未固定seed。', '',
             f"原错误修正：{', '.join(fixed) or '无'}；新增错误：{', '.join(regressed) or '无'}。", '',
             f"原生thinking非空{metrics['native_thinking_nonempty_count']}/30，闭合{metrics['native_thinking_closed_count']}/30，截断{metrics['truncated_response_count']}条，格式错误{metrics['format_errors']}条，调用错误{metrics['runner_errors']}条。", '',
             '| 题号 | abcdef | 正确标签 | 非thinking提交 | thinking提交 |', '| --- | --- | --- | --- | --- |']
    for row in rows:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['thinking_off_predicted']} | {row['predicted']} |")
    lines += ['', '原始响应包含模型native thinking，分别保存在runs/Txx/raw_response.json和native_thinking.txt。简短Thought与最终Action保存在react_trace.md；JSON动作只从thinking结束后的最终回答解析。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    traces = ['# Thinking开启：30条实际单步分类轨迹', '', 'Thought为最终JSON中的简短依据；native thinking单独保存在每题目录。', '']
    for row in rows:
        text = (args.out / 'runs' / row['id'] / 'react_trace.md').read_text(encoding='utf-8')
        traces += [f"## {row['id']}", '', '\n'.join('##' + line if line.startswith('#') else line for line in text.splitlines()), '']
    (args.out / 'TRAJECTORIES_30.md').write_text('\n'.join(traces), encoding='utf-8')
    write_json(args.out / 'progress.json', {'status': 'complete', 'completed': 30, 'total': 30, 'correct': metrics['correct']})
    archive = args.out / 'holdout30_given_policy_thinking.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive:
                z.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'event': 'complete', 'metrics': metrics, 'archive_sha256': sha(archive)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
