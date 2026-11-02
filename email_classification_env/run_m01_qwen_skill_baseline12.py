"""One Qwen3-4B skill induction call, then 12 independent skill-only episodes."""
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
from react_qwen import completion


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--demonstrations', type=Path, required=True)
    parser.add_argument('--reference-baselines', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Refusing to overwrite experiments'
    assert sha256(args.demonstrations) == '62db3ca46f6006c4bad84b7d67cf5343c26a9211cb2acc8ff8b7f4a0bba16dae'
    demos = args.demonstrations.read_text(encoding='utf-8')
    records = [json.loads(line) for line in demos.splitlines()]
    assert len(records) == 20 and [r['id'] for r in records] == [f'H{i:02d}' for i in range(1, 21)]
    args.out.mkdir(parents=True)
    provenance = args.out / 'provenance'
    provenance.mkdir()
    (provenance / 'demonstrations_20.jsonl').write_bytes(args.demonstrations.read_bytes())
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=8) as response:
        health = json.load(response)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    write_json(provenance / 'model_service_health.json', health)
    code_paths = [Path(__file__).parent / name for name in
                  ['one_step_mail.py', 'react_qwen.py', 'bench.py', Path(__file__).name]]
    (provenance / 'code').mkdir()
    for path in code_paths:
        (provenance / 'code' / path.name).write_bytes(path.read_bytes())
    manifest = {'condition': 'qwen3_4b_one_shot_skill_then_classification',
                'source': 'actual_model_api', 'created_at': datetime.now(timezone.utc).isoformat(),
                'model': 'Qwen3-4B', 'physical_gpu_index': 8,
                'physical_gpu_uuid': health['cuda_visible_devices'],
                'temperature': 0, 'enable_thinking': False,
                'extraction_calls': 1, 'extraction_max_output_tokens': 2048,
                'classification_calls_planned': 12, 'classification_max_output_tokens': 512,
                'extraction_inputs': ['generic_induction_instruction', 'complete_H01_H20_synthetic_trajectories'],
                'true_policy_provided_to_extractor': False, 'tests_provided_to_extractor': False,
                'skill_manually_edited': False, 'retry_incorrect_answers': False,
                'demonstrations_sha256': sha256(args.demonstrations),
                'code_sha256': {path.name: sha256(path) for path in code_paths}}
    write_json(args.out / 'manifest.json', manifest)
    write_json(args.out / 'progress.json', {'phase': 'induction', 'status': 'running', 'completed': 0, 'total': 12})
    extraction = args.out / 'extraction'
    extraction.mkdir()
    system = (
        '你是一名从已标注经验中归纳可复用技能的助手。请仅根据提供的邮件分类历史轨迹总结分类skill。'
        '这些轨迹由人工构造，Action中的priority是该邮件的正确标签，Thought和reason是解释材料，Observation是提交确认。'
        '没有提供组织政策，请勿声称知道未提供的政策。'
        '请写一份简洁、可直接放进另一个邮件分类Agent提示词中的skill，说明如何识别邮件事实、'
        'P0/P1/P2/P3的判定条件、执行顺序，以及经验支持的注意事项。'
        '检查总结是否与所给正确标签一致；证据不足之处明确注明不确定，不要凭一般邮件常识补充政策。'
        '只输出skill正文，可以用Markdown或简短伪代码，不要逐条复述轨迹，也不要输出其他内容。')
    messages = [{'role': 'system', 'content': system},
                {'role': 'user', 'content': '以下是完整的20条已标注历史轨迹（JSONL）：\n' + demos}]
    request = {'model': 'Qwen3-4B', 'messages': messages, 'temperature': 0, 'max_tokens': 2048,
               'stream': False, 'chat_template_kwargs': {'enable_thinking': False}}
    write_json(extraction / 'request.json', request)
    (extraction / 'PROMPT.md').write_text('# Skill 抽取实际输入\n\n## System\n\n' + system
        + '\n\n## User\n\n' + messages[1]['content'], encoding='utf-8')
    print(json.dumps({'event': 'induction_token_budget_check'}), flush=True)
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    induction_tokens = len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=False))
    assert induction_tokens + 2048 <= health['max_model_len'], 'Do not truncate the demonstration corpus'
    print(json.dumps({'event': 'induction_start', 'prompt_tokens': induction_tokens, 'max_tokens': 2048}), flush=True)
    started = time.perf_counter()
    raw = completion('http://127.0.0.1:18008/v1/chat/completions', 'Qwen3-4B', messages,
                     2048, os.environ.get('MAILBENCH_API_KEY', ''), 120)
    write_json(extraction / 'raw_response.json', raw)
    assert raw['usage']['prompt_tokens'] == induction_tokens
    assert raw['local_runtime']['physical_gpu_index'] == 8
    skill = raw['choices'][0]['message']['content']
    assert isinstance(skill, str) and skill.strip(), 'The first extraction returned an empty skill'
    skill_path = args.out / 'SKILL.md'
    skill_path.write_text(skill, encoding='utf-8')
    skill_hash = sha256(skill_path)
    write_json(extraction / 'conversation.json', messages + [{'role': 'assistant', 'content': skill}])
    write_json(extraction / 'summary.json', {'model_calls': 1, 'elapsed_seconds': round(time.perf_counter() - started, 3),
               'finish_reason': raw['choices'][0]['finish_reason'], 'usage': raw['usage'],
               'skill_sha256': skill_hash, 'skill_manually_edited': False,
               'true_policy_provided': False, 'test_questions_loaded': False})
    print(json.dumps({'event': 'skill_frozen', 'skill_sha256': skill_hash, 'skill': skill}, ensure_ascii=False), flush=True)

    # Load held-out questions and answer keys only after the first raw skill is frozen.
    question_path = args.data / 'public/questions.jsonl'
    answer_path = args.data / 'author/answer_key.json'
    assert sha256(question_path) == 'ab682277363f7e79b2abccaccc99b82a223461db2b3dfba8b9792822eb2a5089'
    questions = [json.loads(line) for line in question_path.read_text(encoding='utf-8').splitlines()]
    answers = {row['id']: row for row in read_json(answer_path)['answers']}
    assert len(questions) == len(answers) == 12
    given = args.reference_baselines / 'm01_dany_holdout12_given_policy_v1'
    direct = args.reference_baselines / 'm01_dany_holdout12_trajectory20_v1'
    instruction_path = given / 'provenance/instruction.md'
    instruction = instruction_path.read_text(encoding='utf-8')
    (provenance / 'questions.jsonl').write_bytes(question_path.read_bytes())
    (provenance / 'answer_key.json').write_bytes(answer_path.read_bytes())
    (provenance / 'instruction.md').write_bytes(instruction_path.read_bytes())
    configs, initials, token_counts = {}, {}, {}
    for question in questions:
        qid = question['id']
        dataset = args.out / 'inputs' / qid
        write_json(dataset / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [question['initial_observation']['email']]})
        write_json(dataset / 'designer/answer_key.json', {'expected_priorities': {qid: answers[qid]['correct_label']}})
        (dataset / 'public/instruction.md').write_text(instruction, encoding='utf-8')
        config = argparse.Namespace(data=dataset, out=args.out / 'runs' / qid, policy_mode='hidden',
            task_instruction=dataset / 'public/instruction.md', skill=skill_path, skill_extraction_performed=True,
            base_url='http://127.0.0.1:18008/v1', model='Qwen3-4B', max_tokens=512, timeout=120,
            api_key_env='MAILBENCH_API_KEY')
        configs[qid] = config
        initials[qid] = OneStepEmailEnvironment(dataset).observation()
        assert initials[qid] == read_json(given / 'runs' / qid / 'initial_observation.json')
        prompt, policy, _, examples = build_prompt(config)
        assert not policy and not examples and prompt.endswith(skill)
        test_messages = [{'role': 'system', 'content': prompt},
                         {'role': 'user', 'content': '初始Observation：' + json.dumps(initials[qid], ensure_ascii=False)}]
        token_counts[qid] = len(tokenizer.apply_chat_template(test_messages, tokenize=True, add_generation_prompt=True, enable_thinking=False))
    assert max(token_counts.values()) + 512 <= health['max_model_len']
    write_json(args.out / 'token_budget.json', {'extraction_prompt_tokens': induction_tokens,
               'classification_prompt_tokens': token_counts, 'model_context_limit': health['max_model_len'],
               'demonstrations_or_skill_truncated': False})
    manifest.update(skill_sha256=skill_hash, questions_sha256=sha256(question_path),
                    instruction_sha256=sha256(instruction_path), test_inputs_loaded_after_skill_freeze=True)
    write_json(args.out / 'manifest.json', manifest)
    rows, predictions = [], []
    started = time.perf_counter()
    for question in questions:
        qid = question['id']
        print(json.dumps({'event': 'question_start', 'id': qid}), flush=True)
        summary = run(configs[qid])
        run_dir = configs[qid].out
        assert (run_dir / 'frozen_context.md').read_bytes() == b''
        assert not (run_dir / 'frozen_demonstrations.jsonl').exists()
        assert sha256(run_dir / 'frozen_skill.md') == skill_hash == sha256(skill_path)
        if (run_dir / 'raw_response.json').exists():
            response = read_json(run_dir / 'raw_response.json')
            assert response['usage']['prompt_tokens'] == token_counts[qid]
            assert response['local_runtime']['physical_gpu_index'] == 8
        steps = read_json(run_dir / 'react_steps.json')['steps']
        step = steps[0] if steps else {}
        submitted = read_json(run_dir / 'predictions.json')['items']
        predictions.extend(submitted)
        predicted = submitted[0]['priority'] if submitted else 'MISSING'
        rows.append({'id': qid, 'bits': answers[qid]['bits'], 'expected': answers[qid]['correct_label'],
                     'predicted': predicted, 'correct': predicted == answers[qid]['correct_label'],
                     'thought': step.get('thought'), 'action': step.get('action'),
                     'observation': step.get('observation'), 'run_summary': summary})
        write_json(args.out / 'progress.json', {'phase': 'classification', 'completed': len(rows), 'total': 12,
                   'correct': sum(row['correct'] for row in rows), 'latest': qid, 'status': 'running'})
        print(json.dumps({'event': 'question_complete', **rows[-1]}, ensure_ascii=False), flush=True)
    metrics = score({'items': predictions}, {qid: row['correct_label'] for qid, row in answers.items()})
    metrics.update(classification_model_calls=sum(row['run_summary']['model_calls'] for row in rows),
                   extraction_model_calls=1, total_model_calls=13,
                   format_errors=sum(row['run_summary']['format_errors'] for row in rows),
                   runner_errors=sum('runner_error' in row['run_summary'] for row in rows),
                   classification_elapsed_seconds=round(time.perf_counter() - started, 3))
    write_json(args.out / 'metrics.json', metrics)
    write_json(args.out / 'results.json', {'items': rows})
    write_json(args.out / 'predictions.json', {'items': predictions})
    given_rows = {row['id']: row for row in read_json(given / 'results.json')['items']}
    direct_rows = {row['id']: row for row in read_json(direct / 'results.json')['items']}
    comparison = [{'id': row['id'], 'bits': row['bits'], 'expected': row['expected'],
                   'given_policy': given_rows[row['id']]['predicted'],
                   'direct_trajectories': direct_rows[row['id']]['predicted'],
                   'extracted_skill': row['predicted']} for row in rows]
    write_json(args.out / 'comparison.json', {'given_policy_metrics': read_json(given / 'metrics.json'),
               'direct_trajectory_metrics': read_json(direct / 'metrics.json'), 'skill_metrics': metrics, 'items': comparison})
    systems = {(configs[q['id']].out / 'initial_prompt.md').read_text(encoding='utf-8') for q in questions}
    assert len(systems) == 1
    write_json(args.out / 'verification.json', {'actual_extraction_calls': 1, 'actual_classification_calls': 12,
               'skill_equals_first_raw_model_output': skill == read_json(extraction / 'raw_response.json')['choices'][0]['message']['content'],
               'skill_hash_unchanged_in_all_tests': True, 'tests_loaded_after_skill_freeze': True,
               'classification_has_skill_only_no_original_policy_or_trajectories': True,
               'initial_emails_unchanged': True, 'context_reset_per_question': True,
               'original_demos_sha256': sha256(args.demonstrations), 'skill_sha256': skill_hash})
    lines = ['# Qwen3-4B：先总结 skill，再测 12 题', '',
             f"本轮正确 {metrics['correct']}/12，准确率 {metrics['accuracy']:.2%}，Macro-F1 {metrics['macro_f1']:.4f}。", '',
             '先用一次 Qwen3-4B 调用，从完整 H01–H20 人造轨迹总结 skill；不提供原政策、测试题或测试答案。首份输出原样冻结为 SKILL.md，没有人工改写或重抽取。', '',
             '测试时每题独立，只放这份 skill、共用事实说明和一封原测试邮件，不附原始轨迹或组织政策。每题一次调用、一次提交。', '',
             '模型均为 Qwen3-4B，物理 GPU 8，temperature=0，enable_thinking=false。抽取最多2048输出token；测试最多512输出token，与之前相同。', '',
             '| 条件 | 正确数 | 准确率 |', '| --- | --- | --- |',
             '| 给完整规则 | 10/12 | 83.33% |', '| 直接给20条轨迹 | 11/12 | 91.67% |',
             f"| Qwen总结skill后使用 | {metrics['correct']}/12 | {metrics['accuracy']:.2%} |", '',
             '| 题号 | abcdef | 正确标签 | 给规则 | 直接给轨迹 | 给总结skill |', '| --- | --- | --- | --- | --- | --- |']
    for row in comparison:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['given_policy']} | {row['direct_trajectories']} | {row['extracted_skill']} |")
    lines += ['', '## 本轮错题的实际输出', '']
    for row in rows:
        if not row['correct']:
            lines += [f"### {row['id']}：正确 {row['expected']}，实际 {row['predicted']}", '', str(row['thought']), '',
                      '```json', json.dumps(row['action'], ensure_ascii=False, indent=2), '```', '']
    if not metrics['errors']: lines += ['本轮没有分类错误。', '']
    (args.out / 'SUMMARY.md').write_text('\n'.join(lines), encoding='utf-8')
    traces = ['# 12 题 skill 条件：实际 Qwen3-4B 输出', '']
    for row in rows:
        text = (configs[row['id']].out / 'react_trace.md').read_text(encoding='utf-8')
        traces += [f"## {row['id']}", '', '\n'.join('##' + line if line.startswith('#') else line for line in text.splitlines()), '']
    (args.out / 'TRAJECTORIES_12.md').write_text('\n'.join(traces), encoding='utf-8')
    (args.out / 'PROMPT_EXAMPLE_T01.md').write_text('# T01 实际测试输入：只放模型总结的 skill\n\n## System\n\n'
        + next(iter(systems)) + '\n\n## User 初始 Observation\n\n```json\n'
        + json.dumps(initials['T01'], ensure_ascii=False, indent=2) + '\n```\n', encoding='utf-8')
    write_json(args.out / 'progress.json', {'phase': 'complete', 'completed': 12, 'total': 12,
               'correct': metrics['correct'], 'status': 'complete'})
    archive = args.out / 'baseline12_qwen_skill.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive: z.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'event': 'complete', 'metrics': metrics, 'archive_sha256': sha256(archive)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
