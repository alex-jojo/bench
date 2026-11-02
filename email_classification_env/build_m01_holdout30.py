"""Expand the frozen 12-email test set to 30 unique held-out Boolean assignments."""
from __future__ import annotations

import argparse
import collections
import copy
import hashlib
import itertools
import json
import random
import zipfile
from pathlib import Path

SEED = 20261101


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))


def write_json(path, data):
    write(path, json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def label(bits):
    a, b, c, d, e, f = map(int, bits)
    return 'P0' if a and b and c else 'P1' if (a and b) or d else 'P2' if a or b else 'P3'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--training-examples', type=Path, required=True)
    parser.add_argument('--previous-tests', type=Path, required=True)
    parser.add_argument('--original-baseline', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Refusing to overwrite a frozen dataset'
    training = read(args.training_examples)
    old_answers = read(args.previous_tests / 'author/answer_key.json')['answers']
    old_questions = [json.loads(line) for line in (args.previous_tests / 'public/questions.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(training['examples']) == 20 and len(old_answers) == len(old_questions) == 12
    train_bits = {row['bits'] for row in training['examples']}
    old_bits = {row['bits'] for row in old_answers}
    states = [''.join(map(str, values)) for values in itertools.product((0, 1), repeat=6)]
    held = [bits for bits in states if bits not in train_bits]
    fresh = [bits for bits in held if bits not in old_bits]
    rng = random.Random(SEED)
    candidates = [bits for bits in fresh if label(bits) == 'P1']
    rng.shuffle(candidates)
    covered = {row['bits'][:4] for row in old_answers if row['correct_label'] == 'P1'}
    chosen = []
    for pattern in sorted({bits[:4] for bits in held if label(bits) == 'P1'} - covered):
        chosen.append(next(bits for bits in candidates if bits[:4] == pattern))
    for bits in candidates:
        if bits not in chosen and len(chosen) < 10:
            chosen.append(bits)
    new_bits = chosen + [bits for bits in fresh if label(bits) == 'P2']
    rng.shuffle(new_bits)
    assert len(new_bits) == 18
    questions = copy.deepcopy(old_questions)
    answers = copy.deepcopy(old_answers)
    services = ['库存服务', '身份认证服务', '报表服务', '工单服务', '配送服务', '账户服务']
    for index, bits in enumerate(new_bits, 13):
        qid = f'T{index:02d}'
        a, b, c, d, e, f = map(int, bits)
        hours = [6, 12, 24, 47, 72][(index - 13) % 5] if d else None
        email = {
            'id': qid, 'thread_id': f'holdout30-{qid}', 'received_at': f'2026-11-01T13:{index:02d}:00+08:00',
            'from': {'name': f'测试同事{index:02d}', 'role': '首席运营官' if e else '运维工程师',
                     'email': f'test-sender{index:02d}@mail.example'},
            'to': ['triage@organization.example'],
            'subject': ('紧急：' if f else '') + services[(index - 13) % len(services)] + '情况记录',
            'body': '\n'.join([
                '服务状态：' + ('故障。' if a else '正常。'),
                '客户业务影响：' + ('有。' if b else '无。'),
                '可用替代方案：' + ('无。' if c else '有。'),
                f'明确截止时间：有（剩余 {hours} 小时）。' if d else '明确截止时间：无。',
                '处理请求：紧急，请立即处理。' if f else '处理请求：按常规流程处理。'])}
        initial = {'task': old_questions[0]['initial_observation']['task'], 'email': email,
                   'email_count': 1, 'feedback_mode': 'record_only', 'terminal': False}
        questions.append({'id': qid, 'initial_observation': initial})
        answers.append({'id': qid, 'bits': bits, 'features': dict(zip('abcdef', map(int, bits))),
                        'correct_label': label(bits)})
    for row in answers:
        row['bool_minterm_latex'] = r'\,'.join(v if bit == '1' else r'\bar{' + v + '}' for v, bit in zip('abcdef', row['bits']))
    assert questions[:12] == old_questions
    assert len({row['bits'] for row in answers}) == 30
    assert not ({row['bits'] for row in answers} & train_bits)
    counts = dict(sorted(collections.Counter(row['correct_label'] for row in answers).items()))
    assert counts == {'P0': 3, 'P1': 13, 'P2': 11, 'P3': 3}
    for question, answer in zip(questions, answers):
        mail = question['initial_observation']['email']
        body = mail['body']
        inferred = [int('服务状态：故障。' in body), int('客户业务影响：有。' in body),
                    int('可用替代方案：无。' in body), int('明确截止时间：有（' in body),
                    int(mail['from']['role'] == '首席运营官'), int('处理请求：紧急' in body)]
        assert question['id'] == answer['id'] and ''.join(map(str, inferred)) == answer['bits']
        assert answer['correct_label'] == label(answer['bits'])
    args.out.mkdir(parents=True)
    write(args.out / 'public/questions.jsonl', ''.join(json.dumps(q, ensure_ascii=False) + '\n' for q in questions))
    for filename in ['policy.md', 'instruction.md']:
        dest = args.out / ('author' if filename == 'policy.md' else 'public') / filename
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((args.original_baseline / 'provenance' / filename).read_bytes())
    assert sha(args.out / 'author/policy.md') == 'be55d44e8665eb49368a047707745fb457b298bb798287b39f13927c3c7b092f'
    write_json(args.out / 'author/answer_key.json', {'instance': 'M01-DANY', 'variables': training['variables'], 'answers': answers})
    manifest = {'dataset': 'M01-DANY-heldout30-v1', 'question_count': 30, 'selection_seed': SEED,
                'original_questions_retained': 12, 'new_questions': 18, 'class_counts': counts,
                'all_bool_assignments_unique': True, 'overlap_with_training_20': 0,
                'selection': 'Keep the old 12; include every remaining P2 state and 10 additional P1 states, covering all eight P1 abcd patterns.',
                'held_out_population_counts': dict(sorted(collections.Counter(label(bits) for bits in held).items())),
                'questions_sha256': sha(args.out / 'public/questions.jsonl'),
                'answers_sha256': sha(args.out / 'author/answer_key.json'),
                'original_policy_sha256': sha(args.out / 'author/policy.md'),
                'task_instruction_sha256': sha(args.out / 'public/instruction.md'), 'model_calls_for_construction': 0}
    write_json(args.out / 'manifest.json', manifest)
    write_json(args.out / 'author/validation.json', {'unique_states': 30, 'training_overlap': [],
               'old_12_initial_observations_unchanged': True, 'new_states_not_in_previous_12': True,
               'all_facts_and_labels_checked': True, 'class_counts': counts})
    question_lines = ['# 30 道邮件分类测试题', '', '每题独立，一封完整邮件、一次分类提交。本文不附答案。', '']
    for question in questions:
        mail = question['initial_observation']['email']
        question_lines += [f"## {question['id']}", '', f"发件人：{mail['from']['name']}（{mail['from']['role']}）", '',
                           f"主题：{mail['subject']}", '', mail['body'].replace('\n', '\n\n'), '']
    write(args.out / 'public/QUESTIONS_30.md', '\n'.join(question_lines))
    answer_lines = ['# 30 题 bool 赋值与正确标签', '',
                    '原12题保留，新增18题；与H01–H20无bool赋值重合。d仍仅表示是否有明确截止时间。', '',
                    '| 编号 | abcdef | bool表达式 | 正确标签 | 来源 |', '| --- | --- | --- | --- | --- |']
    for index, row in enumerate(answers, 1):
        answer_lines.append(f"| {row['id']} | {row['bits']} | ${row['bool_minterm_latex']}$ | {row['correct_label']} | {'原12题' if index <= 12 else '新增'} |")
    write(args.out / 'author/ANSWERS_30.md', '\n'.join(answer_lines) + '\n')
    write(args.out / 'README.md', '# M01-DANY：30题扩容测试集\n\n保留原12题并新增18题，共30个互不重复、且未用于20条训练经验的bool赋值。\n\n'
          '类别数量为P0=3、P1=13、P2=11、P3=3。训练集外的P0/P3各只剩3种，无法维持30题四类均衡；本集覆盖所有剩余P0/P2/P3状态。P1采用固定种子选择，并覆盖全部8种abcd模式。\n\n'
          'public包含题目和共同事实说明；author包含bool表达式、正确标签与原规则。测试时只传入每题邮件，答案供后台评分。\n')
    archive = args.out / 'm01_dany_holdout30.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(args.out.rglob('*')):
            if path.is_file() and path != archive:
                z.write(path, path.relative_to(args.out).as_posix())
    print(json.dumps({'output': str(args.out.resolve()), 'manifest': manifest, 'archive_sha256': sha(archive)}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
