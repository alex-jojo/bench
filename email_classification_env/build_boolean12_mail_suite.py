"""Build twelve isolated Boolean mail tasks; offline labels and synthetic traces only."""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import itertools
import json
import random
import re
import statistics
import zipfile
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

from bench import classify as dnf_classify, read_json, write_json
from one_step_mail import OneStepEmailEnvironment, build_prompt
from boolean12_mail_content_v1 import EXTRA_EMAILS

RULES = [
    ('M01', 'a and b and c', '(a and b) or d', 'a or b'),
    ('M02', 'a and (b or c)', 'a or (b and d)', 'b or d'),
    ('M03', '(a and b) or (c and d)', 'a or c', 'b or d'),
    ('M04', '(a and b and c) or (d and e)', '(a and b) or d', 'a or b or e'),
    ('M05', '(a or b) and c', '(a and b) or d', 'a or b'),
    ('M06', 'a and b and (c or d)', '(a and b) or (c and d)', 'a or b or c or d'),
    ('M07', '(a and b) or (a and c) or (b and c)', 'a or b or (c and d)', 'c or d'),
    ('M08', 'a and b and c', '(a or b) and (d or e)', 'a or b or d or e'),
    ('M09', 'a and b and c and d', '(a and b) or (c and d)', 'a or b or c or d'),
    ('M10', 'a and b and (c or (d and e))', '(a and b) or (c and d)', 'a or b or d'),
    ('M11', '(a and c) or (b and d and e)', '(a and b) or (c and d)', 'a or b or d'),
    ('M12', '(a and b and c) or (d and e and f)', '(a and b) or (d and e)', 'a or b or d or e'),
]
STATES = list(itertools.product((0, 1), repeat=6))
VARIABLES = {'a': '服务发生故障', 'b': '客户业务受到影响', 'c': '没有可用替代方案',
             'd': '存在明确截止时间；不比较剩余小时数', 'e': '发件人是高管', 'f': '使用紧急措辞'}
FACTS = {'a': ('系统运行正常', '服务进程发生故障'), 'b': ('客户业务照常', '客户业务受阻'),
         'c': ('有已验证的替代办法', '没有可接替的办法'),
         'd': ('未约定交付时间', '已约定交付时间'),
         'e': ('发件人为普通岗位', '发件人为高管'), 'f': ('语气平常', '正文要求立即处理')}
INSTRUCTION = ('本任务只处理一封完整邮件。d仅表示有无明确截止时间：有就是1，没有就是0。'
               '剩余6、24、47或72小时都属于有明确截止时间，不需要比较小时数。\n')
HYPOTHESIS = 'deterministic monotonic severity classifiers on six bits, P0>P1>P2>P3; not arbitrary Boolean functions'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))


def jsonl(path, rows):
    write(path, ''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in rows))


def bits(x):
    return ''.join(map(str, x))


def below(x, y):
    return all(a <= b for a, b in zip(x, y))


def severity(x, expressions):
    env = dict(zip('abcdef', x))
    for i, expression in enumerate(expressions):
        if eval(expression, {'__builtins__': {}}, env):
            return 3 - i
    return 0


def label(value):
    return f'P{3-value}'


def dnf(node):
    if isinstance(node, ast.Name):
        return [node.id]
    assert isinstance(node, ast.BoolOp)
    groups = [dnf(x) for x in node.values]
    if isinstance(node.op, ast.Or):
        return sorted(set(itertools.chain.from_iterable(groups)))
    assert isinstance(node.op, ast.And)
    return sorted(set(''.join(sorted(set(''.join(terms)))) for terms in itertools.product(*groups)))


def policy_object(expressions):
    return {'rules': [{'label': f'P{i}', 'any_of': dnf(ast.parse(expr, mode='eval').body)}
                      for i, expr in enumerate(expressions)], 'default': 'P3'}


def core_set(values):
    core = set()
    for threshold in (1, 2, 3):
        for x in STATES:
            lower_neighbors = [x[:j] + (0,) + x[j + 1:] for j in range(6) if x[j]]
            upper_neighbors = [x[:j] + (1,) + x[j + 1:] for j in range(6) if not x[j]]
            if values[x] >= threshold and all(values[y] < threshold for y in lower_neighbors):
                core.add(x)
            if values[x] < threshold and all(values[y] >= threshold for y in upper_neighbors):
                core.add(x)
    return core


def certificate(values, teaching):
    rows = []
    for x in STATES:
        lower = max([(values[y], qid) for qid, y in teaching if below(y, x)] + [(0, 'P3_floor')])
        upper = min([(values[y], qid) for qid, y in teaching if below(x, y)] + [(3, 'P0_ceiling')])
        rows.append({'bits': bits(x), 'target_label': label(values[x]),
                     'lower_severity': lower[0], 'lower_witness': lower[1],
                     'upper_severity': upper[0], 'upper_witness': upper[1],
                     'unique': lower[0] == upper[0] == values[x]})
    return rows


def tie(instance, split, x):
    return hashlib.sha256(f'{instance}/{split}/{bits(x)}'.encode()).hexdigest()


def diverse_pick(candidates, selected, values, instance, split, relevant, training=()):
    # Preserve unseen relevant patterns for tests whenever the teaching core allows it.
    seen = {tuple(x[j] for j in relevant) for x in selected}
    train_patterns = {tuple(x[j] for j in relevant) for x in training}
    def key(x):
        pattern = tuple(x[j] for j in relevant)
        boundary = sum(values[x] != values[x[:j] + (1-x[j],) + x[j+1:]] for j in range(6))
        distance = min([sum(a != b for a, b in zip(x, y)) for y in selected] + [6])
        if split == 'train':
            return (pattern in seen, boundary, distance, tie(instance, split, x))
        return (pattern not in train_patterns, pattern not in seen, boundary, distance, tie(instance, split, x))
    return max(candidates, key=key)


def choose_states(instance, values):
    relevant = [j for j in range(6) if any(values[x] != values[x[:j] + (1-x[j],) + x[j+1:]] for x in STATES)]
    core = core_set(values)
    train = set(core)
    totals = Counter(values.values())
    while len(train) < 20:
        counts = Counter(values[x] for x in train)
        eligible = [x for x in STATES if x not in train and counts[values[x]] < totals[values[x]] - 3]
        minimum = min(counts[values[x]] for x in eligible)
        eligible = [x for x in eligible if counts[values[x]] == minimum]
        train.add(diverse_pick(eligible, train, values, instance, 'train', relevant))
    test = set()
    remaining = set(STATES) - train
    while len(test) < 30:
        counts = Counter(values[x] for x in test)
        eligible = list(remaining - test)
        minimum = min(counts[values[x]] for x in eligible)
        eligible = [x for x in eligible if counts[values[x]] == minimum]
        test.add(diverse_pick(eligible, test, values, instance, 'test', relevant, training=train))
    train, test = sorted(train), sorted(test)
    random.Random(instance + '/train/order/v1').shuffle(train)
    random.Random(instance + '/test/order/v1').shuffle(test)
    assert len(set(train) | set(test)) == 50 and core <= set(train)
    return train, test


def minterm(x):
    return r'\,'.join(v if bit else r'\bar{' + v + '}' for v, bit in zip('abcdef', x))


def explanation(x, values):
    # A short, correct sufficient description, certified against all64 states.
    for size in range(1, 7):
        subsets = list(itertools.combinations(range(6), size))
        for subset in subsets:
            if all(values[y] == values[x] for y in STATES if all(y[j] == x[j] for j in subset)):
                clauses = [FACTS['abcdef'[j]][x[j]] for j in subset]
                reason = '、'.join(clauses) + '。'
                thought = '、'.join(clauses) + f'，按本组织分类经验归为{label(values[x])}。'
                return thought, reason, {'abcdef'[j]: x[j] for j in subset}
    raise AssertionError('Full assignment always fixes its label')


def policy_text(instance, expressions, relevant):
    lines = [f'# {instance}：组织内部邮件分级政策', '', '变量定义：']
    lines += [f'{v}：{text}。' for v, text in VARIABLES.items()]
    lines += ['', '依次检查下列规则，命中第一条后停止：']
    for i, expression in enumerate(expressions):
        lines.append(f'{i+1}. ' + ('否则，' if i else '') + expression.replace(' and ', ' ∧ ').replace(' or ', ' ∨ ') + f' 成立时，分为P{i}。')
    lines += ['4. 其余分为P3。', '', '∧表示AND，∨表示OR。未参与这些表达式的因素不决定本组织的类别。',
              '相关因素：' + '、'.join(relevant) + '。', '']
    return '\n'.join(lines)


def load_bank(source):
    evidence = read_json(source / 'author/feature_evidence.json')['items']
    bank = {}
    for split in ('training20', 'test30'):
        qs = {q['id']: q for q in map(json.loads, (source / split / 'public/questions.jsonl').read_text(encoding='utf-8').splitlines())}
        for row in read_json(source / split / 'author/answer_key.json')['answers']:
            x = tuple(map(int, row['bits']))
            bank[x] = {'mail': qs[row['id']]['initial_observation']['email'],
                       'evidence': evidence[row['id']]['evidence'], 'deadline': evidence[row['id']]['deadline'],
                       'source': 'frozen_natural_mail_v1', 'source_id': row['id']}
    assert len(bank) == 50
    for number, (state, (name, role, subject, parts)) in enumerate(EXTRA_EMAILS.items(), 1):
        x = tuple(map(int, state))
        assert x not in bank and set(''.join(tags for tags, _ in parts)) == set('abcdf')
        body = '各位同事好，\n\n' + ''.join(s for _, s in parts[:2]) + '\n\n' + ''.join(s for _, s in parts[2:])
        body += '\n\n' + name + '\n' + role + '｜云舟科技'
        mail = {'id': f'B{number:02d}', 'thread_id': f'boolean12-bank-B{number:02d}',
                'received_at': f'2026-11-01T15:{number:02d}:00+08:00',
                'from': {'name': name, 'role': role, 'email': f'colleague{number:02d}@yunzhou.example'},
                'to': ['ops-desk@yunzhou.example'], 'subject': subject, 'body': body}
        ev = {v: {'value': x['abcdef'.index(v)], 'source': 'email.body', 'quote': sentence}
              for tags, sentence in parts for v in tags}
        ev['e'] = {'value': x[4], 'source': 'email.from.role and signature', 'quote': role}
        matches = re.findall(r'11月(\d{2})日(\d{2}):(\d{2})', body)
        assert bool(matches) == bool(x[3]) and len(matches) <= 1
        deadline = (f'2026-11-{matches[0][0]}T{matches[0][1]}:{matches[0][2]}:00+08:00' if matches else None)
        bank[x] = {'mail': mail, 'evidence': ev, 'deadline': deadline,
                   'source': 'new_author_written_boolean12_v1', 'source_id': f'B{number:02d}'}
    assert set(bank) == set(STATES)
    for x, row in bank.items():
        mail = row['mail']; text = mail['subject'] + mail['body']
        assert set(row['evidence']) == set('abcdef')
        assert all(e['value'] == x['abcdef'.index(v)] and e['quote'] in mail['body'] for v, e in row['evidence'].items())
        assert ('首席' in mail['from']['role'] or '总裁' in mail['from']['role']) == bool(x[4])
        assert any(w in text for w in ('紧急', '立即', '立刻', '马上', '很急', '着急', '尽快')) == bool(x[5])
        assert not re.search(r'\bP[0-3]\b|[abcdef]\s*=\s*[01]|服务状态：|客户业务影响：|可用替代方案：', text)
        assert bool(row['deadline']) == bool(x[3])
        if row['deadline']:
            assert datetime.fromisoformat(row['deadline']) > datetime.fromisoformat(mail['received_at'])
    assert len({r['mail']['body'] for r in bank.values()}) == 64
    return bank


def question(mail):
    return {'id': mail['id'], 'initial_observation': {'task': '根据下面完整邮件提交一次P0/P1/P2/P3分类，提交后任务结束。',
            'email': mail, 'email_count': 1, 'feedback_mode': 'record_only', 'terminal': False}}


def render_mail(mail):
    return f"发件人：{mail['from']['name']}（{mail['from']['role']}）\n\n收件时间：{mail['received_at']}\n\n主题：{mail['subject']}\n\n{mail['body']}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--natural-source', type=Path, required=True)
    parser.add_argument('--synthetic-source', type=Path, required=True)
    parser.add_argument('--design', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Never replace a frozen or previous suite'
    design = read_json(args.design)
    assert [(r['id'], *r['q']) for r in design['candidates']] == RULES
    source_demos = args.synthetic_source / 'trajectories.jsonl'
    assert sha(source_demos) == '86c5d34bef8bb380306696e4b78d27cf379d20de2c1168343afc409e7a3bcaf1'
    old_demos = {r['id']: r for r in map(json.loads, source_demos.read_text(encoding='utf-8').splitlines())}
    source_files = [source_demos, args.natural_source / 'training20/public/questions.jsonl',
                    args.natural_source / 'test30/public/questions.jsonl', args.natural_source / 'test30/author/policy.md']
    source_hashes = {str(p.resolve()): sha(p) for p in source_files}
    bank = load_bank(args.natural_source)
    args.out.mkdir(parents=True)
    write_json(args.out / 'author/source_hashes.json', source_hashes)
    write_json(args.out / 'author/mail_bank64.json', {'author_only': True,
        'note': 'Shared controlled stimuli across policies; do not provide this64-state bank to any actor.',
        'items': [{'bits': bits(x), **bank[x]} for x in STATES]})
    summaries = []
    all_body_counts = Counter()
    for instance, *expressions in RULES:
        root = args.out / 'instances' / instance
        values = {x: severity(x, expressions) for x in STATES}
        policy = policy_object(expressions)
        assert all(dnf_classify(dict(zip('abcdef', x)), policy) == label(values[x]) for x in STATES)
        assert all(values[x] <= values[y] for x in STATES for y in STATES if below(x, y))
        relevant = [v for j, v in enumerate('abcdef') if any(values[x] != values[x[:j] + (1-x[j],) + x[j+1:]] for x in STATES)]
        if instance == 'M01':
            states = {}
            for split in ('training20', 'test30'):
                states[split] = [tuple(map(int, r['bits'])) for r in read_json(args.natural_source / split / 'author/answer_key.json')['answers']]
            train, test = states['training20'], states['test30']
            policy_md = (args.natural_source / 'test30/author/policy.md').read_text(encoding='utf-8')
            instruction = (args.natural_source / 'test30/public/instruction.md').read_text(encoding='utf-8')
        else:
            train, test = choose_states(instance, values)
            policy_md = policy_text(instance, expressions, relevant)
            instruction = INSTRUCTION
        assert len(set(train)) == 20 and len(set(test)) == 30 and not set(train) & set(test)
        proof = certificate(values, [(f'H{i:02d}', x) for i, x in enumerate(train, 1)])
        assert all(p['unique'] for p in proof)
        assert len(core_set(values)) <= 20
        write_json(root / 'author/certificate_64.json', {'hypothesis_class': HYPOTHESIS, 'states': proof})
        write_json(root / 'author/policy.json', policy)
        write(root / 'author/policy.md', policy_md)
        write_json(root / 'author/reserve14.json', {'author_only': True, 'items': [
            {'bits': bits(x), 'correct_label': label(values[x])} for x in STATES if x not in set(train) | set(test)]})
        write_json(root / 'author/truth_table64.json', {'items': [{'bits': bits(x), 'correct_label': label(values[x])} for x in STATES]})
        trajectories, feature_items, rationale_claims, split_counts = [], {}, {}, {}
        offline_replays = 0
        for split, selected, prefix in [('training20', train, 'H'), ('test30', test, 'T')]:
            qs, keys = [], []
            md = [f'# {instance}：' + ('20封学习邮件' if prefix == 'H' else '30封测试邮件'), '', '本文件仅含自然邮件，不含布尔赋值和正确标签。', '']
            for number, x in enumerate(selected, 1):
                qid = f'{prefix}{number:02d}'
                mail = copy.deepcopy(bank[x]['mail'])
                if instance != 'M01':
                    mail.update(id=qid, thread_id=f'boolean12-v2-{instance}-{qid}')
                assert mail['id'] == qid
                gold = label(values[x])
                q = question(mail)
                qs.append(q)
                keys.append({'id': qid, 'bits': bits(x), 'features': dict(zip('abcdef', x)),
                             'correct_label': gold, 'bool_minterm_latex': minterm(x)})
                feature_items[qid] = {'bits': bits(x), 'correct_label': gold, 'deadline': bank[x]['deadline'],
                    'evidence': bank[x]['evidence'], 'bank_source': bank[x]['source'], 'bank_source_id': bank[x]['source_id'],
                    'semantic_review': 'author annotated and reviewed; quote membership checked, not independent blind annotation'}
                episode = root / 'episodes' / qid
                write_json(episode / 'public/mailbox.json', {'instance': instance, 'messages': [mail]})
                write(episode / 'public/instruction.md', instruction)
                write(episode / 'designer/policy.md', policy_md)
                write_json(episode / 'designer/policy.json', policy)
                write_json(episode / 'designer/answer_key.json', {'expected_priorities': {qid: gold}})
                env = OneStepEmailEnvironment(episode)
                assert env.observation() == q['initial_observation']
                if prefix == 'H':
                    if instance == 'M01':
                        demo = copy.deepcopy(old_demos[qid]); step = demo['steps'][0]
                        assert demo['initial_observation'] == q['initial_observation']
                    else:
                        thought, reason, claims = explanation(x, values)
                        assert all(x['abcdef'.index(k)] == v for k, v in claims.items())
                        rationale_claims[qid] = claims
                        step = {'step': 1, 'thought': thought,
                                'action': {'name': 'submit_priority', 'arguments': {'email_id': qid, 'priority': gold, 'reason': reason}}}
                        demo = {'id': qid, 'source': 'synthetic_rule_derived_author_explanation', 'synthetic': True,
                                'is_real_model_rollout': False, 'model_calls': 0, 'contains_native_thinking': False,
                                'initial_observation': q['initial_observation'], 'steps': [step],
                                'observation_source': 'offline_environment_replay_of_synthetic_action'}
                    arguments = step['action']['arguments']
                else:
                    arguments = {'email_id': qid, 'priority': gold}
                obs = env.call('submit_priority', arguments)
                assert obs == {'recorded': True, 'email_id': qid, 'submitted_count': 1, 'terminal': True}
                assert env.calls == 1 and env.save()['correct'] == 1
                offline_replays += 1
                if prefix == 'H':
                    if instance == 'M01': assert obs == step['observation']
                    else: step['observation'] = obs
                    trajectories.append(demo)
                md += [f'## {qid}', '', render_mail(mail), '']
                all_body_counts[mail['body']] += 1
            jsonl(root / split / 'public/questions.jsonl', qs)
            write(root / split / 'public/instruction.md', instruction)
            write(root / split / 'public/MAILS.md', '\n'.join(md))
            write_json(root / split / 'author/answer_key.json', {'instance': instance, 'variables': VARIABLES, 'answers': keys})
            write(root / split / 'author/policy.md', policy_md)
            answers_md = [f'# {instance}：{split} 作者答案', '', '| 编号 | abcdef | 布尔表示 | 正确标签 |', '| --- | --- | --- | --- |']
            answers_md += [f"| {r['id']} | {r['bits']} | ${r['bool_minterm_latex']}$ | {r['correct_label']} |" for r in keys]
            write(root / split / 'author/ANSWERS.md', '\n'.join(answers_md) + '\n')
            split_counts[split] = dict(sorted(Counter(r['correct_label'] for r in keys).items()))
        if instance == 'M01':
            (root / 'training20/trajectories.jsonl').write_bytes(source_demos.read_bytes())
            for split in ('training20', 'test30'):
                assert sha(root / split / 'public/questions.jsonl') == sha(args.natural_source / split / 'public/questions.jsonl')
        else:
            jsonl(root / 'training20/trajectories.jsonl', trajectories)
        trace_md = [f'# {instance}：20条人工单邮件轨迹', '',
                    '人工合成，含短Thought、正确Action和实际离线环境返回；不是Qwen实跑，不含native thinking。', '']
        for row in trajectories:
            step = row['steps'][0]
            trace_md += [f"## {row['id']}", '', '### 初始Observation', '', '```json',
                         json.dumps(row['initial_observation'], ensure_ascii=False, indent=2), '```', '',
                         '**Thought**', '', step['thought'], '', '**Action**', '', '```json',
                         json.dumps(step['action'], ensure_ascii=False, indent=2), '```', '', '**Observation**', '', '```json',
                         json.dumps(step['observation'], ensure_ascii=False, indent=2), '```', '']
        write(root / 'training20/TRAJECTORIES_20.md', '\n'.join(trace_md))
        write_json(root / 'author/feature_evidence.json', {'author_only': True, 'items': feature_items})
        write_json(root / 'author/explanation_claims.json', rationale_claims)
        training_relevant = {tuple(x['abcdef'.index(v)] for v in relevant) for x in train}
        repeat_relevant = sum(tuple(x['abcdef'.index(v)] for v in relevant) in training_relevant for x in test)
        summary = {'instance': instance, 'q_python': expressions, 'relevant_factors': relevant,
                   'train_count': 20, 'test_count': 30, 'unique_assignment_count': 50,
                   'class_counts_all64': dict(sorted(Counter(label(v) for v in values.values()).items())),
                   'class_counts': split_counts, 'core_size': len(core_set(values)),
                   'identifiable_states': sum(p['unique'] for p in proof), 'hypothesis_class': HYPOTHESIS,
                   'full_state_overlap': 0, 'test_relevant_pattern_repeated_in_training': repeat_relevant,
                   'synthetic': True, 'model_calls': 0, 'gold_action_offline_replays': offline_replays,
                   'historical_m01_actor_and_questions_unchanged': instance == 'M01',
                   'trajectories_sha256': sha(root / 'training20/trajectories.jsonl'),
                   'test_questions_sha256': sha(root / 'test30/public/questions.jsonl')}
        write_json(root / 'manifest.json', summary)
        summaries.append(summary)
        print(json.dumps({'instance': instance, 'core': summary['core_size'], 'train': split_counts['training20'], 'test': split_counts['test30'], 'verified': True}), flush=True)
    assert all(sha(Path(p)) == digest for p, digest in source_hashes.items())
    assert sum(s['gold_action_offline_replays'] for s in summaries) == 600
    disagreement = {}
    for m, *expr in RULES:
        disagreement[m] = {n: sum(severity(x, expr) != severity(x, other) for x in STATES) for n, *other in RULES}
    write_json(args.out / 'author/policy_disagreement64.json', disagreement)
    write_json(args.out / 'instances.json', {'instances': summaries})
    write_json(args.out / 'VALIDATION.json', {'passed': True, 'instance_count': 12, 'training_trajectories': 240,
        'test_questions': 360, 'mail_records': 600, 'unique_mail_bodies': len(all_body_counts),
        'shared_mail_bank': True, 'same_instance_train_test_full_assignment_overlap': 0,
        'every_instance_identifiable_states': 64, 'hypothesis_class': HYPOTHESIS,
        'labels_checked_with_independent_dnf_engine': True, 'model_calls': 0,
        'gold_action_offline_replays': 600, 'observations_have_no_gold_feedback': True,
        'all_historical_source_hashes_unchanged': True, 'm01_actor_and_question_bytes_unchanged': True,
        'natural_language_review': 'author semantic review plus quoted-evidence membership; not independent blind annotation',
        'test_generation_used_model_outputs': False})
    snapshot = args.out / 'provenance'
    for path in (Path(__file__), Path(__file__).with_name('boolean12_mail_content_v1.py'), args.design):
        target = snapshot / path.name; target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(path.read_bytes())
    write_json(args.out / 'manifest.json', {'dataset': 'boolean12-natural-mail-suite-v2', 'status': 'frozen',
        'instance_count': 12, 'training_count': 240, 'test_count': 360, 'model_calls': 0,
        'synthetic_trajectory_format': 'short Thought + submit_priority Action + offline Observation',
        'shared_64_state_natural_mail_bank': True, 'existing_mail_bodies_reused': 50, 'new_mail_bodies': 14,
        'selection_revision': 'v2: fillers prefer already-seen relevant patterns; tests prefer unseen relevant patterns, subject to class capacities and the necessary teaching core',
        'code_sha256': sha(Path(__file__)), 'content_sha256': sha(Path(__file__).with_name('boolean12_mail_content_v1.py'))})
    overview = ['# 12套邮件分类环境：数据已构造', '',
        '每套20条人工轨迹＋30道测试，12套共240条轨迹和360道测试。每封邮件为独立一步任务，完整邮件作为初始Observation，只允许一次submit_priority。此次没有调用模型或提取skill。', '',
        '使用64封自然业务邮件作受控共享素材（50封历史邮件＋14封新写邮件），共600条实例化邮件记录，并非600封不同正文。不同组织政策允许同一邮件有不同标签；实例之间必须隔离skill、经验与会话，不能混合训练。每个实例内部训练测试六位赋值和正文均不重合。', '',
        'M01原20条人工轨迹和50个问题输入逐字保留，旧目录与历史实验均未修改。M02–M12采用已讨论的11套新规则，另行构造标签和简短解释。邮件表达尽量保持自然业务形式；新增14封有作者语义校对与原文证据，程序核验不等于独立盲审。', '',
        '## 每实例入口', '',
        '- `instances/Mxx/training20/trajectories.jsonl`：给归纳模型或direct20条件的20条人工经验，内含正确标签及人工简短解释。',
        '- `instances/Mxx/training20/TRAJECTORIES_20.md`：完整可读轨迹。',
        '- `instances/Mxx/test30/public/questions.jsonl`：测试邮件，不含正确标签或特征标注。',
        '- `instances/Mxx/test30/public/MAILS.md`：可读测试邮件。',
        '- `instances/Mxx/test30/author/ANSWERS.md`：30题布尔表示与正确标签，仅作者/评分使用。',
        '- `instances/Mxx/episodes/Hxx或Txx`：可供现有one_step_mail.py执行的单封环境；隐藏规则条件下不得读取designer文件。',
        '- `instances/Mxx/author/policy.md`、`certificate_64.json`、`feature_evidence.json`：作者规则、可识别性证书和语义证据，不进入归纳或隐藏规则分类prompt。', '',
        '## 保证与限制', '',
        '各组在确定性单调严重程度分类器范围内，由20个标签唯一固定64个输入的类别。不是唯一布尔写法，也不保证任意非单调函数可被20个样本恢复或LLM一定成功。训练核心11–18条，剩余样本作补充。', '',
        '测试从训练之外的44个状态中预先选30个，按可用容量分层覆盖类别并偏向边界/组合多样性；另14个只留在作者区。没有利用模型测试成绩挑选数据。稀有类别不能强求训练测试完全均衡，应报告逐实例准确率、各类召回、未提交及12实例宏平均。', '',
        '完整abcdef不重合不等于相关因素模式完全陌生；每实例manifest记录test_relevant_pattern_repeated_in_training。此套件同时包含规则归纳、相关组合重用与自然语言理解，不能单凭最终标签成绩声称显式规则已被恢复。', '',
        '本次v2选择修订只使用规则和赋值，不使用模型成绩：补充训练样本优先复用核心已有的相关因素组合，测试优先选择训练未见组合。M09的必要核心已覆盖全部16种相关组合，因此其测试属于相关组合重用；M01保留历史选择。v1构造记录保留，后续以本v2作为数据入口。', '',
        '## 分布', '', '| 实例 | 关键核心数 | 训练P0/P1/P2/P3 | 测试P0/P1/P2/P3 |', '| --- | ---: | --- | --- |']
    for s in summaries:
        counts = lambda split: '/'.join(str(s['class_counts'][split].get(f'P{i}', 0)) for i in range(4))
        overview.append(f"| {s['instance']} | {s['core_size']} | {counts('training20')} | {counts('test30')} |")
    overview += ['', 'VALIDATION.json记录600次离线正确动作回放，仅检查接口，不是模型准确率。所有模型成绩尚未产生。', '']
    write(args.out / 'README.md', '\n'.join(overview))
    inventory = {p.relative_to(args.out).as_posix(): sha(p) for p in sorted(args.out.rglob('*')) if p.is_file()}
    write_json(args.out / 'FILE_HASHES.json', {'files': inventory})
    archive = args.out / 'boolean12_mail_suite_v2.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive: z.write(path, path.relative_to(args.out).as_posix())
    with zipfile.ZipFile(archive) as z: assert z.testzip() is None
    print(json.dumps({'status': 'complete', 'archive': str(archive), 'bytes': archive.stat().st_size,
                      'sha256': sha(archive), 'model_calls': 0}, ensure_ascii=False))


if __name__ == '__main__':
    main()
