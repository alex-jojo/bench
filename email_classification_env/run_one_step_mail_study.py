"""Classification-only run of H01-H20, one full-email observation and one output each."""
from __future__ import annotations
import hashlib
import json
import os
import shutil
import statistics
import subprocess
import sys
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path
from bench import ROOT, classify, read_json, write_json
from build_data import extract_rendered_features
from react_qwen import parse_decision

STORAGE = Path('/media/chenzhipeng/cll/email_classification_env')
STUDY = STORAGE / 'one_step_mail_study_20261101'
SOURCE = STORAGE / 'single_mail_study_20261101/datasets/teacher'
TEACHING = STORAGE / 'teaching_sets/m01_monotone20_v1/experiences.json'


def main():
    assert ROOT.resolve().is_relative_to(Path('/home/chenzhipeng/cll'))
    assert not STUDY.exists(), 'Choose a fresh study directory; preserve previous results'
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=5) as response:
        health = json.loads(response.read())
    assert health['status'] == 'ready' and health['physical_gpu_index'] == 8
    teaching = read_json(TEACHING)
    cases = []
    for sample in teaching['examples']:
        name = sample['id']
        old = SOURCE / name
        data = STUDY / 'datasets' / name
        shutil.copytree(old, data)
        (data / 'public/instruction.md').write_text(
            '初始Observation直接提供完整邮件。提交一次P0/P1/P2/P3类别后任务自动结束。', encoding='utf-8')
        original = old / 'public/mailbox.json'
        copied = data / 'public/mailbox.json'
        assert original.read_bytes() == copied.read_bytes()
        email = read_json(copied)['messages'][0]
        features = read_json(data / 'designer/features.json')['features'][name]
        key = read_json(data / 'designer/answer_key.json')['expected_priorities'][name]
        policy = read_json(data / 'designer/policy.json')
        assert extract_rendered_features(email) == features == sample['features']
        assert key == sample['label'] == classify(features, policy)
        cases.append({'id': name, 'bits': sample['bits'], 'features': features, 'expected': key,
                      'data': str(data), 'email': email,
                      'email_file_sha256': hashlib.sha256(copied.read_bytes()).hexdigest()})
    write_json(STUDY / 'plan.json', {'episode_mode': 'one_step_full_email', 'cases': cases,
        'same_emails_as_previous_two_step_run': True, 'policy_mode': 'given', 'model': health,
        'max_model_calls_per_episode': 1, 'max_tool_calls_per_episode': 1,
        'temperature': 0, 'enable_thinking': False, 'skill_extraction_performed': False})
    rows, packet, thoughts, actions, prompt_lengths = [], [], [], Counter(), []
    for case in cases:
        name = case['id']
        write_json(STUDY / 'status.json', {'phase': 'running', 'completed': len(rows), 'current': name})
        out = STUDY / 'runs' / name
        log = STUDY / 'logs' / (name + '.log')
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open('xb') as handle:
            result = subprocess.run([sys.executable, str(ROOT / 'one_step_mail.py'), '--data', case['data'],
                '--out', str(out), '--policy-mode', 'given'], cwd=ROOT,
                stdout=handle, stderr=subprocess.STDOUT, timeout=180)
        summary = read_json(out / 'run_summary.json')
        report = read_json(out / 'report.json')
        initial = read_json(out / 'initial_observation.json')
        manifest = read_json(out / 'manifest.json')
        events = [json.loads(line) for line in (out / 'trace.jsonl').read_text().splitlines()]
        requests = [e['payload'] for e in events if e['event'] == 'model_request']
        responses = [e['payload'] for e in events if e['event'] == 'assistant_message']
        steps = read_json(out / 'react_steps.json')['steps']
        assert len(requests) == 1 and requests[0]['message_count'] == 2
        assert summary['model_calls'] == 1 and len(steps) <= 1 and summary['tool_calls'] <= 1
        assert initial['email'] == case['email'] and manifest['email_ids'] == [name]
        assert all('reference_priority' not in e['payload']['observation'] for e in events if e['event'] == 'tool_call')
        for response in responses:
            prompt_lengths.append(response['usage']['prompt_tokens'])
        for step in steps:
            if step.get('action'):
                assert parse_decision(responses[0]['content'])['action'] == step['action']
                thoughts.append(len(step['thought']))
                actions[step['action']['name']] += 1
        predictions = read_json(out / 'predictions.json')['items']
        row = {'id': name, 'bits': case['bits'], 'expected': case['expected'],
            'predicted': predictions[0]['priority'] if predictions else None,
            'reason': predictions[0].get('reason', '') if predictions else '',
            'correct': report['correct'], 'returncode': result.returncode, **summary}
        rows.append(row)
        packet.append({'id': name, 'email': case['email'], 'bits': case['bits'], 'features': case['features'],
            'agent_prediction': row['predicted'], 'agent_reason': row['reason'],
            'reference_priority': case['expected'], 'reference_visible_during_episode': False,
            'source': 'actual_model_api', 'initial_observation': initial, 'actual_react_steps': steps})
        write_json(STUDY / 'results.json', {'episodes': rows})
        print(json.dumps({'id': name, 'predicted': row['predicted'], 'expected': row['expected'],
                          'model_calls': summary['model_calls'], 'tool_calls': summary['tool_calls']}, ensure_ascii=False), flush=True)
    summary = {'episodes': len(rows), 'submitted': sum(row['submitted'] for row in rows),
        'correct': sum(row['correct'] for row in rows), 'accuracy': sum(row['correct'] for row in rows) / len(rows),
        'model_calls': sum(row['model_calls'] for row in rows), 'tool_calls': sum(row['tool_calls'] for row in rows),
        'format_errors': sum(row['format_errors'] for row in rows), 'end_reasons': dict(Counter(r['end_reason'] for r in rows)),
        'action_counts': dict(actions), 'all_initial_inputs_contain_full_email': True,
        'all_episodes_fresh_context': True, 'all_episodes_exactly_one_model_call': True,
        'max_prompt_tokens': max(prompt_lengths, default=0), 'policy_mode': 'given',
        'thought_characters': {'min': min(thoughts), 'median': statistics.median(thoughts), 'max': max(thoughts)} if thoughts else {},
        'same_emails_as_two_step_run': True, 'labels_and_mail_facts_verified': True,
        'skill_extraction_performed': False, 'skill_based_tests_performed': False}
    write_json(STUDY / 'summary.json', summary)
    write_json(STUDY / 'EXPERIENCES_REAL.json', {'kind': 'actual_one_step_classification_with_offline_reference_labels',
        'reference_labels_are_not_agent_predictions': True, 'skill_extraction_performed': False, 'experiences': packet})
    lines = ['# 单邮件一步分类实跑', '',
        '每次输入完整邮件，只调用一次模型，提交一次标签后结束。每封使用新进程、环境和对话。', '',
        '本轮只检查分类环境与实际输出，没有skill抽取或skill评测。提供原始组织政策，Qwen3-4B，物理GPU 8，temperature=0，原生thinking关闭。', '',
        f"20个任务，已提交{summary['submitted']}个，正确{summary['correct']}/20，模型调用{summary['model_calls']}次，工具调用{summary['tool_calls']}次，格式错误{summary['format_errors']}次。", '',
        '邮件正文和布尔赋值与之前两步版完全相同；本轮改动是将正文直接放入初始Observation，并只开放提交动作。', '',
        '| 经验 | abcdef | 正确标签 | 原始提交 | 模型调用 | 工具调用 |', '| --- | --- | --- | --- | --- | --- |']
    for row in rows:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['predicted']} | {row['model_calls']} | {row['tool_calls']} |")
    lines += ['', '正确标签仅在后台核验后单独附加；提交确认不表示分类正确。模型预测和简短依据均未被改写。', '',
        'runs/H01/react_trace.md等文件先显示完整初始邮件，再显示唯一的Step 1。initial_prompt.md记录模型确实看到的政策和协议，raw_response.json保留接口原始响应。', '',
        'EXPERIENCES_REAL.json汇总20条真实单步交互及独立的正确标签，供后续轨迹设计参考。skill抽取方法仍待用户指定。', '']
    (STUDY / 'REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
    archive = STUDY / 'one_step_mail_actual_20261101.zip'
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive)})
    with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as output:
        for path in sorted(STUDY.rglob('*')):
            if path.is_file() and path != archive:
                output.write(path, str(path.relative_to(STUDY)))
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive),
        'sha256': hashlib.sha256(archive.read_bytes()).hexdigest()})
    print(json.dumps(summary, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        if STUDY.exists(): write_json(STUDY / 'status.json', {'phase': 'error', 'error': repr(exc)})
        raise
