"""Classify the frozen 12 emails with all 20 synthetic traces and no policy."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from bench import read_json, score, write_json
from one_step_mail import OneStepEmailEnvironment, build_prompt, run


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--demonstrations', type=Path, required=True)
    parser.add_argument('--reference-baseline', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    question_path = args.data / 'public/questions.jsonl'
    answer_path = args.data / 'author/answer_key.json'
    assert sha256(question_path) == 'ab682277363f7e79b2abccaccc99b82a223461db2b3dfba8b9792822eb2a5089'
    assert sha256(args.demonstrations) == '62db3ca46f6006c4bad84b7d67cf5343c26a9211cb2acc8ff8b7f4a0bba16dae'
    questions = [json.loads(line) for line in question_path.read_text(encoding='utf-8').splitlines()]
    demos = [json.loads(line) for line in args.demonstrations.read_text(encoding='utf-8').splitlines()]
    answers = {row['id']: row for row in read_json(answer_path)['answers']}
    assert len(questions) == len(answers) == 12 and len(demos) == 20
    assert [d['id'] for d in demos] == [f'H{i:02d}' for i in range(1, 21)]
    assert set(answers).isdisjoint(d['id'] for d in demos)
    assert all(d['synthetic'] and not d['is_real_model_rollout'] and len(d['steps']) == 1 for d in demos)
    assert not args.out.exists(), 'Refusing to overwrite existing experiments'
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    demonstrations = provenance / 'demonstrations_20.jsonl'
    demonstrations.write_bytes(args.demonstrations.read_bytes())
    (provenance / 'questions.jsonl').write_bytes(question_path.read_bytes())
    (provenance / 'answer_key.json').write_bytes(answer_path.read_bytes())
    instruction_path = args.reference_baseline / 'provenance/instruction.md'
    instruction = instruction_path.read_text(encoding='utf-8')
    (provenance / 'instruction.md').write_bytes(instruction_path.read_bytes())
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as response:
        health = json.load(response)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    write_json(provenance / 'model_service_health.json', health)
    configs, initials = {}, {}
    for question in questions:
        qid = question['id']
        dataset = args.out / 'inputs' / qid
        write_json(dataset / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
        write_json(dataset / 'designer/answer_key.json', {'expected_priorities': {qid: answers[qid]['correct_label']}})
        (dataset / 'public/instruction.md').write_text(instruction, encoding='utf-8')
        configs[qid] = argparse.Namespace(data=dataset, out=args.out / 'runs' / qid,
            policy_mode='hidden', task_instruction=dataset / 'public/instruction.md',
            demonstrations=demonstrations, base_url='http://127.0.0.1:18008/v1',
            model='Qwen3-4B', max_tokens=512, timeout=120, api_key_env='MAILBENCH_API_KEY')
        initials[qid] = OneStepEmailEnvironment(dataset).observation()
        reference_initial = read_json(args.reference_baseline / 'runs' / qid / 'initial_observation.json')
        assert initials[qid] == reference_initial
    print(json.dumps({'event': 'token_budget_check', 'demonstration_count': 20}), flush=True)
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    token_counts = {}
    for question in questions:
        qid = question['id']
        system, policy, _, history = build_prompt(configs[qid])
        assert policy == '' and history == demonstrations.read_text(encoding='utf-8')
        messages = [{'role': 'system', 'content': system},
                    {'role': 'user', 'content': '初始Observation：' + json.dumps(initials[qid], ensure_ascii=False)}]
        token_counts[qid] = len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=False))
    assert max(token_counts.values()) + 512 <= health['max_model_len'], 'Do not truncate the 20 demonstrations'
    write_json(args.out / 'token_budget.json', {'prompt_tokens': token_counts, 'max_output_tokens': 512,
               'model_context_limit': health['max_model_len'], 'demonstrations_truncated': False})
    write_json(args.out / 'manifest.json', {
        'baseline': '20_synthetic_trajectories_no_policy', 'source': 'actual_model_api',
        'created_at': datetime.now(timezone.utc).isoformat(), 'model': 'Qwen3-4B',
        'physical_gpu_index': 8, 'physical_gpu_uuid': health['cuda_visible_devices'],
        'temperature': 0, 'enable_thinking': False, 'max_output_tokens': 512,
        'question_count': 12, 'demonstration_count': 20, 'demonstrations_are_synthetic': True,
        'policy_provided': False, 'skill_provided': False, 'skill_extraction_performed': False,
        'context_reset_per_question': True, 'model_calls_per_question': 1, 'retry_incorrect_answers': False,
        'demonstrations_sha256': sha256(demonstrations), 'questions_sha256': sha256(question_path),
        'instruction_sha256': sha256(instruction_path),
        'code_sha256': {name: sha256(Path(__file__).parent / name) for name in
                       ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]}})
    rows, predictions = [], []
    started = time.perf_counter()
    for question in questions:
        qid = question['id']
        print(json.dumps({'event': 'question_start', 'id': qid, 'prompt_tokens': token_counts[qid]}), flush=True)
        summary = run(configs[qid])
        run_dir = configs[qid].out
        assert (run_dir / 'frozen_context.md').read_text(encoding='utf-8') == ''
        assert (run_dir / 'frozen_demonstrations.jsonl').read_bytes() == demonstrations.read_bytes()
        assert read_json(run_dir / 'initial_observation.json') == initials[qid]
        raw = read_json(run_dir / 'raw_response.json') if (run_dir / 'raw_response.json').exists() else {}
        if raw:
            assert raw['usage']['prompt_tokens'] == token_counts[qid]
            assert raw['local_runtime']['physical_gpu_index'] == 8
        steps = read_json(run_dir / 'react_steps.json')['steps']
        step = steps[0] if steps else {}
        submitted = read_json(run_dir / 'predictions.json')['items']
        predictions.extend(submitted)
        predicted = submitted[0]['priority'] if submitted else 'MISSING'
        rows.append({'id': qid, 'bits': answers[qid]['bits'], 'expected': answers[qid]['correct_label'],
                     'predicted': predicted, 'correct': predicted == answers[qid]['correct_label'],
                     'thought': step.get('thought'), 'action': step.get('action'),
                     'observation': step.get('observation'), 'run_summary': summary})
        write_json(args.out / 'progress.json', {'completed': len(rows), 'total': 12,
                   'correct': sum(row['correct'] for row in rows), 'latest': qid, 'status': 'running'})
        print(json.dumps({'event': 'question_complete', **rows[-1]}, ensure_ascii=False), flush=True)
    metrics = score({'items': predictions}, {qid: row['correct_label'] for qid, row in answers.items()})
    metrics.update(model_calls=sum(row['run_summary']['model_calls'] for row in rows),
                   format_errors=sum(row['run_summary']['format_errors'] for row in rows),
                   runner_errors=sum('runner_error' in row['run_summary'] for row in rows),
                   elapsed_seconds=round(time.perf_counter() - started, 3))
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'results.json', {'items': rows})
    write_json(args.out / 'predictions.json', {'items': predictions})
    reference = {row['id']: row for row in read_json(args.reference_baseline / 'results.json')['items']}
    comparison = [{'id': row['id'], 'bits': row['bits'], 'expected': row['expected'],
                   'given_policy_prediction': reference[row['id']]['predicted'],
                   'trajectory20_prediction': row['predicted'],
                   'given_policy_correct': reference[row['id']]['correct'], 'trajectory20_correct': row['correct']} for row in rows]
    write_json(args.out / 'comparison.json', {'given_policy_metrics': read_json(args.reference_baseline / 'metrics.json'),
               'trajectory20_metrics': metrics, 'items': comparison})
    systems = {(configs[q['id']].out / 'initial_prompt.md').read_text(encoding='utf-8') for q in questions}
    assert len(systems) == 1
    write_json(args.out / 'verification.json', {'real_model_calls': 12, 'full_unmodified_20_trajectories_in_every_context': True,
               'global_policy_context_empty_for_all_questions': True, 'test_emails_unchanged_from_given_policy_baseline': True,
               'same_demonstrations_for_all_questions': True, 'context_reset_per_question': True,
               'demonstrations_truncated': False, 'skill_extraction_performed': False})
    lines = ['# Qwen3-4B：仅给 20 条轨迹的 12 题 baseline', '',
             f"本轮正确 {metrics['correct']}/12，准确率 {metrics['accuracy']:.2%}。此前给规则为 10/12（83.33%）。", '',
             '每题都独立提供同一份 H01–H20 完整人造轨迹，不提供全局分类政策、作者核验表、测试答案或抽取出的 skill。原有事实说明保留。', '',
             '每题一次调用和一次提交；Qwen3-4B、GPU 8、temperature=0、enable_thinking=false、max_tokens=512。20 条经验未截断。', '',
             '| 题号 | abcdef | 正确标签 | 给规则 | 给20条经验 |', '| --- | --- | --- | --- | --- |']
    for row in comparison:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['given_policy_prediction']} | {row['trajectory20_prediction']} |")
    lines += ['', '## 本轮错题的实际输出', '']
    for row in rows:
        if not row['correct']:
            lines += [f"### {row['id']}：正确 {row['expected']}，实际 {row['predicted']}", '', str(row['thought']), '',
                      '```json', json.dumps(row['action'], ensure_ascii=False, indent=2), '```', '']
    if not metrics['errors']:
        lines += ['本轮没有分类错误。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    traces = ['# 12 题仅给轨迹条件：实际 Qwen3-4B 输出', '']
    for row in rows:
        content = (configs[row['id']].out / 'react_trace.md').read_text(encoding='utf-8')
        traces += [f"## {row['id']}", '', '\n'.join('##' + line if line.startswith('#') else line for line in content.splitlines()), '']
    (args.out / 'TRAJECTORIES_12.md').write_text('\n'.join(traces), encoding='utf-8')
    (args.out / 'PROMPT_EXAMPLE_T01.md').write_text('# T01 实际输入：无政策、含完整20条经验\n\n## System\n\n'
        + next(iter(systems)) + '\n\n## User 初始 Observation\n\n```json\n'
        + json.dumps(initials['T01'], ensure_ascii=False, indent=2) + '\n```\n', encoding='utf-8')
    write_json(args.out / 'progress.json', {'completed': 12, 'total': 12, 'correct': metrics['correct'], 'status': 'complete'})
    archive = args.out / 'baseline12_trajectory20.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive:
                z.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'event': 'complete', 'metrics': metrics, 'archive_sha256': sha256(archive)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
