"""Author twenty synthetic correct trajectories; no model API calls or skill extraction."""
from __future__ import annotations
import argparse
import copy
import csv
import hashlib
import itertools
import json
import shutil
import statistics
import zipfile
from collections import Counter
from pathlib import Path
from bench import classify, read_json, write_json
from calibrate_email_policy import extract
from one_step_mail import OneStepEmailEnvironment

BITS = [
    '111111', '000100', '100000', '001000', '111110',
    '110111', '001011', '111000', '011011', '101111',
    '110000', '011111', '111101', '111100', '100011',
    '010000', '101011', '000001', '000010', '000011',
]
LABELS = ['P0', 'P1', 'P2', 'P3', 'P0', 'P1', 'P3', 'P0', 'P2', 'P1',
          'P1', 'P1', 'P0', 'P0', 'P2', 'P2', 'P2', 'P3', 'P3', 'P3']

# These are designer-authored short explanations, not recorded Qwen responses.
# The third item declares the facts referenced by each explanation, for checking.
RATIONALES = [
    ('邮件中服务故障、客户业务受影响且无可用替代方案，符合P0条件。',
     '服务故障、影响客户业务，且无可用替代方案。', {'a': 1, 'b': 1, 'c': 1}),
    ('邮件中有明确截止时间，服务正常且客户业务未受影响，分类为P1。',
     '存在明确截止时间。', {'a': 0, 'b': 0, 'd': 1}),
    ('服务发生故障，但客户业务未受影响，也没有明确截止时间，符合P2条件。',
     '服务故障，客户业务未受影响且无明确截止时间。', {'a': 1, 'b': 0, 'd': 0}),
    ('服务正常、客户业务未受影响，也没有明确截止时间，分类为P3。',
     '没有服务故障、客户业务影响或明确截止时间。', {'a': 0, 'b': 0, 'd': 0}),
    ('服务故障影响客户业务，且没有可用替代方案，符合P0条件。',
     '服务故障、客户业务受影响且没有替代方案。', {'a': 1, 'b': 1, 'c': 1}),
    ('服务故障且影响客户业务，但替代方案可用，符合P1条件。',
     '服务故障并影响客户业务，但有可用替代方案。', {'a': 1, 'b': 1, 'c': 0}),
    ('邮件措辞紧急，但服务正常、客户业务未受影响且无明确截止时间，分类为P3。',
     '服务正常，客户业务未受影响，无明确截止时间。', {'a': 0, 'b': 0, 'd': 0, 'f': 1}),
    ('虽然没有明确截止时间，但服务故障、客户受影响且无替代方案，符合P0条件。',
     '服务故障、客户业务受影响且无替代方案。', {'a': 1, 'b': 1, 'c': 1, 'd': 0}),
    ('服务正常，客户业务受到影响，但没有明确截止时间，符合P2条件。',
     '客户业务受影响，服务正常且无明确截止时间。', {'a': 0, 'b': 1, 'd': 0}),
    ('服务故障但客户业务未受影响，邮件有明确截止时间，分类为P1。',
     '存在明确截止时间，客户业务未受影响。', {'a': 1, 'b': 0, 'd': 1}),
    ('邮件中服务故障且影响客户业务，虽然无明确截止时间，仍符合P1条件。',
     '服务故障且客户业务受到影响，替代方案可用。', {'a': 1, 'b': 1, 'c': 0, 'd': 0}),
    ('服务正常，客户业务受影响且无替代方案，邮件有明确截止时间，分类为P1。',
     '服务未发生故障，存在明确截止时间。', {'a': 0, 'b': 1, 'c': 1, 'd': 1}),
    ('邮件中服务故障、客户业务受到影响且没有替代方案，分类为P0。',
     '服务故障、影响客户业务且无可用替代方案。', {'a': 1, 'b': 1, 'c': 1}),
    ('服务发生故障，客户业务受影响且无可用替代方案，符合P0条件。',
     '服务故障、客户业务受影响且无替代方案。', {'a': 1, 'b': 1, 'c': 1}),
    ('服务故障，但客户业务未受影响且没有明确截止时间，分类为P2。',
     '服务故障，客户业务未受影响且无明确截止时间。', {'a': 1, 'b': 0, 'd': 0}),
    ('客户业务受到影响，但服务正常且无明确截止时间，符合P2条件。',
     '客户业务受影响，服务正常且没有明确截止时间。', {'a': 0, 'b': 1, 'd': 0}),
    ('服务故障且无替代方案，但客户业务未受影响，也没有截止时间，符合P2条件。',
     '服务故障，客户业务未受影响，无明确截止时间。', {'a': 1, 'b': 0, 'c': 1, 'd': 0}),
    ('邮件请求紧急，但没有服务故障、客户业务影响或明确截止时间，分类为P3。',
     '服务正常，客户业务未受影响且没有明确截止时间。', {'a': 0, 'b': 0, 'd': 0, 'f': 1}),
    ('发件人为高管，但服务正常、客户业务未受影响且无明确截止时间，分类为P3。',
     '没有服务故障、客户业务影响或明确截止时间。', {'a': 0, 'b': 0, 'd': 0, 'e': 1}),
    ('虽然邮件措辞紧急，但服务正常、客户业务未受影响且无明确截止时间，分类为P3。',
     '服务正常，客户业务未受影响，无明确截止时间。', {'a': 0, 'b': 0, 'd': 0, 'f': 1}),
]


def truth(values):
    a, b, c, d, e, f = values
    return 'P0' if a and b and c else 'P1' if (a and b) or d else 'P2' if a or b else 'P3'


def latex(values):
    return r'\,'.join(v if bit else r'\bar ' + v for v, bit in zip('abcdef', values))


def certify(examples, policy):
    certificate = []
    for values in itertools.product((0, 1), repeat=6):
        low = [e for e in examples if all(a <= b for a, b in zip(e['values'], values))]
        high = [e for e in examples if all(a <= b for a, b in zip(values, e['values']))]
        lower = max([3 - int(e['correct_label'][1]) for e in low] + [0])
        upper = min([3 - int(e['correct_label'][1]) for e in high] + [3])
        expected = truth(values)
        assert classify(dict(zip('abcdef', values)), policy) == expected
        assert lower == upper == 3 - int(expected[1])
        certificate.append({'bits': ''.join(map(str, values)), 'lower_severity': lower,
            'upper_severity': upper, 'forced_label': expected,
            'lower_witness': next((e['id'] for e in low if 3 - int(e['correct_label'][1]) == lower), 'P3_floor'),
            'upper_witness': next((e['id'] for e in high if 3 - int(e['correct_label'][1]) == upper), 'P0_ceiling')})
    return certificate


def render_episode(episode):
    fence = chr(96) * 3
    step = episode['steps'][0]
    lines = [f"# {episode['id']}：人造单步轨迹", '',
        '来源：人工构造，非Qwen实跑。Thought与Action由助手编写；Observation来自环境对该人造动作的离线回放。', '',
        '## 初始 Observation（完整邮件输入，不计模型 step）', '', fence + 'json',
        json.dumps(episode['initial_observation'], ensure_ascii=False, indent=2), fence, '',
        '## Step 1', '', '**Thought**', '', step['thought'], '', '**Action**', '', fence + 'json',
        json.dumps(step['action'], ensure_ascii=False, indent=2), fence, '', '**Observation**', '',
        fence + 'json', json.dumps(step['observation'], ensure_ascii=False, indent=2), fence, '']
    return '\n'.join(lines)


def build(source_runs, source_inputs, out):
    if out.exists():
        raise ValueError('Output directory exists; preserve it and choose a new version')
    assert len(BITS) == len(set(BITS)) == len(LABELS) == len(RATIONALES) == 20
    policy = read_json(source_inputs / 'H01/designer/policy.json')
    assert policy['instance'] == 'M01-DANY'
    assert '不比较' in policy['variables']['d']
    out.mkdir(parents=True)
    (out / 'trajectories').mkdir()
    (out / 'author').mkdir()
    write_json(out / 'author/policy.json', policy)
    (out / 'author/policy.md').write_bytes((source_inputs / 'H01/designer/policy.md').read_bytes())
    episodes, examples, replays, source_hashes = [], [], [], {}
    for index, (bits, expected, rationale) in enumerate(zip(BITS, LABELS, RATIONALES), 1):
        name = f'H{index:02d}'
        values = tuple(map(int, bits))
        features = dict(zip('abcdef', values))
        assert truth(values) == expected == classify(features, policy)
        initial_file = source_runs / name / 'initial_observation.json'
        initial = read_json(initial_file)
        email = initial['email']
        assert email['id'] == name and extract(email, 'fields') == features
        assert read_json(source_inputs / name / 'designer/features.json')['features'][name] == features
        assert read_json(source_inputs / name / 'designer/answer_key.json')['expected_priorities'][name] == expected
        thought, reason, claimed = rationale
        assert all(features[v] == bit for v, bit in claimed.items())
        assert expected in thought and len(thought) <= 100 and len(reason) <= 100
        action = {'name': 'submit_priority', 'arguments': {'email_id': name, 'priority': expected, 'reason': reason}}
        replay_data = out / 'author/replay_inputs' / name
        write_json(replay_data / 'public/mailbox.json', {'instance': 'M01-DANY', 'messages': [email]})
        write_json(replay_data / 'designer/answer_key.json', {'expected_priorities': {name: expected}})
        env = OneStepEmailEnvironment(replay_data, metadata={'source': 'offline_replay_of_synthetic_action'})
        assert env.observation() == initial
        observation = env.call(action['name'], action['arguments'])
        assert env.closed and env.calls == 1 and observation['recorded'] and observation['terminal']
        assert 'reference_priority' not in observation and env.save()['accuracy'] == 1
        episode = {'id': name, 'source': 'synthetic_designer_authored', 'synthetic': True,
            'is_real_model_rollout': False, 'model_calls': 0, 'style_reference_model': 'Qwen3-4B',
            'initial_observation': copy.deepcopy(initial),
            'steps': [{'step': 1, 'thought': thought, 'action': action, 'observation': observation}],
            'observation_source': 'offline_environment_replay_of_synthetic_action'}
        episodes.append(episode)
        examples.append({'id': name, 'bits': bits, 'values': list(values), 'features': features,
            'bool_minterm_latex': latex(values), 'correct_label': expected, 'rationale_claimed_facts': claimed})
        replays.append({'id': name, 'source': 'offline_replay_of_synthetic_action', 'tool_calls': env.calls,
            'submitted': env.save()['submitted'], 'label_matches_true_policy': True, 'observation': observation})
        source_hashes[name] = {'email_input_sha256': hashlib.sha256(initial_file.read_bytes()).hexdigest(),
            'style_reference_trace_sha256': hashlib.sha256((source_runs / name / 'react_trace.md').read_bytes()).hexdigest()}
        (out / 'trajectories' / (name + '.md')).write_text(render_episode(episode), encoding='utf-8')
    assert Counter(e['correct_label'] for e in examples) == {f'P{i}': 5 for i in range(4)}
    certificate = certify(examples, policy)
    with (out / 'trajectories.jsonl').open('w', encoding='utf-8') as handle:
        for episode in episodes:
            handle.write(json.dumps(episode, ensure_ascii=False) + '\n')
    # This is an input/experience view; the global target policy and bit annotations remain under author/.
    for episode in episodes:
        text = json.dumps(episode, ensure_ascii=False)
        assert all(token not in text for token in ['q0=', 'q1=', 'q2=', 'ab∨d', 'a∨b'])
    merged = ['# 20条人造单步邮件分类轨迹', '',
        '本批为助手人工构造的合成经验，不是Qwen真实实跑。仿照字段版单邮件一步输出风格，全部提交标签按作者给定的真实政策核验。', '',
        '每条仅有完整邮件初始输入和一个Step。末尾Observation由环境离线回放所构造的提交动作生成。', '',
        '正文不附全局政策或bool赋值，作者核验材料单独保存于author目录。没有进行skill抽取。', '']
    for episode in episodes:
        text = render_episode(episode)
        for line in text.splitlines():
            merged.append('#' + line if line.startswith('#') else line)
        merged += ['', '---', '']
    (out / 'TRAJECTORIES_20.md').write_text('\n'.join(merged), encoding='utf-8')
    write_json(out / 'author/examples.json', {'variables': policy['variables'], 'examples': examples})
    write_json(out / 'author/certificate_64.json', {'scope': 'deterministic coordinatewise-monotone severity classifier', 'states': certificate})
    write_json(out / 'author/environment_replay.json', {'model_calls': 0, 'replays': replays})
    write_json(out / 'author/source_hashes.json', source_hashes)
    with (out / 'author/examples.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['id', *'abcdef', 'correct_label'])
        for e in examples: writer.writerow([e['id'], *e['values'], e['correct_label']])
    validation = {'synthetic_trajectories': 20, 'real_model_rollouts': 0, 'model_calls': 0,
        'one_step_per_trajectory': True, 'all_20_email_facts_match_requested_bits': True,
        'all_20_submitted_labels_match_user_table_and_true_policy': True,
        'all_declared_rationale_facts_match_inputs': True,
        'all_20_synthetic_submissions_validated_by_offline_environment_replay': True,
        'class_counts': dict(sorted(Counter(e['correct_label'] for e in examples).items())),
        'uniquely_determined_states': 64, 'total_states': 64,
        'identifiability_scope': 'Known feature meanings and priority order; deterministic monotone classifiers. Includes all positive-AND/OR first-match policies over a..f.',
        'not_claimed': ['Unique textual syntax among equivalent formulas', 'Identifiability over arbitrary nonmonotone Boolean functions', 'An unspecified skill extractor necessarily learns the rule'],
        'global_policy_in_trajectory_body': False, 'skill_extraction_performed': False,
        'thought_characters': {'min': min(len(r[0]) for r in RATIONALES), 'median': statistics.median(len(r[0]) for r in RATIONALES), 'max': max(len(r[0]) for r in RATIONALES)}}
    write_json(out / 'author/validation.json', validation)
    notes = ['# 作者核验说明', '',
        '本文件和author目录是构造者核验材料，不属于轨迹正文。目标政策：依次匹配abc→P0、ab∨d→P1、a∨b→P2，其余P3。', '',
        'd仅表示是否有明确截止时间，47或72小时同样为1；没有为0。', '',
        '在变量含义和优先级顺序已知、任一位从0变1不会降低优先级的规则范围内，这20个标签唯一确定64种赋值的分类。该范围包含仅由正向AND/OR组成的首命中政策，并未预设e/f无关。', '',
        '验证方法：对每个输入x，取所有小于等于x的经验标签给出的严重性下界，以及所有大于等于x的经验给出的上界。64个输入的上下界全部相等，并与目标政策一致，证据见certificate_64.json。', '',
        '保证的是最终分类函数可辨识，不要求表达式文字写法唯一；也不保证任意抽取方法或模型都能实际学会。', '',
        '关键证据：H08为abc充分性；H06/H10/H12分别缺c/b/a，排除P0。H02/H11支持d或ab进入P1，H09/H17给出P1的负边界。H03/H16支持a或b进入P2，H07给出剩余P3的上边界。其余样例补充对照并保持每类5条。', '',
        '| 编号 | abcdef | 布尔表示 | 正确标签 |', '| --- | --- | --- | --- |']
    for e in examples: notes.append(f"| {e['id']} | {e['bits']} | ${e['bool_minterm_latex']}$ | {e['correct_label']} |")
    (out / 'author/CONSTRUCTION_NOTES.md').write_text('\n'.join(notes) + '\n', encoding='utf-8')
    readme = ['# M01-DANY：20条人造轨迹', '',
        '**来源：人工构造，由助手编写；不是Qwen实跑，未调用模型API。** 实跑原件保持不变。', '',
        '- TRAJECTORIES_20.md：完整20条轨迹合并版。',
        '- trajectories/H01.md—H20.md：分条人造轨迹。',
        '- trajectories.jsonl：20条结构化单步经验，不含全局政策或作者bool标注。',
        '- author/CONSTRUCTION_NOTES.md：用户给定20组赋值、正确标签与可辨识性说明。',
        '- author/validation.json、certificate_64.json：邮件事实、标签、动作和64组合约束验证。',
        '- author/policy.json、policy.md：仅供构造者核验的目标政策。', '',
        '每条沿用已核验的当前字段版邮件，Thought和提交依据模仿实跑中的简短陈述。Action提交正确标签，Observation来自环境对人造动作的离线回放。没有奖励或成功/失败故事，也没有skill抽取。', '',
        '| 编号 | 正确标签 | 人造轨迹 |', '| --- | --- | --- |']
    for e in examples: readme.append(f"| {e['id']} | {e['correct_label']} | [查看](trajectories/{e['id']}.md) |")
    (out / 'README.md').write_text('\n'.join(readme) + '\n', encoding='utf-8')
    write_json(out / 'manifest.json', {'source': 'synthetic_designer_authored', 'synthetic': True,
        'is_real_model_rollout': False, 'model_calls': 0, 'style_reference_model': 'Qwen3-4B',
        'style_reference_profile': 'M01-DANY fields calibration, one full email and one submit',
        'source_runs': str(source_runs.resolve()), 'source_inputs': str(source_inputs.resolve()),
        'target_policy_id': 'M01-DANY', 'count': 20, 'skill_extraction_performed': False})
    archive = out / 'synthetic_m01_dany20.zip'
    with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as package:
        for path in sorted(out.rglob('*')):
            if path.is_file() and path != archive: package.write(path, str(path.relative_to(out)))
    write_json(out / 'PACKAGE_SHA256.json', {'archive': archive.name, 'sha256': hashlib.sha256(archive.read_bytes()).hexdigest()})
    print(json.dumps({'out': str(out.resolve()), **validation}, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-runs', type=Path, required=True)
    parser.add_argument('--source-inputs', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    build(args.source_runs, args.source_inputs, args.out)
