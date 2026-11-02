"""Induce one skill with native thinking, then compare old/new skills on 30 emails."""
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
from react_qwen import completion, completion_payload, split_native_thinking


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--demonstrations', type=Path, required=True)
    parser.add_argument('--old-extraction-request', type=Path, required=True)
    parser.add_argument('--old-skill', type=Path, required=True)
    parser.add_argument('--reference-skill-test', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Refusing to overwrite old experiments'
    assert sha(args.demonstrations) == '62db3ca46f6006c4bad84b7d67cf5343c26a9211cb2acc8ff8b7f4a0bba16dae'
    demos = args.demonstrations.read_text(encoding='utf-8')
    demo_rows = [json.loads(line) for line in demos.splitlines()]
    assert len(demo_rows) == 20 and [r['id'] for r in demo_rows] == [f'H{i:02d}' for i in range(1, 21)]
    source_request = read_json(args.old_extraction_request)
    messages = source_request['messages']
    assert len(messages) == 2 and [m['role'] for m in messages] == ['system', 'user']
    assert messages[1]['content'] == '以下是完整的20条已标注历史轨迹（JSONL）：\n' + demos
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    (provenance / 'demonstrations_20.jsonl').write_bytes(args.demonstrations.read_bytes())
    (provenance / 'old_extraction_request.json').write_bytes(args.old_extraction_request.read_bytes())
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as response:
        health = json.load(response)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    write_json(provenance / 'model_service_health.json', health)
    (provenance / 'code').mkdir()
    code_names = ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]
    for name in code_names:
        (provenance / 'code' / name).write_bytes((Path(__file__).parent / name).read_bytes())
    generation = {'enable_thinking': True, 'temperature': 0.6, 'top_p': 0.95,
                  'effective_top_k': 20, 'max_output_tokens': 4096, 'api_timeout_seconds': 600,
                  'seed': None, 'fixed_seed_supported_by_backend': False}
    write_json(args.out / 'GENERATION_CONFIG.json', generation)
    manifest = {'experiment': 'thinking_induction_then_old_new_skill_comparison_30',
        'source': 'actual_model_api', 'created_at': datetime.now(timezone.utc).isoformat(),
        'model': 'Qwen3-4B', 'physical_gpu_index': 8, 'physical_gpu_uuid': health['cuda_visible_devices'],
        'generation': generation, 'planned_extraction_calls': 1, 'planned_classification_calls': 60,
        'induction_messages_unchanged_from_old_extraction': True,
        'induction_input_only_generic_instruction_and_original_20_trajectories': True,
        'true_policy_old_skill_and_tests_not_supplied_to_induction': True,
        'first_final_skill_frozen_without_manual_edit': True, 'retry_incorrect_answers': False,
        'classification_uses_thinking_for_both_skills': True,
        'classification_order': 'alternate old/new order by question index; each context is independent',
        'demonstrations_sha256': sha(args.demonstrations),
        'old_extraction_request_sha256': sha(args.old_extraction_request),
        'code_sha256': {name: sha(Path(__file__).parent / name) for name in code_names}}
    write_json(args.out / 'manifest.json', manifest)
    write_json(args.out / 'progress.json', {'phase': 'induction', 'status': 'running',
               'overall_completed': 0, 'overall_total': 60})
    extraction = args.out / 'extraction'
    extraction.mkdir()
    request = completion_payload('Qwen3-4B', messages, 4096, enable_thinking=True, temperature=0.6, top_p=0.95)
    write_json(extraction / 'request.json', request)
    (extraction / 'PROMPT.md').write_text('# Thinking skill提取：实际输入\n\n## System\n\n'
        + messages[0]['content'] + '\n\n## User\n\n' + messages[1]['content'], encoding='utf-8')
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    prompt_tokens = len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True))
    assert prompt_tokens + 4096 <= health['max_model_len'], 'Do not truncate the original 20 trajectories'
    print(json.dumps({'event': 'induction_start', 'prompt_tokens': prompt_tokens, 'max_output_tokens': 4096}), flush=True)
    started = time.perf_counter()
    raw = completion('http://127.0.0.1:18008/v1/chat/completions', 'Qwen3-4B', messages,
        4096, os.environ.get('MAILBENCH_API_KEY', ''), 600,
        enable_thinking=True, temperature=0.6, top_p=0.95)
    write_json(extraction / 'raw_response.json', raw)
    assert raw['local_runtime']['enable_thinking'] is True and raw['local_runtime']['physical_gpu_index'] == 8
    assert raw['usage']['prompt_tokens'] == prompt_tokens
    content = raw['choices'][0]['message']['content']
    reasoning, new_skill = split_native_thinking(content)
    (extraction / 'native_thinking.txt').write_text(reasoning, encoding='utf-8')
    assert not ('<think>' in content and '</think>' not in content), 'No usable final skill after unclosed thinking'
    assert new_skill.strip(), 'First extraction did not produce a final skill'
    new_skill_path = args.out / 'NEW_SKILL.md'
    new_skill_path.write_text(new_skill, encoding='utf-8')
    (extraction / 'final_answer.md').write_text(new_skill, encoding='utf-8')
    new_hash = sha(new_skill_path)
    write_json(extraction / 'conversation.json', messages + [{'role': 'assistant', 'content': content}])
    write_json(extraction / 'summary.json', {'model_calls': 1, 'elapsed_seconds': round(time.perf_counter() - started, 3),
        'finish_reason': raw['choices'][0]['finish_reason'], 'usage': raw['usage'],
        'native_thinking_characters': len(reasoning), 'thinking_block_closed': '</think>' in content,
        'new_skill_sha256': new_hash, 'old_skill_or_tests_loaded_before_skill_freeze': False,
        'manual_edits': False, 'demonstrations_truncated': False})
    print(json.dumps({'event': 'new_skill_frozen', 'sha256': new_hash, 'native_thinking_characters': len(reasoning),
                      'finish_reason': raw['choices'][0]['finish_reason'], 'skill': new_skill}, ensure_ascii=False), flush=True)

    # Old skill and all test material are loaded only after the new skill has been frozen.
    assert sha(args.old_skill) == 'e6816abaf92237bf2552e53527c6233044bddaee47dc32efd1ab4ce6b61a90e6'
    old_skill_path = args.out / 'OLD_SKILL.md'
    old_skill_path.write_bytes(args.old_skill.read_bytes())
    old_hash = sha(old_skill_path)
    dataset_manifest = read_json(args.data / 'manifest.json')
    question_path = args.data / 'public/questions.jsonl'
    answer_path = args.data / 'author/answer_key.json'
    assert sha(question_path) == dataset_manifest['questions_sha256'] == 'fa58d25a09f6abe470846ea97173c24d6a0e045f4c2fa1ade30042d5583e60c6'
    assert sha(answer_path) == dataset_manifest['answers_sha256']
    questions = [json.loads(line) for line in question_path.read_text(encoding='utf-8').splitlines()]
    answers = {r['id']: r for r in read_json(answer_path)['answers']}
    assert len(questions) == len(answers) == 30
    instruction = args.data / 'public/instruction.md'
    for dest, source in [('questions.jsonl', question_path), ('answer_key.json', answer_path),
                         ('instruction.md', instruction), ('dataset_manifest.json', args.data / 'manifest.json')]:
        (provenance / dest).write_bytes(source.read_bytes())
    manifest.update(new_skill_sha256=new_hash, old_skill_sha256=old_hash,
                    questions_sha256=sha(question_path), class_counts=dataset_manifest['class_counts'],
                    test_material_loaded_after_new_skill_freeze=True)
    write_json(args.out / 'manifest.json', manifest)
    skills = {'old_skill': old_skill_path, 'new_skill': new_skill_path}
    rows = {key: [] for key in skills}
    predictions = {key: [] for key in skills}
    schedule = []
    total_done = 0
    test_started = time.perf_counter()
    for index, question in enumerate(questions):
        qid = question['id']
        order = ['old_skill', 'new_skill'] if index % 2 == 0 else ['new_skill', 'old_skill']
        for key in order:
            condition_root = args.out / 'conditions' / key
            dataset = condition_root / 'inputs' / qid
            write_json(dataset / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
            write_json(dataset / 'designer/answer_key.json', {'expected_priorities': {qid: answers[qid]['correct_label']}})
            (dataset / 'public/instruction.md').write_bytes(instruction.read_bytes())
            options = argparse.Namespace(data=dataset, out=condition_root / 'runs' / qid, policy_mode='hidden',
                task_instruction=dataset / 'public/instruction.md', skill=skills[key],
                skill_extraction_performed=key == 'new_skill', base_url='http://127.0.0.1:18008/v1',
                model='Qwen3-4B', max_tokens=4096, timeout=600, api_key_env='MAILBENCH_API_KEY',
                enable_thinking=True, temperature=0.6, top_p=0.95)
            initial = OneStepEmailEnvironment(dataset).observation()
            assert initial == read_json(args.reference_skill_test / 'runs' / qid / 'initial_observation.json')
            system, policy, _, examples = build_prompt(options)
            assert not policy and not examples and system.endswith(skills[key].read_text(encoding='utf-8'))
            if key == 'old_skill':
                assert system == (args.reference_skill_test / 'runs' / qid / 'initial_prompt.md').read_text(encoding='utf-8')
            write_json(args.out / 'progress.json', {'phase': 'classification', 'status': 'running',
                'overall_completed': total_done, 'overall_total': 60, 'current_condition': key, 'current_question': qid,
                'conditions': {k: {'completed': len(v), 'correct': sum(r['correct'] for r in v)} for k, v in rows.items()}})
            print(json.dumps({'event': 'question_start', 'condition': key, 'id': qid}), flush=True)
            summary = run(options)
            run_dir = options.out
            actual_request = read_json(run_dir / 'request.json')
            assert actual_request['chat_template_kwargs']['enable_thinking'] is True
            assert actual_request['temperature'] == 0.6 and actual_request['top_p'] == 0.95 and actual_request['max_tokens'] == 4096
            assert (run_dir / 'frozen_context.md').read_bytes() == b''
            assert not (run_dir / 'frozen_demonstrations.jsonl').exists()
            assert sha(run_dir / 'frozen_skill.md') == sha(skills[key])
            response = read_json(run_dir / 'raw_response.json') if (run_dir / 'raw_response.json').exists() else {}
            if response:
                assert response['local_runtime']['enable_thinking'] is True
                assert response['local_runtime']['physical_gpu_index'] == 8
            steps = read_json(run_dir / 'react_steps.json')['steps']
            step = steps[0] if steps else {}
            submitted = read_json(run_dir / 'predictions.json')['items']
            predictions[key].extend(submitted)
            predicted = submitted[0]['priority'] if submitted else 'MISSING'
            native_path = run_dir / 'native_thinking.txt'
            native_chars = len(native_path.read_text(encoding='utf-8')) if native_path.exists() else 0
            row = {'id': qid, 'bits': answers[qid]['bits'], 'expected': answers[qid]['correct_label'],
                   'predicted': predicted, 'correct': predicted == answers[qid]['correct_label'],
                   'thought': step.get('thought'), 'action': step.get('action'), 'observation': step.get('observation'),
                   'native_thinking_characters': native_chars,
                   'thinking_block_closed': bool(response) and '</think>' in response['choices'][0]['message']['content'],
                   'finish_reason': response['choices'][0]['finish_reason'] if response else None,
                   'usage': response.get('usage'), 'run_summary': summary}
            rows[key].append(row)
            total_done += 1
            schedule.append({'ordinal': total_done, 'condition': key, 'id': qid})
            write_json(condition_root / 'results_partial.json', {'items': rows[key]})
            print(json.dumps({'event': 'question_complete', 'condition': key, 'id': qid,
                'expected': row['expected'], 'predicted': predicted, 'correct': row['correct'],
                'native_thinking_characters': native_chars, 'finish_reason': row['finish_reason']}, ensure_ascii=False), flush=True)
    expected = {qid: r['correct_label'] for qid, r in answers.items()}
    metrics = {}
    for key in skills:
        condition_root = args.out / 'conditions' / key
        result = score({'items': predictions[key]}, expected)
        result.update(model_calls=30, format_errors=sum(r['run_summary']['format_errors'] for r in rows[key]),
            runner_errors=sum('runner_error' in r['run_summary'] for r in rows[key]),
            native_thinking_nonempty_count=sum(r['native_thinking_characters'] > 0 for r in rows[key]),
            native_thinking_closed_count=sum(r['thinking_block_closed'] for r in rows[key]),
            truncated_response_count=sum(r['finish_reason'] == 'length' for r in rows[key]))
        metrics[key] = result
        write_json(condition_root / 'metrics.json', result)
        write_json(condition_root / 'results.json', {'items': rows[key]})
        write_json(condition_root / 'predictions.json', {'items': predictions[key]})
        short = [f'# {key}：30条实际分类轨迹', '', '简短Thought、Action、Observation；native reasoning单独保存。', '']
        full = [f'# {key}：包含native reasoning的30条完整轨迹', '', '以下reasoning是Qwen3-4B实际输出，不是作者补写。', '']
        for row in rows[key]:
            run_dir = condition_root / 'runs' / row['id']
            trace = (run_dir / 'react_trace.md').read_text(encoding='utf-8')
            nested = '\n'.join('##' + line if line.startswith('#') else line for line in trace.splitlines())
            short += [f"## {row['id']}", '', nested, '']
            native = (run_dir / 'native_thinking.txt').read_text(encoding='utf-8') if (run_dir / 'native_thinking.txt').exists() else ''
            full += [f"## {row['id']}", '', '### Native reasoning（原始输出）', '', '````text', native, '````', '', '### 最终提交与环境返回', '', nested, '']
        (condition_root / 'TRAJECTORIES_30.md').write_text('\n'.join(short), encoding='utf-8')
        (condition_root / 'TRAJECTORIES_WITH_REASONING_30.md').write_text('\n'.join(full), encoding='utf-8')
    assert sha(new_skill_path) == new_hash and sha(old_skill_path) == old_hash
    mapped = {key: {r['id']: r for r in value} for key, value in rows.items()}
    comparison = [{'id': q['id'], 'bits': answers[q['id']]['bits'], 'expected': expected[q['id']],
                   'old_skill': mapped['old_skill'][q['id']]['predicted'],
                   'new_skill': mapped['new_skill'][q['id']]['predicted']} for q in questions]
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'comparison.json', {'items': comparison})
    write_json(args.out / 'request_schedule.json', schedule)
    write_json(args.out / 'verification.json', {'actual_extraction_calls': 1, 'actual_classification_calls': total_done,
        'same_induction_messages_as_old_run': True, 'new_skill_is_first_final_answer_without_edits': True,
        'new_skill_frozen_before_loading_tests_or_old_skill': True, 'old_skill_unchanged': True,
        'same_30_emails_and_labels': True, 'same_thinking_configuration_for_both_test_conditions': True,
        'no_original_policy_or_original_20_traces_in_classification_context': True,
        'one_call_and_submission_budget_per_case': True,
        'test_elapsed_seconds': round(time.perf_counter() - test_started, 3)})
    lines = ['# Thinking提取新skill：新旧skill在同30题上的对照', '',
        '原20条人造轨迹及提取prompt与旧提取完全相同；仅提取生成配置改为thinking。首份最终正文原样冻结，native reasoning另存；没有提供真规则、旧skill、测试邮件或答案给提取调用。', '',
        '新旧skill测试时均开启thinking，temperature=0.6，top_p=0.95，后端top_k=20，max_tokens=4096。每题独立，一次模型调用、一次提交。只提供所选skill、共同事实说明和该封邮件。', '',
        '新提取1次，分类60次，共61次模型调用。未固定采样seed，没有按结果改写skill或重试错题。', '',
        '| skill | 正确数 | 总准确率 | 四类平均准确率 |', '| --- | --- | --- | --- |']
    for key, title in [('old_skill', '旧skill（非thinking提取）'), ('new_skill', '新skill（thinking提取）')]:
        m = metrics[key]
        lines.append(f"| {title} | {m['correct']}/30 | {m['accuracy']:.2%} | {m['balanced_accuracy']:.2%} |")
    lines += ['', '| 题号 | abcdef | 正确标签 | 旧skill | 新skill |', '| --- | --- | --- | --- | --- |']
    for row in comparison:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['old_skill']} | {row['new_skill']} |")
    lines += ['', '## 本轮错误输出', '']
    for key in skills:
        lines += [f'### {key}', '']
        errors = [r for r in rows[key] if not r['correct']]
        if not errors: lines += ['无分类错误。', '']
        for row in errors:
            lines += [f"- {row['id']}：正确{row['expected']}，提交{row['predicted']}。模型简短依据：{row['thought']}", '']
    lines += ['NEW_SKILL.md/OLD_SKILL.md为两份实际skill；extraction保存新提取的request、完整响应和native thinking。每组均提供普通轨迹及包含完整reasoning的轨迹版本。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    write_json(args.out / 'progress.json', {'phase': 'complete', 'status': 'complete', 'overall_completed': 60,
        'overall_total': 60, 'correct_counts': {key: value['correct'] for key, value in metrics.items()}})
    archive = args.out / 'holdout30_thinking_old_new_skills.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive:
                z.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'event': 'complete', 'correct_counts': {key: m['correct'] for key, m in metrics.items()},
                      'total_model_calls': 61, 'archive_sha256': sha(archive)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
