"""Run the twenty certified Boolean examples as independent one-email episodes."""
from __future__ import annotations
import hashlib
import json
import os
import subprocess
import sys
import urllib.request
from collections import Counter
from pathlib import Path
from bench import ROOT, classify, read_json, write_json
from build_data import render, extract_rendered_features

STORAGE = Path('/media/chenzhipeng/cll/email_classification_env')
STUDY = STORAGE / 'single_mail_study_20261101'
TEACHING = STORAGE / 'teaching_sets/m01_monotone20_v1/experiences.json'
INSTRUCTION = '''# 单邮件优先级分类

对初始Observation指定的一封邮件分类为P0、P1、P2或P3。
使用read_email读取正文，再用submit_priority提交类别和简短依据，提交后任务自动结束。
截止时间相对于邮件收到时间计算，24小时包含等号。
候选信息包括故障、客户业务影响、替代方案、截止时间、发件人职位和措辞。
具体组织政策由本次提供的政策或skill决定。
提交后仅确认记录；正确标签由后台单独核验。
'''


def health():
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=5) as response:
        state = json.loads(response.read())
    assert state['status'] == 'ready' and state['physical_gpu_index'] == 8
    return state


def make_data(name, values, index, split, deadline_hours='original'):
    bits = ''.join(map(str, values))
    features = dict(zip('abcdef', values))
    message = render(index % 20, bits)
    message.update(id=name, thread_id='single-' + name, received_at='2026-11-01T09:00:00+08:00')
    if deadline_hours != 'original':
        sentences = message['body'].splitlines()
        sentences[3] = (f'距明确截止还有 {deadline_hours} 小时。' if deadline_hours is not None
                        else '本事项没有明确截止时间。')
        message['body'] = chr(10).join(sentences)
    assert extract_rendered_features(message) == features
    assert '\\n' not in message['body']
    policy = read_json(ROOT / 'data/designer/policy.json')
    expected = classify(features, policy)
    data = STUDY / 'datasets' / split / name
    assert not data.exists()
    write_json(data / 'public/mailbox.json', {'instance': 'M01', 'purpose': 'single_email_input', 'messages': [message]})
    (data / 'public/instruction.md').write_text(INSTRUCTION, encoding='utf-8')
    write_json(data / 'designer/answer_key.json', {'expected_priorities': {name: expected}})
    write_json(data / 'designer/features.json', {'features': {name: features}})
    write_json(data / 'designer/policy.json', policy)
    (data / 'designer/policy.md').write_bytes((ROOT / 'data/designer/policy.md').read_bytes())
    public = read_json(data / 'public/mailbox.json')
    def check(obj):
        if isinstance(obj, dict):
            assert not set(obj).intersection({'label', 'priority', 'features', 'bits', 'rules', 'expected_priorities'})
            for value in obj.values(): check(value)
        elif isinstance(obj, list):
            for value in obj: check(value)
    check(public)
    return {'id': name, 'bits': bits, 'features': features, 'expected': expected, 'data': str(data)}


def execute_job(condition, case, skill=None):
    health()
    out = STUDY / 'runs' / condition / case['id']
    log = STUDY / 'logs' / condition / (case['id'] + '.log')
    assert not out.exists() and not log.exists()
    log.parent.mkdir(parents=True, exist_ok=True)
    args = [sys.executable, str(ROOT / 'single_mail_react.py'), '--data', case['data'],
            '--out', str(out), '--policy-mode', 'given' if condition == 'teacher' else 'hidden']
    if skill:
        args += ['--skill', str(skill)]
    with log.open('xb') as handle:
        process = subprocess.run(args, cwd=ROOT, stdout=handle, stderr=subprocess.STDOUT, timeout=240)
    if not (out / 'run_summary.json').exists():
        raise RuntimeError('Episode did not produce a summary: ' + str(log))
    summary = read_json(out / 'run_summary.json')
    report = read_json(out / 'report.json')
    manifest = read_json(out / 'manifest.json')
    events = [json.loads(row) for row in (out / 'trace.jsonl').read_text().splitlines()]
    requests = [row['payload'] for row in events if row['event'] == 'model_request']
    assert requests and requests[0]['message_count'] == 2
    assert manifest['email_ids'] == [case['id']]
    assert manifest['feedback'] == 'record_only'
    assert all('reference_priority' not in row['payload']['observation'] for row in events if row['event'] == 'tool_call')
    predictions = read_json(out / 'predictions.json')['items']
    result = {**case, **summary, 'correct': report['correct'], 'expected': case['expected'],
              'predicted': predictions[0]['priority'] if predictions else None,
              'reason': predictions[0].get('reason', '') if predictions else '', 'returncode': process.returncode}
    print(json.dumps({'condition': condition, 'id': case['id'], 'predicted': result['predicted'],
                      'expected': result['expected'], 'steps': result['tool_calls']}, ensure_ascii=False), flush=True)
    return result


def summarize(rows):
    return {'episodes': len(rows), 'submitted': sum(row['submitted'] for row in rows),
        'correct': sum(row['correct'] for row in rows), 'accuracy': sum(row['correct'] for row in rows) / len(rows),
        'tool_calls': sum(row['tool_calls'] for row in rows), 'format_errors': sum(row['format_errors'] for row in rows),
        'end_reasons': dict(Counter(row['end_reason'] for row in rows)), 'episodes_detail': rows}


def run_teacher():
    assert ROOT.resolve().is_relative_to(Path('/home/chenzhipeng/cll'))
    assert not STUDY.exists(), 'Preserve the existing study; choose a fresh directory'
    model = health()
    teaching = read_json(TEACHING)
    cases = [make_data(row['id'], row['values'], index, 'teacher') for index, row in enumerate(teaching['examples'])]
    assert all(case['expected'] == row['label'] for case, row in zip(cases, teaching['examples']))
    plan = {'study': str(STUDY), 'episode_mode': 'single_email', 'context_reset_each_episode': True,
        'teacher_condition': 'given_policy', 'enable_thinking': False, 'temperature': 0, 'model': model,
        'teaching_set': str(TEACHING), 'teaching_set_sha256': hashlib.sha256(TEACHING.read_bytes()).hexdigest(),
        'public_facts_verified': True, 'policy_never_used_as_a_prediction': True, 'cases': cases}
    write_json(STUDY / 'plan.json', plan)
    rows = []
    for case in cases:
        write_json(STUDY / 'status.json', {'phase': 'teacher_running', 'completed': len(rows), 'current': case['id']})
        rows.append(execute_job('teacher', case))
        write_json(STUDY / 'teacher_summary.json', summarize(rows))
    experiences = []
    for row in rows:
        out = Path(row['run_dir'])
        email = read_json(Path(row['data']) / 'public/mailbox.json')['messages'][0]
        steps = read_json(out / 'react_steps.json')['steps'] if (out / 'react_steps.json').exists() else []
        experiences.append({'id': row['id'], 'email': email, 'bits': row['bits'], 'features': row['features'],
            'agent_prediction': row['predicted'], 'agent_reason': row['reason'],
            'reference_priority': row['expected'], 'reference_source': 'true_boolean_policy_offline',
            'reference_visible_during_episode': False,
            'actual_react_steps': [{'thought': s.get('thought'), 'action': s.get('action'), 'observation': s['observation']} for s in steps]})
    packet = {'source': 'actual_model_runs_with_author_reference_labels', 'count': 20,
        'episode_mode': 'single_email', 'context_reset_each_episode': True,
        'features_are_designer_verified_annotations': True, 'original_policy_text_included': False,
        'reference_labels_are_not_agent_predictions': True, 'experiences': experiences}
    write_json(STUDY / 'EXPERIENCES_REAL.json', packet)
    write_json(STUDY / 'status.json', {'phase': 'teacher_complete', 'completed': len(rows),
        'teacher_correct': sum(row['correct'] for row in rows), 'next': 'skill_induction_and_paired_tests'})
    print(json.dumps({'teacher_complete': summarize(rows)}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    try:
        run_teacher()
    except Exception as exc:
        if STUDY.exists():
            write_json(STUDY / 'status.json', {'phase': 'teacher_error', 'error': repr(exc)})
        raise
