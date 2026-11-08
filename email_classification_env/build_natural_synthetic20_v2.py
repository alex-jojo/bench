"""Author 20 short synthetic trajectories and certify their Boolean teaching coverage."""
from __future__ import annotations

import argparse
import copy
import hashlib
import itertools
import json
import statistics
import zipfile
from collections import Counter
from pathlib import Path

from bench import read_json, write_json
from design_boolean_experiences import closure, severity, below
from one_step_mail import OneStepEmailEnvironment


# All explanations are newly author-written, not model output.  The third item
# declares only the claims made in the explanation; verify them against the
# frozen author key.  The email prose itself stays unchanged from natural v1.
RATIONALES = {
    'H01': ('支付进程未恢复，客户无法结算，人工补录和旧通道均不可用，符合P0条件。',
            '支付服务故障、客户结算受阻且没有可用替代通道。', {'a': 1, 'b': 1, 'c': 1}),
    'H02': ('培训文案已约定交付时间，报名门户正常且客户业务未受影响，分类为P1。',
            '存在明确的文案交付时间，服务正常且客户业务未受影响。', {'a': 0, 'b': 0, 'd': 1}),
    'H03': ('内部预览进程故障，但客户正式业务照常，且未约定恢复日期，符合P2条件。',
            '内部服务故障，客户业务未受影响且无明确截止时间。', {'a': 1, 'b': 0, 'd': 0}),
    'H04': ('证明门户运行正常，客户业务照常，指引也未定发布日期，分类为P3。',
            '无服务故障、无客户业务影响，也没有明确截止时间。', {'a': 0, 'b': 0, 'd': 0}),
    'H05': ('订单确认接口异常，客户无法继续确认订单，其他办理通道均不可用，分类为P0。',
            '接口故障影响客户业务，且没有可用的替代通道。', {'a': 1, 'b': 1, 'c': 1}),
    'H06': ('解析服务故障且客户入账停住，但签批表格已验证可用，符合P1条件。',
            '服务故障并影响客户业务，但存在可用的表格入账方式。', {'a': 1, 'b': 1, 'c': 0}),
    'H07': ('门户正常、客户业务照常且稿件未定交付日，虽有催促，仍分类为P3。',
            '无服务故障、无客户业务影响且无明确截止时间，催促措辞不改变本次分类。', {'a': 0, 'b': 0, 'd': 0, 'f': 1}),
    'H08': ('导出作业崩溃导致客户发货核对停住，直导和旧工具均不能使用，分类为P0。',
            '服务故障、客户业务受影响，且没有可用的替代导出方式。', {'a': 1, 'b': 1, 'c': 1}),
    'H09': ('申请页与接口正常，但客户出库卡在人工审核，尚未约定完成日期，分类为P2。',
            '客户业务受影响，服务正常且没有明确截止时间。', {'a': 0, 'b': 1, 'd': 0}),
    'H10': ('内部核验进程报错，客户业务未受影响，但已约定处理结果的提交时间，分类为P1。',
            '存在明确的结果提交时间，内部故障没有影响客户业务。', {'a': 1, 'b': 0, 'd': 1}),
    'H11': ('对账作业未恢复、客户入账暂停，签批表格可代办，虽未约定交付日仍为P1。',
            '故障与客户业务影响同时存在，有可用替代方式；没有截止时间仍分为P1。', {'a': 1, 'b': 1, 'c': 0, 'd': 0}),
    'H12': ('门户正常，客户因授权核准无法开户，且已约定核准交接时间，符合P1条件。',
            '客户业务受影响但服务正常，存在明确的核准交接时间。', {'a': 0, 'b': 1, 'd': 1}),
    'H13': ('库存写入服务异常，客户不能继续补货，人工上传和旧同步器均不可用，分类为P0。',
            '服务故障影响客户业务，且没有可用的替代更新方式。', {'a': 1, 'b': 1, 'c': 1}),
    'H14': ('回执生成器启动失败，客户无法归档，人工拼接和旧模板都不能用，符合P0条件。',
            '回执服务故障、客户业务受影响且没有可用替代方式。', {'a': 1, 'b': 1, 'c': 1}),
    'H15': ('员工预检页故障，但客户正式链路正常，且尚未约定恢复日期，分类为P2。',
            '服务故障但客户业务未受影响，也没有明确截止时间。', {'a': 1, 'b': 0, 'd': 0}),
    'H16': ('申请页正常，客户开户卡在资质复核，尚未约定复核完成日期，符合P2条件。',
            '客户业务受影响，服务正常且没有明确截止时间。', {'a': 0, 'b': 1, 'd': 0}),
    'H17': ('校对进程崩溃且无接替工具，但客户业务照常、未约定完成日，分类为P2。',
            '内部服务故障，但客户业务未受影响且无明确截止时间。', {'a': 1, 'b': 0, 'c': 1, 'd': 0}),
    'H18': ('绘图工具正常，内部草稿未影响客户且未约定交付日，虽有催促仍为P3。',
            '服务正常、客户业务未受影响且没有明确截止时间。', {'a': 0, 'b': 0, 'd': 0, 'f': 1}),
    'H19': ('编辑与导出正常，客户业务未受影响，说明图也没有安排发布日，分类为P3。',
            '没有服务故障、客户业务影响或明确截止时间。', {'a': 0, 'b': 0, 'd': 0}),
    'H20': ('员工门户正常，客户业务照常且说明图未约定交付日，催促不改变本次P3分类。',
            '服务正常、客户业务未受影响且没有明确截止时间。', {'a': 0, 'b': 0, 'd': 0, 'f': 1}),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value.encode('utf-8'))


def minterm(bits):
    return r'\,'.join(v if b == '1' else r'\bar{' + v + '}' for v, b in zip('abcdef', bits))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--style-reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists(), 'Preserve previous synthetic corpora'
    source_questions = args.data / 'training20/public/questions.jsonl'
    questions = [json.loads(s) for s in source_questions.read_text(encoding='utf-8').splitlines()]
    answers = read_json(args.data / 'training20/author/answer_key.json')
    keys = {x['id']: x for x in answers['answers']}
    policy = args.data / 'training20/author/policy.md'
    assert sha(policy) == 'be55d44e8665eb49368a047707745fb457b298bb798287b39f13927c3c7b092f'
    assert sha(source_questions) == '9c03bf276912e99928308150709d3c9c96f25d0ed747ee0721f7851aa40c646b'
    assert len(questions) == len(keys) == len(RATIONALES) == 20
    assert [q['id'] for q in questions] == [f'H{i:02d}' for i in range(1, 21)]
    old_demos = [json.loads(s) for s in (args.data / 'training20/synthetic_trajectories.jsonl').read_text(encoding='utf-8').splitlines()]
    assert all(q['initial_observation'] == old['initial_observation'] for q, old in zip(questions, old_demos))
    teaching = [{'id': x['id'], 'values': tuple(map(int, x['bits'])), 'label': x['correct_label']} for x in keys.values()]
    certificate = closure(teaching)
    assert all(x['unique'] and x['inferred_label'] == x['target_label'] for x in certificate)
    essential = [x['id'] for i, x in enumerate(teaching) if not all(v['unique'] for v in closure(teaching[:i] + teaching[i + 1:]))]
    assert len(essential) == 11
    minimal = {}
    for threshold, title in [(3, 'P0'), (2, 'at_least_P1'), (1, 'at_least_P2')]:
        points = [tuple(map(int, x['bits'])) for x in certificate if severity(x['inferred_label']) >= threshold]
        minima = [x for x in points if not any(y != x and below(y, x) for y in points)]
        minimal[title] = [''.join(v for v, bit in zip('abcdef', x) if bit) for x in minima]
    assert set(minimal['P0']) == {'abc'}
    assert set(minimal['at_least_P1']) == {'ab', 'd'}
    assert set(minimal['at_least_P2']) == {'a', 'b', 'd'}
    true_rows = read_json(args.style_reference / 'results.json')['items']
    assert len(true_rows) == 30 and all(x['run_summary']['model_calls'] == 1 for x in true_rows)
    actual_lengths = [len(x['thought']) for x in true_rows]
    args.out.mkdir(parents=True)
    write_json(args.out / 'author/policy_evidence.json', {'variables': answers['variables'], 'examples': answers['answers']})
    (args.out / 'author/policy.md').write_bytes(policy.read_bytes())
    write_json(args.out / 'author/certificate_64.json', {'hypothesis_class': 'deterministic monotonic severity classifiers on all six Boolean features; P0>P1>P2>P3', 'states': certificate})
    write_json(args.out / 'author/threshold_minimal_terms.json', minimal)
    all_md = ['# 自然邮件：20条人工构造的单步分类轨迹', '',
        '全部为人工合成，模仿真实Qwen3-4B最终输出的短Thought/Action风格；不含长thinking。Observation来自环境对人工动作的离线执行。', '',
        '每条初始输入是一封完整邮件，只有一次submit_priority动作，提交后自动结束。没有真实模型调用或skill提取；正确标签不等于模型成绩。', '']
    preview = ['# 三条合成轨迹预览', '', '人工合成、短Thought版本；不是Qwen实跑。', '']
    traces, style, claim_checks = [], [], []
    for question in questions:
        qid = question['id']
        row = keys[qid]
        thought, reason, claims = RATIONALES[qid]
        assert all(row['features'][k] == v for k, v in claims.items()), qid
        assert 19 <= len(thought) <= 69, qid
        episode = args.data / 'episodes' / qid
        env = OneStepEmailEnvironment(episode)
        initial = env.observation()
        assert initial == question['initial_observation']
        action = {'name': 'submit_priority', 'arguments': {'email_id': qid, 'priority': row['correct_label'], 'reason': reason}}
        obs = env.call(action['name'], action['arguments'])
        assert obs == {'recorded': True, 'email_id': qid, 'submitted_count': 1, 'terminal': True}
        assert env.calls == 1 and env.save()['correct'] == 1
        assert not ('reference_priority' in obs or 'reward' in obs or 'correct' in obs)
        step = {'step': 1, 'thought': thought, 'action': action, 'observation': obs}
        trace = {'id': qid, 'source': 'synthetic_designer_authored', 'synthetic': True,
            'is_real_model_rollout': False, 'model_calls': 0, 'style_reference_model': 'Qwen3-4B',
            'contains_native_thinking': False, 'initial_observation': copy.deepcopy(initial), 'steps': [step],
            'observation_source': 'offline_environment_replay_of_synthetic_action'}
        traces.append(trace)
        mail = initial['email']
        lines = [f'# {qid}：人工合成单步轨迹', '', '来源：synthetic_designer_authored；不是实际模型输出。', '',
            '## 初始Observation', '', f"发件人：{mail['from']['name']} <{mail['from']['email']}>",
            f"职位：{mail['from']['role']}", f"收件人：{', '.join(mail['to'])}", f"时间：{mail['received_at']}",
            f"主题：{mail['subject']}", '', mail['body'], '', '## Step 1', '', '**Thought（人工编写）**', '',
            thought, '', '**Action（人工编写）**', '', '```json', json.dumps(action, ensure_ascii=False, indent=2),
            '```', '', '**Observation（环境离线回放）**', '', '```json', json.dumps(obs, ensure_ascii=False, indent=2), '```', '']
        write(args.out / 'trajectories' / (qid + '.md'), '\n'.join(lines))
        write_json(args.out / 'trajectories' / (qid + '.json'), trace)
        all_md += [f'## {qid}', ''] + ['#' + s if s.startswith('#') else s for s in lines[2:]]
        if qid in ['H08', 'H11', 'H17']:
            preview += [f'## {qid}', ''] + ['#' + s if s.startswith('#') else s for s in lines[2:]]
        style.append(len(thought))
        claim_checks.append({'id': qid, 'explicit_claims': claims, 'all_claims_match_frozen_features': True})
    assert Counter(x['steps'][0]['action']['arguments']['priority'] for x in traces) == {'P0': 5, 'P1': 5, 'P2': 5, 'P3': 5}
    assert len({x['bits'] for x in keys.values()}) == 20
    test_bits = {x['bits'] for x in read_json(args.data / 'test30/author/answer_key.json')['answers']}
    assert not ({x['bits'] for x in keys.values()} & test_bits)
    write(args.out / 'trajectories.jsonl', ''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in traces))
    write(args.out / 'TRAJECTORIES_20.md', '\n'.join(all_md) + '\n')
    write(args.out / 'PREVIEW_3.md', '\n'.join(preview) + '\n')
    table = ['# 作者用：20组布尔赋值与证据作用', '',
        '此文件不作为示例输入给学习Agent。原规则仍为先abc→P0，否则ab或d→P1，否则a或b→P2，其余P3。', '',
        '| ID | abcdef | 布尔表示 | 正确标签 | 是否为11条核心证据之一 |', '| --- | --- | --- | --- | --- |']
    for qid, x in keys.items():
        table.append(f"| {qid} | {x['bits']} | ${minterm(x['bits'])}$ | {x['correct_label']} | {'是' if qid in essential else '否'} |")
    write(args.out / 'author/EXAMPLES_20.md', '\n'.join(table) + '\n')
    proof = ['# 20条经验为何足以确定原分类函数', '',
        '保证范围：确定性分类器；优先级P0>P1>P2>P3；任何一个输入位从0变1不能降低优先级。六个变量均允许参与候选规则，并未预先假定e/f无关。正向AND/OR谓词按优先级首命中的规则表属于这个范围。', '',
        '这个保证不覆盖任意非单调函数，也不保证唯一的表达式语法或LLM一次就能总结正确。它保证在上述范围中，所有符合20条标签的分类函数在全部64个输入上相同。', '',
        '## 验证方法', '',
        '对每个输入x，下界由所有不大于x的已标注样例给出，上界由所有不小于x的样例给出。20条样例使全部64个输入的上下界相等。certificate_64.json给出每个输入的上下界、标签和证据编号。', '',
        '仅从这些上下界推得的分类函数提取最小正向条件：P0为abc；至少P1为ab或d；至少P2为a或b或d。在首命中规则中d已由P1处理，因此P2可写成a或b。', '',
        '## 关键反例', '',
        '- H08=111000为P0：故障、影响客户、无替代已经足够，无需截止时间、高管或紧急措辞。',
        '- H12=011111、H10=101111、H06=110111均为P1：分别缺a、b、c时，即使其余位全为1也不是P0。',
        '- H11=110000为P1，H02=000100为P1：分别支持ab和d两条分支，特别保留无截止时间的P1。',
        '- H09=011011、H17=101011为P2：只有客户影响或只有故障，即使c/e/f都为1，也不能升为P1。',
        '- H03=100000、H16=010000为P2，H07=001011为P3：分别提供a、b的最低正例和无a/b/d时的高干扰负例。', '',
        '11条核心证据：' + '、'.join(essential) + '。该核心本身也约束64/64；其余9条保留每类5条，并提供自然语言与干扰信息的对照。', '',
        '邮件语义沿用natural-mail-v1作者校对的数据；程序验证赋值、标签、解释显式事实和接口执行，不把这些检查说成独立自然语言盲审。', '']
    write(args.out / 'author/IDENTIFIABILITY.md', '\n'.join(proof))
    write_json(args.out / 'author/validation.json', {'count': 20, 'class_counts': {'P0': 5, 'P1': 5, 'P2': 5, 'P3': 5},
        'model_calls': 0, 'skill_extraction_calls': 0, 'contains_native_thinking': False,
        'all_labels_match_original_policy': True, 'facts_and_all_explicit_explanation_claims_match': True,
        'all_20_mail_observations_unchanged_from_natural_v1': True, 'one_submit_step_per_trace': True,
        'gold_action_environment_replays': 20, 'no_correctness_feedback_in_observations': True,
        'test30_full_assignment_overlap': 0, 'unique_states_under_stated_monotonic_class': 64,
        'total_boolean_states': 64, 'unique_arbitrary_boolean_function_claimed': False,
        'essential_examples': essential, 'claim_checks': claim_checks})
    write_json(args.out / 'STYLE_COMPARISON.json', {'reference_model': 'Qwen3-4B',
        'reference_condition': 'natural emails, original policy, thinking enabled, one-step episodes',
        'imitated_part': 'final short Thought/action JSON and record-only environment observation; not native thinking',
        'real_thought_character_range': [min(actual_lengths), max(actual_lengths)],
        'real_thought_character_median': statistics.median(actual_lengths),
        'synthetic_thought_character_range': [min(style), max(style)],
        'synthetic_thought_character_median': statistics.median(style)})
    write_json(args.out / 'manifest.json', {'dataset': 'natural-mail-original-policy-synthetic20-v2',
        'synthetic': True, 'is_real_model_rollout': False, 'model_calls': 0,
        'skill_extraction_performed': False, 'contains_native_thinking': False,
        'original_policy_sha256': sha(policy), 'source_questions_sha256': sha(source_questions),
        'source_dataset': str(args.data.resolve()), 'style_reference': str(args.style_reference.resolve()),
        'style_reference_results_sha256': sha(args.style_reference / 'results.json'),
        'actor_trajectories_sha256': sha(args.out / 'trajectories.jsonl'),
        'code_sha256': sha(Path(__file__)), 'count': 20, 'existing_assignments_reused': True,
        'new_explanations_authored': True, 'long_thinking_authored': False})
    write(args.out / 'README.md', '# 20条自然邮件人工轨迹 v2\n\n'
        '按用户选择使用短Thought/Action/Observation格式，不编写长thinking。邮件与原20组布尔赋值保持不变，重新编写贴合业务正文的简短解释，模仿最近Qwen3-4B实跑最终输出风格。全部标记synthetic，不是模型实跑或模型成绩。\n\n'
        '- TRAJECTORIES_20.md：全部20条；PREVIEW_3.md：三条预览；trajectories/Hxx.md：逐条查看。\n'
        '- trajectories.jsonl：供后续Agent使用的20条人工经验，含正确Action和人工解释，无全局政策文件、作者赋值表或长reasoning。\n'
        '- author/EXAMPLES_20.md：布尔表示和正确标签；IDENTIFIABILITY.md：保证范围和证据说明；certificate_64.json：逐输入证明。author内容不提供给学习Agent。\n\n'
        '保证限定于确定性、单调优先级分类器；在该范围内20条唯一确定64种输入的分类函数，但不保证模型一定归纳正确，也不主张20个标签可唯一恢复任意布尔函数。\n\n'
        '继续采用原有序政策，互斥改写不采用；没有改动旧轨迹、测试集、政策或真实输出，没有新模型调用或skill提取。\n')
    archive = args.out / 'natural_synthetic20_v2.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(args.out.rglob('*')):
            if p.is_file() and p != archive:
                z.write(p, p.relative_to(args.out).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
    print(json.dumps({'out': str(args.out.resolve()), 'count': 20, 'model_calls': 0,
        'identifiable_states': 64, 'core': essential, 'thought_range': [min(style), max(style)],
        'archive_bytes': archive.stat().st_size, 'archive_sha256': sha(archive)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
