"""Create and certify a 20-example Boolean teaching set, without model trajectories."""
from __future__ import annotations
import argparse
import csv
import itertools
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VARIABLES = 'abcdef'
STATES = list(itertools.product((0, 1), repeat=6))
REPLACEMENTS = {6: '110111', 10: '101111', 12: '011111', 17: '101011'}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def classify(x):
    a, b, c, d, e, f = x
    if a and b and c:
        return 'P0'
    if (a and b) or d:
        return 'P1'
    if a or b:
        return 'P2'
    return 'P3'


def evaluate_policy(x, policy):
    features = dict(zip(VARIABLES, x))
    for rule in policy['rules']:
        if any(all(features[v] for v in term) for term in rule['any_of']):
            return rule['label']
    return policy['default']


def severity(label):
    return 3 - int(label[1])


def below(x, y):
    return all(a <= b for a, b in zip(x, y))


def bounds(rows, x):
    lows = [row for row in rows if below(row['values'], x)]
    highs = [row for row in rows if below(x, row['values'])]
    lower = max([severity(row['label']) for row in lows] + [0])
    upper = min([severity(row['label']) for row in highs] + [3])
    assert lower <= upper, 'Examples contradict monotonicity'
    return {'bits': ''.join(map(str, x)), 'lower_severity': lower, 'upper_severity': upper,
            'lower_witness': next((row['id'] for row in lows if severity(row['label']) == lower), 'P3_floor'),
            'upper_witness': next((row['id'] for row in highs if severity(row['label']) == upper), 'P0_ceiling'),
            'unique': lower == upper,
            'inferred_label': 'P' + str(3 - lower) if lower == upper else None,
            'target_label': classify(x)}


def closure(rows):
    return [bounds(rows, state) for state in STATES]


def minterm(x):
    return r'\,'.join(v if bit else r'\bar ' + v for v, bit in zip(VARIABLES, x))


def generate(source, destination):
    if destination.exists():
        raise ValueError('Output directory already exists; preserve the previous version')
    feature_map = read_json(source / 'designer/features.json')['features']
    key = read_json(source / 'designer/answer_key.json')['expected_priorities']
    policy = read_json(source / 'designer/policy.json')
    assert len(feature_map) == 20
    assert all(evaluate_policy(x, policy) == classify(x) for x in STATES)
    original, revised, changes = [], [], []
    for index in range(1, 21):
        mid = f'M{index:03d}'
        old = tuple(feature_map[mid][v] for v in VARIABLES)
        label = key[mid]
        assert classify(old) == label
        original.append({'id': f'H{index:02d}', 'values': old, 'label': label})
        new = tuple(map(int, REPLACEMENTS[index])) if index in REPLACEMENTS else old
        assert classify(new) == label
        row = {'id': f'H{index:02d}', 'bits': ''.join(map(str, new)), 'values': new,
               'features': dict(zip(VARIABLES, new)), 'bool_minterm_latex': minterm(new),
               'label': label, 'changed_from_original': old != new}
        revised.append(row)
        if old != new:
            changes.append({'id': row['id'], 'old_bits': ''.join(map(str, old)),
                            'new_bits': row['bits'], 'label': label})
    assert len({tuple(row['values']) for row in revised}) == 20
    assert Counter(row['label'] for row in revised) == {f'P{i}': 5 for i in range(4)}
    old_certificate, certificate = closure(original), closure(revised)
    assert all(row['unique'] and row['inferred_label'] == row['target_label'] for row in certificate)
    essential = []
    for index, row in enumerate(revised):
        if not all(x['unique'] for x in closure(revised[:index] + revised[index + 1:])):
            essential.append(row['id'])
    core = [row for row in revised if row['id'] in essential]
    assert len(core) == 11 and all(x['unique'] for x in closure(core))
    def alternative(x):
        a, b, c, d, e, f = x
        if (a and b and c) or (c and d and e and f):
            return 'P0'
        if (a and b) or d:
            return 'P1'
        return 'P2' if a or b else 'P3'
    assert all(alternative(row['values']) == row['label'] for row in original)
    assert any(alternative(row['values']) != row['label'] for row in revised)
    metadata = {
        'kind': 'designer_constructed_labeled_boolean_examples', 'instance': 'M01',
        'is_model_trajectory': False, 'variables': policy['variables'],
        'ordered_rules': ['P0 if abc', 'else P1 if ab OR d', 'else P2 if a OR b', 'else P3'],
        'hypothesis_class': {
            'features': 'All six features a..f are initially allowed to affect the label.',
            'order': 'P0 > P1 > P2 > P3 in severity',
            'restriction': 'Deterministic classifier; raising any bit from 0 to 1 cannot reduce severity.',
            'includes': 'All first-match priority lists whose predicates use positive literals with AND/OR.',
            'excludes': 'Arbitrary nonmonotone Boolean classifiers, including policies using negated rule literals.',
            'claim': 'Unique final classification function over all 64 states, not unique textual syntax of predicates.'},
        'class_counts': dict(sorted(Counter(row['label'] for row in revised).items())),
        'changed_examples': changes, 'examples': revised}
    audit = {'all_20_labels_match_target_policy': True, 'all_20_feature_vectors_distinct': True,
             'original_uniquely_determined_states': sum(row['unique'] for row in old_certificate),
             'revised_uniquely_determined_states': sum(row['unique'] for row in certificate),
             'total_states': 64, 'remaining_ambiguous_states': [],
             'essential_examples_within_this_set': essential,
             'eleven_example_core_also_determines_all_64': True,
             'original_counterexample': {'q0': 'abc OR cdef', 'q1': 'ab OR d', 'q2': 'a OR b',
                 'matches_all_original_20': True, 'differs_from_target': True},
             'certificate_explanation': 'For every x, monotonicity bounds severity(x) below by all labeled points <=x and above by all labeled points >=x. Equal lower/upper bounds uniquely force its label. Each certificate row records witnesses.'}
    assert audit['original_uniquely_determined_states'] == 42
    destination.mkdir(parents=True)
    write_json(destination / 'experiences.json', metadata)
    write_json(destination / 'validation.json', audit)
    write_json(destination / 'certificate_64.json', {'states': certificate})
    with (destination / 'experiences.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['id', *VARIABLES, 'priority', 'changed_from_original'])
        for row in revised:
            writer.writerow([row['id'], *row['values'], row['label'], row['changed_from_original']])
    lines = ['# M01：20 条可辨识的布尔经验', '',
        '规则依次首命中：q0=abc → P0；否则 q1=ab∨d → P1；否则 q2=a∨b → P2；其余 P3。', '',
        '保证范围：确定性、优先级顺序已知、任一输入从0变1不会降低优先级。允许e、f参与候选规则，并未预设它们无关。所有仅用正向AND/OR条件的首命中政策都属于这个范围。', '',
        '在此范围内，以下20条唯一确定全部64个输入的分类。若允许任意非单调规则，20条不能保证唯一恢复64种输入的标签。这里保证分类函数，表达式仍可能存在等价写法。', '',
        '与原表相比仅修改H06、H10、H12、H17，类别分布保持每类5条。字母表示1，加横线表示0。', '',
        '| 编号 | abcdef位向量 | 布尔表示 | 正确标签 |', '| --- | --- | --- | --- |']
    for row in revised:
        lines.append(f"| {row['id']} | {row['bits']} | ${row['bool_minterm_latex']}$ | {row['label']} |")
    lines += ['', '## 关键证据', '',
        '- H08=111000为P0；H12=011111、H10=101111、H06=110111均为P1。结合单调性，abc同时成立充分，且缺少其中任一项都不能为P0，因此P0当且仅当abc。',
        '- H11=110000、H02=000100为P1；H09=011011、H17=101011为P2。它们共同确定“至少P1”的条件为ab∨d；P0优先匹配。',
        '- H03=100000、H16=010000为P2；H07=001011为P3。共同确定“至少P2”的条件为a∨b∨d；前两级已处理d，剩下P2条件可写为a∨b。',
        '- e、f在上下边界覆盖中可以自由变化，仍然得到唯一标签，因此其不影响分类的结论也由样例加上述规则范围推出。', '',
        '11条核心证据：' + '、'.join(essential) + '。其余9条保留类别平衡并补充对照。', '',
        '## 穷举验证', '',
        '原表仅有42/64种输入被单调性约束唯一确定；新表为64/64。certificate_64.json为每个输入提供上下界和对应经验编号。', '',
        '原表不能排除q0′=abc∨cdef，其余规则不变：该替代政策在原20条上全对，但会把011111和101111判成P0。新H12和H10明确将它们标成P1，排除了该政策。', '',
        '这批文件只记录设计的输入赋值和正确标签；后续邮件与轨迹扩展应保持这些事实和标签对应关系。原始实跑风格参考仍保存在style_study_20261031。', '']
    (destination / 'EXPERIENCES.md').write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps({'out': str(destination.resolve()), **audit}, ensure_ascii=True, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=ROOT / 'data')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    generate(args.source, args.out)


if __name__ == '__main__':
    main()
