"""Bounded simpler-policy check after deadline-only simplification remained unreliable."""
from __future__ import annotations
import copy
import hashlib
import itertools
import json
import time
import zipfile
from collections import Counter
from pathlib import Path
import calibrate_email_policy as probe
from bench import ROOT, classify, read_json, write_json

STUDY = probe.STORAGE / 'simpler_policy_calibration_20261101'
TEXT = '''# M02：简化邮件分级政策

a=服务发生故障；b=客户业务受到影响；c=没有可用替代方案。
d=存在明确截止时间，有就是1，无就是0；不比较剩余小时数。
e=发件人是高管；f=使用紧急措辞。

从上往下只选择第一条成立的规则：
1. 如果a和b同时为1，提交P0。是否有替代方案、是否有截止时间都不改变这一条。
2. 否则，如果d为1，提交P1。
3. 否则，如果a或b至少一个为1，提交P2。
4. 否则，提交P3。

布尔形式：q0=ab；q1=d；q2=a∨b。依次首命中。
c、e、f不参与本政策。
'''


def new_policy():
    value = copy.deepcopy(read_json(ROOT / 'data/designer/policy.json'))
    value['instance'] = 'M02-DANY'
    value['variables']['d'] = '存在明确截止时间，不比较剩余小时数'
    value['rules'] = [{'label': 'P0', 'any_of': [['a', 'b']]},
                      {'label': 'P1', 'any_of': [['d']]},
                      {'label': 'P2', 'any_of': [['a'], ['b']]}]
    return value


def certify(examples):
    for values in itertools.product((0, 1), repeat=6):
        lo = max([3 - int(e['label'][1]) for e in examples if all(a <= b for a, b in zip(e['values'], values))] + [0])
        hi = min([3 - int(e['label'][1]) for e in examples if all(a <= b for a, b in zip(values, e['values']))] + [3])
        truth = classify(dict(zip('abcdef', values)), new_policy())
        assert lo == hi == 3 - int(truth[1])


def run():
    assert not STUDY.exists()
    deadline = time.monotonic() + 900
    original_study = probe.STUDY
    while True:
        path = original_study / 'status.json'
        state = read_json(path) if path.exists() else {}
        if state.get('phase') == 'complete': break
        if state.get('phase') == 'error': raise RuntimeError(state)
        if time.monotonic() > deadline: raise TimeoutError('Earlier policy calibration did not finish')
        time.sleep(2)
    core = ['110000', '011111', '101111', '000100', '011011', '101011', '100000', '010000', '001011']
    old = [row['bits'] for row in read_json(probe.TEACHING)['examples']]
    pool = old + [''.join(map(str, x)) for x in itertools.product((0, 1), repeat=6)]
    selected = list(core)
    counts = Counter(classify(dict(zip('abcdef', map(int, bits))), new_policy()) for bits in selected)
    for bits in pool:
        label = classify(dict(zip('abcdef', map(int, bits))), new_policy())
        if bits not in selected and counts[label] < 5:
            selected.append(bits)
            counts[label] += 1
    assert len(selected) == 20 and set(counts.values()) == {5}
    examples = [{'id': f'S{i+1:02d}', 'values': list(map(int, bits)), 'bits': bits,
        'label': classify(dict(zip('abcdef', map(int, bits))), new_policy())} for i, bits in enumerate(selected)]
    certify(examples)
    probe.STUDY, probe.POLICY_TEXT, probe.policy = STUDY, TEXT, new_policy
    cases = [probe.prepare_case(e['values'], i, e['id'], 'fields', 'calibration') for i, e in enumerate(examples)]
    write_json(STUDY / 'teaching_set.json', {'policy': new_policy(), 'examples': examples,
        'class_counts': dict(counts), 'monotone_identifiability_states': 64})
    write_json(STUDY / 'plan.json', {'policy': 'M02-DANY', 'rules': ['ab -> P0', 'd -> P1', 'a OR b -> P2', 'else P3'],
        'definition_d': 'deadline present; all positive remaining hours count', 'profile': 'fields',
        'calibration_cases': cases, 'continue_to_44_unseen_states_only_if_at_least_19_of_20_correct': True,
        'skill_extraction_performed': False})
    rows = []
    for case in cases:
        write_json(STUDY / 'status.json', {'phase': 'calibration', 'completed': len(rows), 'current': case['id']})
        rows.append(probe.execute(case))
        write_json(STUDY / 'results.json', {'episodes': rows})
        write_json(STUDY / 'calibration_scores.json', probe.score(rows))
    calibrated = list(rows)
    verified = []
    if sum(r['correct'] for r in calibrated) >= 19:
        seen = set(selected)
        remaining = [x for x in itertools.product((0, 1), repeat=6) if ''.join(map(str, x)) not in seen]
        for i, values in enumerate(remaining):
            case = probe.prepare_case(values, i, f'V{i+1:02d}', 'fields', 'verification')
            write_json(STUDY / 'status.json', {'phase': 'verification', 'completed': len(verified), 'current': case['id']})
            row = probe.execute(case)
            verified.append(row)
            rows.append(row)
            write_json(STUDY / 'results.json', {'episodes': rows})
            write_json(STUDY / 'verification_scores.json', probe.score(verified))
    summary = {'policy': 'M02-DANY', 'calibration': probe.score(calibrated),
        'verification': probe.score(verified) if verified else None,
        'all_tested': probe.score(rows), 'full_64_checked': len(rows) == 64,
        'model_calls': len(rows), 'skill_extraction_performed': False,
        'known_policy_near_perfect_goal_reached': len(rows) == 64 and sum(r['correct'] for r in rows) >= 61}
    write_json(STUDY / 'summary.json', summary)
    lines = ['# 简化布尔表达式候选 M02', '',
        'd仍然是有截止为1、无截止为0。依次匹配q0=ab、q1=d、q2=a∨b，默认P3；c/e/f不参与。', '',
        '这是独立候选政策，未覆盖M01或M01-DANY的数据。20条赋值每类5条，并核验在单调规则范围内能唯一确定全部64种输入的分类。', '',
        f"校准：{summary['calibration']['correct']}/20。验证：" + (f"{summary['verification']['correct']}/44。" if verified else '未继续；20条校准尚未达到19条正确。'), '',
        '全部提供政策、一步分类、独立上下文、Qwen3-4B、GPU 8、temperature=0、原生thinking关闭。没有skill抽取。', '',
        '| ID | abcdef | 真值 | 提交 | 原始理由 |', '| --- | --- | --- | --- | --- |']
    for r in summary['all_tested']['errors']:
        lines.append(f"| {r['id']} | {r['bits']} | {r['expected']} | {r['predicted']} | {r['reason'].replace('|','/')} |")
    (STUDY / 'REPORT.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    archive = STUDY / 'simpler_policy_calibration_20261101.zip'
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive)})
    with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as output:
        for path in sorted(STUDY.rglob('*')):
            if path.is_file() and path != archive: output.write(path, str(path.relative_to(STUDY)))
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive), 'sha256': hashlib.sha256(archive.read_bytes()).hexdigest()})
    print(json.dumps({'policy': summary['policy'], 'calibration_correct': summary['calibration']['correct'],
        'verification': summary['verification']['correct'] if verified else None}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    try:
        run()
    except Exception as exc:
        if STUDY.exists(): write_json(STUDY / 'status.json', {'phase': 'error', 'error': repr(exc)})
        raise
