"""Run the frozen 12-item, given-policy baseline with independent contexts."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from bench import classify, read_json, score, write_json
from one_step_mail import run


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--reference-data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--base-url', default='http://127.0.0.1:18008/v1')
    args = parser.parse_args()
    questions_path = args.data / 'public/questions.jsonl'
    answers_path = args.data / 'author/answer_key.json'
    questions = [json.loads(line) for line in questions_path.read_text(encoding='utf-8').splitlines()]
    answer_rows = read_json(answers_path)['answers']
    answers = {row['id']: row for row in answer_rows}
    assert len(questions) == len(answers) == 12
    assert {q['id'] for q in questions} == set(answers)
    assert sha256(questions_path) == 'ab682277363f7e79b2abccaccc99b82a223461db2b3dfba8b9792822eb2a5089'
    policy_path = args.reference_data / 'designer/policy.md'
    instruction_path = args.reference_data / 'public/instruction.md'
    policy = policy_path.read_text(encoding='utf-8')
    instruction = instruction_path.read_text(encoding='utf-8')
    canonical_policy = {
        'rules': [{'label': 'P0', 'any_of': [['a', 'b', 'c']]},
                  {'label': 'P1', 'any_of': [['a', 'b'], ['d']]},
                  {'label': 'P2', 'any_of': [['a'], ['b']]}],
        'default': 'P3', 'matching': 'first_match',
    }
    for row in answers.values():
        assert classify(row['features'], canonical_policy) == row['correct_label']
    assert not args.out.exists(), 'Choose a new output directory; existing runs are immutable.'
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    (provenance / 'questions.jsonl').write_bytes(questions_path.read_bytes())
    (provenance / 'answer_key.json').write_bytes(answers_path.read_bytes())
    (provenance / 'policy.md').write_text(policy, encoding='utf-8')
    (provenance / 'instruction.md').write_text(instruction, encoding='utf-8')
    manifest = {
        'baseline': 'given_policy_no_demonstrations',
        'source': 'actual_model_api', 'synthetic_trajectory': False,
        'created_at': datetime.now(timezone.utc).isoformat(),
        'requested_model': 'Qwen3-4B', 'base_url': args.base_url,
        'physical_gpu_index': 8,
        'physical_gpu_uuid': 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8',
        'temperature': 0, 'enable_thinking': False, 'max_output_tokens': 512,
        'question_count': 12, 'episode_mode': 'one_step_full_email',
        'context_reset_per_question': True, 'model_calls_per_question': 1,
        'provided_context': ['unchanged_calibration_policy', 'fact_instruction', 'one_email'],
        'demonstrations_provided': 0, 'skill_provided': False,
        'skill_extraction_performed': False, 'retry_incorrect_answers': False,
        'policy_source': str(policy_path), 'instruction_source': str(instruction_path),
        'questions_sha256': sha256(questions_path), 'answers_sha256': sha256(answers_path),
        'policy_sha256': sha256(policy_path), 'instruction_sha256': sha256(instruction_path),
        'code_sha256': {name: sha256(Path(__file__).parent / name)
                        for name in ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]},
    }
    write_json(args.out / 'manifest.json', manifest)
    rows, predictions = [], []
    started = time.perf_counter()
    for question in questions:
        qid = question['id']
        answer = answers[qid]
        dataset = args.out / 'inputs' / qid
        write_json(dataset / 'public/mailbox.json',
                   {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
        write_json(dataset / 'designer/answer_key.json',
                   {'expected_priorities': {qid: answer['correct_label']}})
        (dataset / 'public/instruction.md').write_text(instruction, encoding='utf-8')
        (dataset / 'designer/policy.md').write_text(policy, encoding='utf-8')
        run_dir = args.out / 'runs' / qid
        config = argparse.Namespace(data=dataset, out=run_dir, policy_mode='given',
                                    task_instruction=dataset / 'public/instruction.md',
                                    base_url=args.base_url, model='Qwen3-4B', max_tokens=512,
                                    timeout=120, api_key_env='MAILBENCH_API_KEY')
        print(json.dumps({'event': 'question_start', 'id': qid}, ensure_ascii=False), flush=True)
        summary = run(config)
        conversation = read_json(run_dir / 'conversation.json')
        initial = read_json(run_dir / 'initial_observation.json')
        assert initial['email'] == question['initial_observation']['email']
        assert conversation[0]['role'] == 'system' and conversation[1]['role'] == 'user'
        assert (run_dir / 'frozen_context.md').read_text(encoding='utf-8') == policy
        assert conversation[0]['content'].endswith(policy)
        steps = read_json(run_dir / 'react_steps.json')['steps']
        step = steps[0] if steps else {}
        submitted = read_json(run_dir / 'predictions.json')['items']
        assert len(submitted) <= 1
        predictions.extend(submitted)
        prediction = submitted[0]['priority'] if submitted else 'MISSING'
        row = {'id': qid, 'bits': answer['bits'], 'expected': answer['correct_label'],
               'predicted': prediction, 'correct': prediction == answer['correct_label'],
               'thought': step.get('thought'), 'action': step.get('action'),
               'observation': step.get('observation'), 'run_summary': summary}
        rows.append(row)
        write_json(args.out / 'progress.json',
                   {'completed': len(rows), 'total': 12, 'correct': sum(r['correct'] for r in rows),
                    'latest': qid, 'status': 'running'})
        print(json.dumps({'event': 'question_complete', **row}, ensure_ascii=False), flush=True)

    expected = {qid: row['correct_label'] for qid, row in answers.items()}
    metrics = score({'items': predictions}, expected)
    metrics.update({'baseline': manifest['baseline'], 'model_calls': sum(r['run_summary']['model_calls'] for r in rows),
                    'format_errors': sum(r['run_summary']['format_errors'] for r in rows),
                    'runner_errors': sum('runner_error' in r['run_summary'] for r in rows),
                    'context_reset_per_question': True, 'skill_provided': False,
                    'skill_extraction_performed': False,
                    'elapsed_seconds': round(time.perf_counter() - started, 3)})
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'results.json', {'items': rows})
    write_json(args.out / 'predictions.json', {'items': predictions})
    prompt_hashes = {sha256(args.out / 'runs' / q['id'] / 'initial_prompt.md') for q in questions}
    assert len(prompt_hashes) == 1, 'All episodes must receive the same system prompt.'
    write_json(args.out / 'verification.json',
               {'actual_runs': 12, 'initial_emails_match_frozen_test_set': True,
                'policy_visible_in_all_12_system_prompts': True,
                'identical_system_prompt_for_all_questions': True,
                'system_prompt_sha256': next(iter(prompt_hashes)),
                'no_demonstrations_or_skill_injected': True,
                'one_call_per_episode': all(r['run_summary']['model_calls'] == 1 for r in rows)})
    lines = ['# Qwen3-4B：12 题给定规则 baseline', '',
             f"正确 {metrics['correct']}/12，准确率 {metrics['accuracy']:.2%}，Macro-F1 {metrics['macro_f1']:.4f}。", '',
             '每题独立清空上下文，只给原有完整政策、事实说明和一封邮件。每题一次模型调用、一次提交，未提供训练经验或 skill。', '',
             'temperature=0，enable_thinking=false，max_tokens=512，物理 GPU 8。使用原校准政策和 instruction，未根据测试结果修改 prompt 或重试错题。', '',
             '| 题号 | abcdef | 正确标签 | 实际提交 | 是否正确 |', '| --- | --- | --- | --- | --- |']
    for row in rows:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['predicted']} | {'是' if row['correct'] else '否'} |")
    lines += ['', '## 错题的实际输出', '']
    for row in rows:
        if not row['correct']:
            lines += [f"### {row['id']}：正确 {row['expected']}，实际 {row['predicted']}", '',
                      str(row['thought']), '', '```json',
                      json.dumps(row['action'], ensure_ascii=False, indent=2), '```', '']
    lines += ['', '完整实际轨迹见 TRAJECTORIES_12.md，各题原始响应、conversation 和实际 system prompt 见 runs/Txx。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    traces = ['# 12 题给定规则 baseline：实际轨迹', '',
              '以下均为真实 Qwen3-4B API 输出及环境执行结果，未改写错误答案。正确标签另见 SUMMARY.md。', '']
    for row in rows:
        content = (args.out / 'runs' / row['id'] / 'react_trace.md').read_text(encoding='utf-8')
        traces += [f"## {row['id']}", '', '\n'.join('##' + line if line.startswith('#') else line for line in content.splitlines()), '']
    (args.out / 'TRAJECTORIES_12.md').write_text('\n'.join(traces), encoding='utf-8')
    first_run = args.out / 'runs' / questions[0]['id']
    (args.out / 'PROMPT_EXAMPLE_T01.md').write_text(
        '# T01 实际发送给模型的输入\n\n## System\n\n' + (first_run / 'initial_prompt.md').read_text(encoding='utf-8')
        + '\n\n## User 初始 Observation\n\n```json\n'
        + json.dumps(read_json(first_run / 'initial_observation.json'), ensure_ascii=False, indent=2) + '\n```\n', encoding='utf-8')
    write_json(args.out / 'progress.json', {'completed': 12, 'total': 12, 'correct': metrics['correct'], 'status': 'complete'})
    archive = args.out / 'baseline12_given_policy.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as handle:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive:
                handle.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'event': 'complete', 'metrics': metrics, 'archive': str(archive),
                      'archive_sha256': sha256(archive)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
