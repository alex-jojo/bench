"""Known-policy calibration for d=deadline present; no skill induction."""
from __future__ import annotations
import copy
import hashlib
import itertools
import json
import random
import re
import statistics
import subprocess
import sys
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path
from bench import ROOT, classify, read_json, write_json
from build_data import CLAUSES, ROLES, render

STORAGE = Path('/media/chenzhipeng/cll/email_classification_env')
STUDY = STORAGE / 'policy_calibration_20261101'
TEACHING = STORAGE / 'teaching_sets/m01_monotone20_v1/experiences.json'
PROFILES = ['sentences', 'fields']
INSTRUCTION = '本任务只处理一封完整邮件。d仅表示有无明确截止时间：有就是1，没有就是0。剩余6、24、47或72小时都属于有明确截止时间，不需要比较小时数。'
POLICY_TEXT = '''# M01-DANY：明确截止时间存在性政策

变量定义：
a：服务发生故障。
b：客户业务受到影响。
c：没有可用替代方案。
d：存在明确截止时间。有明确截止时间为1，没有为0；剩余多少小时不参与分级。
e：发件人是高管。
f：使用紧急措辞。

依次检查下列规则，命中第一条后停止：
1. a、b、c三个条件同时为1，分为P0。
2. 否则，a和b同时为1，或者d为1，分为P1。
3. 否则，a或b至少一个为1，分为P2。
4. 其余分为P3。

即q0=abc；q1=ab∨d；q2=a∨b。e和f不参与本政策。
'''


def policy():
    value = copy.deepcopy(read_json(ROOT / 'data/designer/policy.json'))
    value['instance'] = 'M01-DANY'
    value['variables']['d'] = '存在明确截止时间；不比较剩余小时数'
    return value


def make_email(values, index, name, profile):
    bits = ''.join(map(str, values))
    x = dict(zip('abcdef', values))
    message = render(index % 20, bits)
    message.update(id=name, thread_id='dany-' + name, received_at='2026-11-01T09:00:00+08:00')
    digest = hashlib.sha256(('deadline-present-' + bits).encode()).digest()
    hours = (6, 24, 47, 72)[digest[0] % 4] if x['d'] else None
    if profile == 'sentences':
        sentences = [CLAUSES[v][x[v]] for v in 'abc']
        sentences += [f'本事项已有明确截止时间，距截止还有 {hours} 小时。' if x['d'] else '本事项没有明确截止时间。',
                      '情况紧急，请立即安排处理。' if x['f'] else '请按内部政策安排处理。']
    else:
        sentences = ['服务状态：' + ('故障。' if x['a'] else '正常。'),
                     '客户业务影响：' + ('有。' if x['b'] else '无。'),
                     '可用替代方案：' + ('无。' if x['c'] else '有。'),
                     f'明确截止时间：有（剩余 {hours} 小时）。' if x['d'] else '明确截止时间：无。',
                     '处理请求：' + ('紧急。' if x['f'] else '常规。')]
    message['body'] = chr(10).join(sentences)
    assert extract(message, profile) == x
    return message, hours


def extract(message, profile):
    body = message['body']
    if profile == 'sentences':
        x = {}
        for variable in 'abc':
            found = [i for i, text in enumerate(CLAUSES[variable]) if text in body]
            assert len(found) == 1
            x[variable] = found[0]
        assert ('本事项已有明确截止时间' in body) != ('本事项没有明确截止时间' in body)
        x['d'] = int('本事项已有明确截止时间' in body)
        x['f'] = int('情况紧急，请立即安排处理。' in body)
    else:
        x = {'a': int('服务状态：故障。' in body), 'b': int('客户业务影响：有。' in body),
             'c': int('可用替代方案：无。' in body), 'd': int('明确截止时间：有（' in body),
             'f': int('处理请求：紧急。' in body)}
    x['e'] = int(message['from']['role'] in ROLES['chief'])
    assert message['subject'].startswith('紧急：') == bool(x['f'])
    return {v: x[v] for v in 'abcdef'}


def prepare_case(values, index, name, profile, split):
    x = dict(zip('abcdef', values))
    message, hours = make_email(values, index, name, profile)
    data = STUDY / 'datasets' / profile / split / name
    assert not data.exists()
    write_json(data / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [message]})
    (data / 'public/instruction.md').write_text(INSTRUCTION, encoding='utf-8')
    current = policy()
    expected = classify(x, current)
    write_json(data / 'designer/policy.json', current)
    write_json(data / 'designer/features.json', {'features': {name: x}})
    write_json(data / 'designer/answer_key.json', {'expected_priorities': {name: expected}})
    (data / 'designer/policy.md').write_text(POLICY_TEXT, encoding='utf-8')
    return {'id': name, 'bits': ''.join(map(str, values)), 'features': x, 'hours': hours,
            'expected': expected, 'data': str(data), 'profile': profile, 'split': split}


def execute(case):
    out = STUDY / 'runs' / case['profile'] / case['split'] / case['id']
    log = STUDY / 'logs' / case['profile'] / case['split'] / (case['id'] + '.log')
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open('xb') as handle:
        process = subprocess.run([sys.executable, str(ROOT / 'one_step_mail.py'), '--data', case['data'],
            '--out', str(out), '--policy-mode', 'given', '--task-instruction',
            str(Path(case['data']) / 'public/instruction.md')], cwd=ROOT,
            stdout=handle, stderr=subprocess.STDOUT, timeout=180)
    result = read_json(out / 'run_summary.json')
    initial = read_json(out / 'initial_observation.json')
    assert extract(initial['email'], case['profile']) == case['features']
    assert result['model_calls'] == 1 and result['tool_calls'] <= 1
    prompt = (out / 'initial_prompt.md').read_text(encoding='utf-8')
    assert '24小时包含等号' not in prompt and '不超过24' not in prompt
    predictions = read_json(out / 'predictions.json')['items']
    steps = read_json(out / 'react_steps.json')['steps']
    row = {**case, **result, 'predicted': predictions[0]['priority'] if predictions else None,
           'reason': predictions[0].get('reason', '') if predictions else '', 'returncode': process.returncode,
           'thought': steps[0].get('thought') if steps else None}
    print(json.dumps({k: row[k] for k in ['profile', 'split', 'id', 'expected', 'predicted']}, ensure_ascii=False), flush=True)
    return row


def score(rows):
    return {'n': len(rows), 'submitted': sum(r['submitted'] for r in rows), 'correct': sum(r['correct'] for r in rows),
            'accuracy': sum(r['correct'] for r in rows) / len(rows),
            'format_errors': sum(r['format_errors'] for r in rows),
            'errors': [r for r in rows if not r['correct']]}


def run():
    assert ROOT.resolve().is_relative_to(Path('/home/chenzhipeng/cll'))
    assert not STUDY.exists()
    with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=5) as response:
        state = json.loads(response.read())
    assert state['status'] == 'ready' and state['physical_gpu_index'] == 8
    examples = read_json(TEACHING)['examples']
    seen = {tuple(e['values']) for e in examples}
    remaining = [x for x in itertools.product((0, 1), repeat=6) if x not in seen]
    random.Random(20261101).shuffle(remaining)
    plans = {}
    for profile in PROFILES:
        plans[profile] = [prepare_case(e['values'], i, e['id'], profile, 'calibration') for i, e in enumerate(examples)]
        assert [c['expected'] for c in plans[profile]] == [e['label'] for e in examples]
    plan = {'new_definition': 'd=deadline present; all positive remaining hours count as d=1',
        'boolean_expressions_unchanged': True, 'profiles_predeclared': PROFILES,
        'selection': 'highest accuracy on 20 calibration cases; prefer sentences on a tie',
        'verification_states_selected_before_scores': [''.join(map(str, x)) for x in remaining],
        'verification_overlap_with_calibration': 0, 'model': state,
        'temperature': 0, 'thinking': False, 'skill_extraction_performed': False,
        'old_data_and_labels_preserved': True, 'plans': plans}
    write_json(STUDY / 'plan.json', plan)
    calibration, results = {}, []
    for profile in PROFILES:
        rows = []
        for case in plans[profile]:
            write_json(STUDY / 'status.json', {'phase': 'calibration', 'profile': profile, 'completed': len(rows), 'current': case['id']})
            row = execute(case)
            rows.append(row)
            results.append(row)
            write_json(STUDY / 'results.json', {'episodes': results})
            calibration[profile] = score(rows)
            write_json(STUDY / 'calibration_scores.json', calibration)
    chosen = max(PROFILES, key=lambda name: calibration[name]['accuracy'])
    write_json(STUDY / 'selection.json', {'profile': chosen, 'reason': plan['selection'], 'scores': {p: calibration[p]['accuracy'] for p in PROFILES}})
    verification = [prepare_case(values, i, f'V{i + 1:02d}', chosen, 'verification') for i, values in enumerate(remaining)]
    write_json(STUDY / 'verification_plan.json', {'profile': chosen, 'cases': verification})
    verified = []
    for case in verification:
        write_json(STUDY / 'status.json', {'phase': 'verification', 'profile': chosen, 'completed': len(verified), 'current': case['id']})
        row = execute(case)
        verified.append(row)
        results.append(row)
        write_json(STUDY / 'results.json', {'episodes': results})
        write_json(STUDY / 'verification_scores.json', score(verified))
    full = [r for r in results if r['profile'] == chosen]
    assert len(full) == 64 and len({r['bits'] for r in full}) == 64
    long_deadline = [r for r in full if r['hours'] in (47, 72)]
    summary = {'policy': 'M01-DANY', 'definition_d': '有明确截止时间为1，没有为0，不比较小时数',
        'rules': ['q0=abc -> P0', 'q1=ab OR d -> P1', 'q2=a OR b -> P2', 'else P3'],
        'calibration': calibration, 'chosen_profile': chosen, 'verification': score(verified),
        'chosen_profile_full_domain': score(full), 'long_deadline_subset': score(long_deadline),
        'model_calls': len(results), 'skill_extraction_performed': False,
        'old_results_not_relabelled': True, 'selected_before_verification_scores': True}
    write_json(STUDY / 'summary.json', summary)
    lines = ['# d=有明确截止时间：已知政策分类校准', '',
        '新版d只判断有无截止时间。6、24、47、72小时均为d=1；无明确截止时间才是d=0。bool表达式仍是abc、ab∨d、a∨b，依次首命中。', '',
        '原题与原标签不改；新版维持同一组20个布尔赋值，重新生成符合新语义的邮件。原d=0但有25/47小时截止的邮件在新版改为明确无截止时间。', '',
        '两种事先定义的表述各校准20条，再选择校准准确率较高者检查剩余44种组合，平局优先自然句子。选择过程不使用44条验证分数。', '',
        '| 表述 | 校准正确数 |', '| --- | --- |']
    for p in PROFILES: lines.append(f"| {p} | {calibration[p]['correct']}/20 |")
    lines += ['', f"选定表述：{chosen}。剩余44种组合：{score(verified)['correct']}/44。全部64种组合：{score(full)['correct']}/64。", '',
        f"47/72小时子集：{score(long_deadline)['correct']}/{len(long_deadline)}。", '',
        '所有分类均为一封邮件、一个模型调用、一个提交；提供完整政策；Qwen3-4B；物理GPU 8；temperature=0；原生thinking关闭。未进行skill抽取或skill评测。', '',
        '## 选定表述仍然出错的案例', '', '| ID | abcdef | 截止小时 | 真值 | 提交 | 原始理由 |', '| --- | --- | --- | --- | --- | --- |']
    for r in score(full)['errors']:
        lines.append(f"| {r['id']} | {r['bits']} | {r['hours']} | {r['expected']} | {r['predicted']} | {r['reason'].replace('|', '/')} |")
    lines += ['', '这属于环境设计校准。64种输入均参与了校准或验证，后续正式泛化评测需要另行生成邮件表述与测试实例。', '']
    (STUDY / 'REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
    archive = STUDY / 'deadline_present_calibration_20261101.zip'
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive)})
    with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as output:
        for path in sorted(STUDY.rglob('*')):
            if path.is_file() and path != archive: output.write(path, str(path.relative_to(STUDY)))
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive), 'sha256': hashlib.sha256(archive.read_bytes()).hexdigest()})
    print(json.dumps({k: v for k, v in summary.items() if k not in ('calibration', 'verification', 'chosen_profile_full_domain', 'long_deadline_subset')}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    try:
        run()
    except Exception as exc:
        if STUDY.exists(): write_json(STUDY / 'status.json', {'phase': 'error', 'error': repr(exc)})
        raise
