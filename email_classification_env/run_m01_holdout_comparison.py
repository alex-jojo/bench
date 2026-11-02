"""Run original-policy, full-trajectory, and frozen-skill conditions on held-out mail."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from bench import classify, read_json, score, write_json
from one_step_mail import OneStepEmailEnvironment, build_prompt, run


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--demonstrations', type=Path, required=True)
    parser.add_argument('--skill', type=Path, required=True)
    parser.add_argument('--reference-baselines', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Refusing to overwrite existing trials'
    dataset_manifest = read_json(args.data / 'manifest.json')
    questions_path = args.data / 'public/questions.jsonl'
    answers_path = args.data / 'author/answer_key.json'
    assert sha(questions_path) == dataset_manifest['questions_sha256']
    assert sha(answers_path) == dataset_manifest['answers_sha256']
    assert sha(args.data / 'author/policy.md') == 'be55d44e8665eb49368a047707745fb457b298bb798287b39f13927c3c7b092f'
    assert sha(args.demonstrations) == '62db3ca46f6006c4bad84b7d67cf5343c26a9211cb2acc8ff8b7f4a0bba16dae'
    assert sha(args.skill) == 'e6816abaf92237bf2552e53527c6233044bddaee47dc32efd1ab4ce6b61a90e6'
    questions = [json.loads(line) for line in questions_path.read_text(encoding='utf-8').splitlines()]
    answers = {row['id']: row for row in read_json(answers_path)['answers']}
    count = dataset_manifest['question_count']
    assert len(questions) == len(answers) == count == 30
    expected = {qid: row['correct_label'] for qid, row in answers.items()}
    canonical = {'rules': [{'label': 'P0', 'any_of': [['a', 'b', 'c']]},
                         {'label': 'P1', 'any_of': [['a', 'b'], ['d']]},
                         {'label': 'P2', 'any_of': [['a'], ['b']]}], 'default': 'P3'}
    assert all(classify(row['features'], canonical) == row['correct_label'] for row in answers.values())
    specs = [('given_policy', '给原规则', 'm01_dany_holdout12_given_policy_v1'),
             ('direct20', '直接给20条轨迹', 'm01_dany_holdout12_trajectory20_v1'),
             ('skill', '给已有Qwen skill', 'm01_dany_holdout12_qwen_skill_v1')]
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    for dest, source in [('questions.jsonl', questions_path), ('answer_key.json', answers_path),
                         ('dataset_manifest.json', args.data / 'manifest.json'),
                         ('policy.md', args.data / 'author/policy.md'),
                         ('instruction.md', args.data / 'public/instruction.md'),
                         ('demonstrations_20.jsonl', args.demonstrations), ('SKILL.md', args.skill)]:
        (provenance / dest).write_bytes(source.read_bytes())
    (provenance / 'code').mkdir()
    code_names = ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]
    for name in code_names:
        (provenance / 'code' / name).write_bytes((Path(__file__).parent / name).read_bytes())
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as response:
        health = json.load(response)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    write_json(provenance / 'model_service_health.json', health)
    write_json(args.out / 'manifest.json', {
        'experiment': 'heldout30_three_conditions', 'source': 'actual_model_api',
        'created_at': datetime.now(timezone.utc).isoformat(), 'model': 'Qwen3-4B',
        'physical_gpu_index': 8, 'physical_gpu_uuid': health['cuda_visible_devices'],
        'temperature': 0, 'enable_thinking': False, 'max_output_tokens': 512,
        'question_count': count, 'class_counts': dataset_manifest['class_counts'],
        'conditions': [key for key, _, _ in specs], 'planned_classification_calls': count * len(specs),
        'new_skill_extraction_calls': 0, 'skill_reused_without_changes': True,
        'context_reset_per_question': True, 'model_calls_per_question': 1,
        'retry_incorrect_answers': False, 'old_12_retained': True, 'new_questions': 18,
        'questions_sha256': sha(questions_path), 'answers_sha256': sha(answers_path),
        'policy_sha256': sha(provenance / 'policy.md'),
        'instruction_sha256': sha(provenance / 'instruction.md'),
        'demonstrations_sha256': sha(args.demonstrations), 'skill_sha256': sha(args.skill),
        'code_sha256': {name: sha(Path(__file__).parent / name) for name in code_names}})
    all_results, all_metrics, repeatability = {}, {}, {}
    completed = 0
    started = time.perf_counter()
    for key, title, reference_name in specs:
        condition_root = args.out / 'conditions' / key
        reference = args.reference_baselines / reference_name
        reference_rows = {row['id']: row for row in read_json(reference / 'results.json')['items']}
        rows, predictions, repeat_checks = [], [], []
        condition_started = time.perf_counter()
        print(json.dumps({'event': 'condition_start', 'condition': key, 'questions': count}), flush=True)
        for question in questions:
            qid = question['id']
            dataset = condition_root / 'inputs' / qid
            write_json(dataset / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
            write_json(dataset / 'designer/answer_key.json', {'expected_priorities': {qid: expected[qid]}})
            (dataset / 'public/instruction.md').write_bytes((provenance / 'instruction.md').read_bytes())
            if key == 'given_policy':
                (dataset / 'designer/policy.md').write_bytes((provenance / 'policy.md').read_bytes())
            config = argparse.Namespace(data=dataset, out=condition_root / 'runs' / qid,
                policy_mode='given' if key == 'given_policy' else 'hidden',
                task_instruction=dataset / 'public/instruction.md',
                demonstrations=provenance / 'demonstrations_20.jsonl' if key == 'direct20' else None,
                skill=provenance / 'SKILL.md' if key == 'skill' else None,
                skill_extraction_performed=False, base_url='http://127.0.0.1:18008/v1',
                model='Qwen3-4B', max_tokens=512, timeout=120, api_key_env='MAILBENCH_API_KEY')
            initial = OneStepEmailEnvironment(dataset).observation()
            system, policy, _, demos = build_prompt(config)
            if qid in reference_rows:
                assert initial == read_json(reference / 'runs' / qid / 'initial_observation.json')
                assert system == (reference / 'runs' / qid / 'initial_prompt.md').read_text(encoding='utf-8')
            if key != 'given_policy':
                assert policy == ''
            if key != 'direct20':
                assert demos == ''
            print(json.dumps({'event': 'question_start', 'condition': key, 'id': qid}), flush=True)
            summary = run(config)
            run_dir = config.out
            response = read_json(run_dir / 'raw_response.json') if (run_dir / 'raw_response.json').exists() else {}
            if response:
                assert response['local_runtime']['physical_gpu_index'] == 8
                assert response['local_runtime']['enable_thinking'] is False
            assert read_json(run_dir / 'initial_observation.json') == initial
            steps = read_json(run_dir / 'react_steps.json')['steps']
            step = steps[0] if steps else {}
            submitted = read_json(run_dir / 'predictions.json')['items']
            predictions.extend(submitted)
            predicted = submitted[0]['priority'] if submitted else 'MISSING'
            row = {'id': qid, 'bits': answers[qid]['bits'], 'expected': expected[qid], 'predicted': predicted,
                   'correct': predicted == expected[qid], 'subset': 'retained_12' if qid in reference_rows else 'new_18',
                   'thought': step.get('thought'), 'action': step.get('action'),
                   'observation': step.get('observation'), 'usage': response.get('usage'),
                   'finish_reason': response['choices'][0]['finish_reason'] if response else None,
                   'run_summary': summary}
            rows.append(row)
            if qid in reference_rows:
                old_response = read_json(reference / 'runs' / qid / 'raw_response.json')
                repeat_checks.append({'id': qid, 'same_prompt_and_email': True,
                    'previous_prediction': reference_rows[qid]['predicted'], 'current_prediction': predicted,
                    'same_prediction': reference_rows[qid]['predicted'] == predicted,
                    'same_response_text': bool(response) and response['choices'][0]['message']['content'] == old_response['choices'][0]['message']['content']})
            completed += 1
            write_json(args.out / 'progress.json', {'status': 'running', 'condition': key,
                'condition_completed': len(rows), 'condition_total': count,
                'condition_correct': sum(r['correct'] for r in rows), 'overall_completed': completed,
                'overall_total': count * len(specs), 'completed_condition_scores': {k: m['correct'] for k, m in all_metrics.items()}})
            print(json.dumps({'event': 'question_complete', 'condition': key, **row}, ensure_ascii=False), flush=True)
        metrics = score({'items': predictions}, expected)
        metrics.update(model_calls=sum(r['run_summary']['model_calls'] for r in rows),
            format_errors=sum(r['run_summary']['format_errors'] for r in rows),
            runner_errors=sum('runner_error' in r['run_summary'] for r in rows),
            elapsed_seconds=round(time.perf_counter() - condition_started, 3))
        for subset in ['retained_12', 'new_18']:
            ids = {r['id'] for r in rows if r['subset'] == subset}
            metrics[subset] = score({'items': [p for p in predictions if p['email_id'] in ids]},
                                    {qid: expected[qid] for qid in ids})
        write_json(condition_root / 'metrics.json', metrics)
        write_json(condition_root / 'results.json', {'items': rows})
        write_json(condition_root / 'predictions.json', {'items': predictions})
        write_json(condition_root / 'old_12_repeatability.json', {'items': repeat_checks})
        traces = [f'# {title}：30条实际轨迹', '', '以下为真实Qwen3-4B API输出，未修改错误答案。', '']
        for row in rows:
            text = (condition_root / 'runs' / row['id'] / 'react_trace.md').read_text(encoding='utf-8')
            traces += [f"## {row['id']}", '', '\n'.join('##' + line if line.startswith('#') else line for line in text.splitlines()), '']
        (condition_root / 'TRAJECTORIES_30.md').write_text('\n'.join(traces), encoding='utf-8')
        first = condition_root / 'runs/T01'
        (condition_root / 'PROMPT_EXAMPLE_T01.md').write_text('# T01 实际输入\n\n## System\n\n'
            + (first / 'initial_prompt.md').read_text(encoding='utf-8') + '\n\n## User\n\n```json\n'
            + json.dumps(read_json(first / 'initial_observation.json'), ensure_ascii=False, indent=2) + '\n```\n', encoding='utf-8')
        all_results[key], all_metrics[key], repeatability[key] = rows, metrics, repeat_checks
        print(json.dumps({'event': 'condition_complete', 'condition': key, 'metrics': metrics}, ensure_ascii=False), flush=True)
    comparison = [{'id': q['id'], 'bits': answers[q['id']]['bits'], 'expected': expected[q['id']],
                   **{key: next(r['predicted'] for r in all_results[key] if r['id'] == q['id']) for key, _, _ in specs}}
                  for q in questions]
    write_json(args.out / 'metrics.json', all_metrics)
    write_json(args.out / 'comparison.json', {'items': comparison})
    write_json(args.out / 'repeatability.json', repeatability)
    write_json(args.out / 'verification.json', {'actual_classification_calls': completed, 'new_skill_extraction_calls': 0,
        'same_30_emails_and_labels_in_all_conditions': True, 'old_12_prompts_and_emails_unchanged': True,
        'original_policy_used_without_edits': True, 'original_20_demos_used_without_edits': True,
        'frozen_qwen_skill_used_without_edits': True, 'context_reset_per_question': True,
        'all_responses_not_truncated': all(r['finish_reason'] == 'stop' for rows in all_results.values() for r in rows),
        'old_12_prediction_agreement': {key: sum(r['same_prediction'] for r in value) for key, value in repeatability.items()},
        'total_elapsed_seconds': round(time.perf_counter() - started, 3)})
    lines = ['# 原规则、20条轨迹和已有skill：30题对比', '',
        '原12题保留并新增18题。30组bool赋值互不重复，与H01–H20无赋值重合。类别数为P0=3、P1=13、P2=11、P3=3。', '',
        '三组使用同样的30封邮件。原规则正文、20条人造轨迹和此前Qwen总结的skill均原样复用，没有新抽取或修改skill。', '',
        'Qwen3-4B，物理GPU 8，temperature=0，enable_thinking=false，max_tokens=512。每题清空上下文，一次输出和提交，共90次分类调用。', '',
        '| 条件 | 正确数 | 总准确率 | 四类平均准确率 | Macro-F1 | 原12题重测 | 新增18题 |',
        '| --- | --- | --- | --- | --- | --- | --- |']
    for key, title, _ in specs:
        m = all_metrics[key]
        lines.append(f"| {title} | {m['correct']}/30 | {m['accuracy']:.2%} | {m['balanced_accuracy']:.2%} | {m['macro_f1']:.4f} | {m['retained_12']['correct']}/12 | {m['new_18']['correct']}/18 |")
    lines += ['', '四类平均准确率是四个类别召回率的等权平均，用于补充类别数量不均衡时的总准确率。', '',
              '## 各类别正确率', '', '| 类别 | 题数 | 给原规则 | 直接给轨迹 | 给已有skill |', '| --- | --- | --- | --- | --- |']
    for label in ['P0', 'P1', 'P2', 'P3']:
        cells = [f"{all_metrics[key]['confusion_matrix'][label][label]}/{dataset_manifest['class_counts'][label]}" for key, _, _ in specs]
        lines.append(f"| {label} | {dataset_manifest['class_counts'][label]} | " + ' | '.join(cells) + ' |')
    lines += ['', '## 逐题对照', '', '| 题号 | abcdef | 正确标签 | 给原规则 | 直接给轨迹 | 给已有skill |', '| --- | --- | --- | --- | --- | --- |']
    for row in comparison:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['given_policy']} | {row['direct20']} | {row['skill']} |")
    lines += ['', '## 原12题重测一致性', '']
    for key, title, _ in specs:
        checks = repeatability[key]
        lines.append(f"- {title}：输入prompt和邮件12/12完全相同；提交标签{sum(r['same_prediction'] for r in checks)}/12与先前相同。")
    lines += ['', '本轮是原测试集的扩容，不是30道全新未看过的题；新增18题的结果单列。P0/P3在训练集外各只剩3种组合，因而无法将30题均分为四类。样本量增加不会自动保证LLM严格遵守规则。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    write_json(args.out / 'progress.json', {'status': 'complete', 'overall_completed': completed,
        'overall_total': count * len(specs), 'correct_counts': {key: m['correct'] for key, m in all_metrics.items()}})
    archive = args.out / 'holdout30_three_conditions.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive:
                z.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'event': 'complete', 'correct_counts': {key: m['correct'] for key, m in all_metrics.items()},
                      'actual_model_calls': completed, 'archive_sha256': sha(archive)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
