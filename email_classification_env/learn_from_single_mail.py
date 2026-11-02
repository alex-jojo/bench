"""Induce a frozen skill from labeled episodes, then run paired held-out episodes."""
from __future__ import annotations
import hashlib
import itertools
import json
import random
import re
import time
import zipfile
from collections import Counter
from pathlib import Path
from bench import classify, read_json, write_json
from react_qwen import completion
from run_single_mail_study import ROOT, STORAGE, STUDY, TEACHING, health, make_data, execute_job, summarize


def prepare_tests():
    training = read_json(TEACHING)
    seen = {tuple(row['values']) for row in training['examples']}
    policy = read_json(ROOT / 'data/designer/policy.json')
    rng = random.Random(20261101)
    selected = []
    for label in ('P0', 'P1', 'P2', 'P3'):
        candidates = [x for x in itertools.product((0, 1), repeat=6)
                      if x not in seen and classify(dict(zip('abcdef', x)), policy) == label]
        rng.shuffle(candidates)
        assert len(candidates) >= 3
        selected += candidates[:3]
    rng.shuffle(selected)
    assert len(set(selected)) == 12 and not set(selected).intersection(seen)
    cases = []
    for index, values in enumerate(selected):
        hours = (24, 6, 12)[index % 3] if values[3] else (None, 25, 48)[index % 3]
        cases.append(make_data(f'T{index + 1:02d}', values, index, 'heldout', hours))
    write_json(STUDY / 'heldout_plan.json', {'seed': 20261101, 'selected_before_induction': True,
        'source': 'unseen_boolean_assignments_under_the_true_policy',
        'selection': 'seeded shuffle within each true class; three cases per class',
        'training_overlap': 0, 'class_counts': dict(Counter(row['expected'] for row in cases)), 'cases': cases})
    return cases


def parse_skill(content):
    text = re.sub(r'<think>[\s\S]*?</think>', '', content).strip()
    fence = chr(96) * 3
    if text.startswith(fence):
        text = re.sub(r'^' + fence + r'(?:json)?\s*|\s*' + fence + r'$', '', text).strip()
    obj = json.loads(text)
    if not isinstance(obj, dict) or set(obj) != {'skill', 'rules', 'default'}:
        raise ValueError('JSON needs exactly skill, rules, default')
    if not isinstance(obj['skill'], str) or not obj['skill'].strip() or obj['default'] != 'P3':
        raise ValueError('skill must be nonempty text; default must be P3')
    if not isinstance(obj['rules'], list) or not 1 <= len(obj['rules']) <= 3:
        raise ValueError('rules must contain one to three ordered rules')
    labels = []
    for rule in obj['rules']:
        if not isinstance(rule, dict) or set(rule) != {'label', 'any_of'}:
            raise ValueError('Each rule needs label and any_of')
        if rule['label'] not in ('P0', 'P1', 'P2'):
            raise ValueError('Rule labels must be P0, P1 or P2')
        labels.append(rule['label'])
        if not isinstance(rule['any_of'], list) or not rule['any_of']:
            raise ValueError('any_of must be a nonempty list of AND terms')
        for term in rule['any_of']:
            if not isinstance(term, list) or not term or any(v not in tuple('abcdef') for v in term):
                raise ValueError('Each term is a nonempty list of variable names a through f')
    if labels != sorted(set(labels)):
        raise ValueError('Rule labels must be unique and ordered P0, P1, P2')
    return obj


def induce():
    folder = STUDY / 'induction'
    folder.mkdir()
    packet = read_json(STUDY / 'EXPERIENCES_REAL.json')
    compact = [{'id': e['id'], 'bits_abcdef': e['bits'], 'features': e['features'],
        'email': {'subject': e['email']['subject'], 'sender_role': e['email']['from']['role'], 'body': e['email']['body']},
        'agent_prediction': e['agent_prediction'], 'agent_reason': e['agent_reason'],
        'correct_label': e['reference_priority']} for e in packet['experiences']]
    payload = {'variables': read_json(TEACHING)['variables'], 'experiences': compact}
    write_json(folder / 'learner_inputs.json', payload)
    system = ('你要从20条有标签经验归纳组织邮件分级规则，生成可以用于新邮件的统一skill。'
        '只依据这20条经验；agent_prediction与agent_reason是试跑模型输出，可能有错，correct_label才是经核验的参考答案。'
        'features是研究者核验的布尔事实标注。这次先检验规则归纳环节。'
        '已知优先级P0高于P1高于P2高于P3；候选规则是正向变量的AND/OR组合，任一位由0变1不会降低优先级。'
        '六个变量都允许参与规则，不要预先认定某个变量无关。'
        '总结符合全部经验、尽量简单的首命中政策。skill需说明事实提取、规则顺序、时间边界和无关因素。'
        '只输出JSON，恰好包含skill、rules、default三个字段。skill为中文操作说明字符串；'
        'rules按P0、P1、P2排序，每条形如{"label":"P0","any_of":[["变量名","变量名"],["变量名"]]}，'
        'any_of各项之间是OR，一项内部各变量之间是AND。变量名只能是a、b、c、d、e、f。default为P3。')
    messages = [{'role': 'system', 'content': system},
                {'role': 'user', 'content': json.dumps(payload, ensure_ascii=False, separators=(',', ':'))}]
    write_json(folder / 'initial_messages.json', messages)
    (folder / 'initial_prompt.md').write_text(system, encoding='utf-8')
    learned, outputs, errors = None, [], []
    for attempt in range(1, 3):
        response = completion('http://127.0.0.1:18008/v1/chat/completions', 'Qwen3-4B', messages, 1536, '', 180)
        write_json(folder / f'raw_response_{attempt}.json', response)
        content = response['choices'][0]['message']['content']
        outputs.append(content)
        messages.append({'role': 'assistant', 'content': content})
        try:
            learned = parse_skill(content)
            break
        except (ValueError, TypeError, KeyError) as exc:
            errors.append(str(exc))
            messages.append({'role': 'user', 'content': '输出格式错误：' + str(exc) + '。请仅修正JSON格式，不增加新经验。'})
    write_json(folder / 'conversation.json', messages)
    write_json(folder / 'format_audit.json', {'attempts': len(outputs), 'format_errors': errors,
        'original_policy_provided': False, 'feature_annotations_provided': True,
        'heldout_data_provided': False, 'source': 'actual_model_api'})
    if learned is not None:
        write_json(folder / 'learned_rules.json', learned)
        skill = learned['skill'] + '\n\n模型同时归纳出的规则定义：\n' + json.dumps(
            {'rules': learned['rules'], 'default': learned['default']}, ensure_ascii=False, indent=2)
        policy = read_json(ROOT / 'data/designer/policy.json')
        rows = []
        for values in itertools.product((0, 1), repeat=6):
            features = dict(zip('abcdef', values))
            rows.append({'bits': ''.join(map(str, values)), 'learned': classify(features, learned),
                         'expected': classify(features, policy)})
        audit = {'source': 'offline_execution_of_model_generated_rules', 'total': 64,
                 'correct': sum(r['learned'] == r['expected'] for r in rows),
                 'errors': [r for r in rows if r['learned'] != r['expected']]}
        write_json(folder / 'rule_domain_audit.json', audit)
    else:
        skill = outputs[-1]
        write_json(folder / 'rule_domain_audit.json', {'total': 64, 'correct': None, 'error': 'Model output did not satisfy the executable JSON schema; raw text used as skill'})
    path = folder / 'skill.md'
    path.write_text(skill, encoding='utf-8')
    write_json(folder / 'frozen_skill.json', {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'source': 'actual_model_api', 'semantic_edits_by_author': False})
    return path


def report_and_archive():
    teacher = read_json(STUDY / 'teacher_summary.json')
    test = read_json(STUDY / 'test_results.json')
    audit = read_json(STUDY / 'induction/rule_domain_audit.json')
    packet = read_json(STUDY / 'EXPERIENCES_REAL.json')
    all_rows = teacher['episodes_detail'] + test['baseline']['episodes_detail'] + test['learned_skill']['episodes_detail']
    max_prompts, decisions, examples, lengths = [], [], [], Counter()
    for row in all_rows:
        path = Path(row['run_dir'])
        events = [json.loads(line) for line in (path / 'trace.jsonl').read_text().splitlines()]
        for event in events:
            if event['event'] == 'assistant_message':
                max_prompts.append(event['payload'].get('usage', {}).get('prompt_tokens', 0))
        steps = read_json(path / 'react_steps.json')['steps'] if (path / 'react_steps.json').exists() else []
        lengths[len(steps)] += 1
        decisions += [len(s['thought']) for s in steps if 'thought' in s]
        if row in teacher['episodes_detail'] and len(examples) < 3:
            examples.append({'id': row['id'], 'predicted': row['predicted'], 'expected': row['expected'],
                             'trace': str(Path('runs/teacher') / row['id'] / 'react_trace.md')})
    summary = {'teacher': {k: v for k, v in teacher.items() if k != 'episodes_detail'},
        'heldout_baseline': {k: v for k, v in test['baseline'].items() if k != 'episodes_detail'},
        'heldout_learned_skill': {k: v for k, v in test['learned_skill'].items() if k != 'episodes_detail'},
        'learned_rule_domain_audit': audit, 'max_classifier_prompt_tokens': max(max_prompts, default=0),
        'episode_step_counts': dict(lengths), 'context_reset_verified': True,
        'teacher_reference_labels_visible_during_episode': False,
        'induction_feature_annotations_provided': True, 'induction_original_policy_provided': False,
        'heldout_examples': 12, 'heldout_training_overlap': 0, 'all_reference_labels_from_true_policy': True}
    write_json(STUDY / 'summary.json', summary)
    lines = ['# 单邮件 ReAct：真实执行、经验归纳与独立测试', '',
        '模型：原版Qwen3-4B；Anaconda cll；物理GPU 8；temperature=0；原生thinking关闭。', '',
        '每个分类任务只有一封邮件，只提供read_email和submit_priority，提交后自动结束。每次创建全新进程和两条初始消息，模型服务不保存跨请求对话。', '',
        '| 条件 | 邮件数 | 已提交 | 正确 | 准确率 | 工具调用 | 格式错误 |', '| --- | --- | --- | --- | --- | --- | --- |']
    for name, rows in [('提供政策的20条经验采集', teacher), ('独立测试：无skill', test['baseline']), ('独立测试：归纳skill', test['learned_skill'])]:
        lines.append(f"| {name} | {rows['episodes']} | {rows['submitted']} | {rows['correct']} | {rows['accuracy']:.1%} | {rows['tool_calls']} | {rows['format_errors']} |")
    lines += ['', '## 经验与归纳输入', '',
        'H01—H20对应经过可辨识性验证的20组赋值，每类5条。正确标签作为离线参考单独附加，原始预测、理由和实际工具返回均保留。', '',
        '归纳器可见邮件事实、研究者核验的bool标注、原始模型预测/理由和正确标签；不可见原始政策文本或测试案例。这个小试验先检查规则归纳环节，并未单独测量从自然语言恢复bool特征的能力。', '',
        f"模型归纳出的可执行规则在64种赋值上匹配真值：{audit['correct']}/64。这是离线规则审计，不是64次模型分类。", '',
        '## 独立测试', '',
        '测试12个未出现在20条经验中的布尔组合，每类3个，固定随机种子20261101，在归纳前确定。两个测试条件使用相同邮件，每封都重置上下文。归纳skill冻结后不根据测试答案修改。', '',
        '| 邮件 | abcdef | 真值 | 无skill预测 | 归纳skill预测 |', '| --- | --- | --- | --- | --- |']
    baseline = {r['id']: r for r in test['baseline']['episodes_detail']}
    for row in test['learned_skill']['episodes_detail']:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {baseline[row['id']]['predicted']} | {row['predicted']} |")
    lines += ['', '## 单封轨迹风格', '',
        f"任务步数分布：{dict(lengths)}；全部分类请求的最大输入为{summary['max_classifier_prompt_tokens']} token。", '',
        '每条轨迹保留模型实际生成的简短判断、一个动作和环境返回。提交即结束，没有跨邮件的列表分页过程。', '',
        '## 经验采集逐条结果', '', '| 经验 | abcdef | 正确标签 | 模型提交 | 步数 |', '| --- | --- | --- | --- | --- |']
    for row in teacher['episodes_detail']:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['predicted']} | {row['tool_calls']} |")
    lines += ['', '## 文件', '',
        '- EXPERIENCES_REAL.json：20条真实单邮件交互及单独附加的正确标签。',
        '- runs/teacher/Hxx/react_trace.md：逐条经验的实际轨迹。',
        '- induction/skill.md：模型实际归纳的冻结skill；raw_response_*.json保留原始生成。',
        '- induction/learner_inputs.json、initial_messages.json：归纳器确切看到的经验与提示词。',
        '- runs/baseline/Txx、runs/learned_skill/Txx：两个条件的独立测试轨迹。',
        '- heldout_plan.json、teacher_summary.json、test_results.json、summary.json：样本与结果。', '',
        '本轮任务粒度、工具接口、4条布尔样例和邮件换行展示均与旧批量试跑有差异，不把分数变化归因于某一个因素。12封测试属于流程试跑。', '']
    (STUDY / 'REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
    archive = STUDY / 'single_mail_actual_pipeline_20261101.zip'
    assert not archive.exists()
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive)})
    with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as output:
        for path in sorted(STUDY.rglob('*')):
            if path.is_file() and path != archive:
                output.write(path, str(path.relative_to(STUDY)))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive), 'sha256': digest})
    print(json.dumps(summary, ensure_ascii=False), flush=True)


def main():
    deadline = time.monotonic() + 900
    while True:
        status = read_json(STUDY / 'status.json') if (STUDY / 'status.json').exists() else {}
        if status.get('phase') == 'teacher_complete': break
        if status.get('phase') == 'teacher_error': raise RuntimeError(status)
        if time.monotonic() > deadline: raise TimeoutError('Teacher episodes did not finish')
        time.sleep(2)
    cases = prepare_tests()
    write_json(STUDY / 'status.json', {'phase': 'inducing_skill'})
    skill = induce()
    results = {}
    for condition in ('baseline', 'learned_skill'):
        rows = []
        for case in cases:
            write_json(STUDY / 'status.json', {'phase': 'testing', 'condition': condition,
                'completed': len(rows), 'current': case['id']})
            rows.append(execute_job(condition, case, skill if condition == 'learned_skill' else None))
            results[condition] = summarize(rows)
            write_json(STUDY / 'test_results.json', results)
    report_and_archive()


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        write_json(STUDY / 'status.json', {'phase': 'pipeline_error', 'error': repr(exc)})
        raise
