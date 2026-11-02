"""Audit saved actual episodes and produce a concise report; no model calls."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import statistics
from collections import Counter
from pathlib import Path
from bench import read_json, write_json
from build_data import extract_rendered_features
from react_qwen import parse_decision


def oracle(x):
    a, b, c, d, e, f = x
    return 'P0' if a and b and c else 'P1' if (a and b) or d else 'P2' if a or b else 'P3'


def finalize(root):
    packet = read_json(root / 'EXPERIENCES_REAL.json')['experiences']
    training = {tuple(e['features'][v] for v in 'abcdef') for e in packet}
    tests = read_json(root / 'heldout_plan.json')['cases']
    assert len(training) == 20 and len(tests) == 12
    assert not training.intersection(tuple(c['features'][v] for v in 'abcdef') for c in tests)
    for e in packet:
        assert extract_rendered_features(e['email']) == e['features']
        assert oracle(tuple(e['features'][v] for v in 'abcdef')) == e['reference_priority']
    unique = 0
    for state in itertools.product((0, 1), repeat=6):
        lower = max([3 - int(e['reference_priority'][1]) for e in packet
            if all(e['features'][v] <= state[i] for i, v in enumerate('abcdef'))] + [0])
        upper = min([3 - int(e['reference_priority'][1]) for e in packet
            if all(state[i] <= e['features'][v] for i, v in enumerate('abcdef'))] + [3])
        assert lower == upper == 3 - int(oracle(state)[1])
        unique += 1
    original = read_json(root / 'test_results.json')
    conditions = {'teacher': read_json(root / 'teacher_summary.json'),
                  'baseline': original['baseline'], 'learned_skill': original['learned_skill'],
                  'text_skill': read_json(root / 'text_skill_results.json')}
    tool_counts, step_counts, decision_lengths, prompt_tokens = Counter(), Counter(), [], []
    for condition, result in conditions.items():
        for row in result['episodes_detail']:
            path = root / 'runs' / condition / row['id']
            manifest = read_json(path / 'manifest.json')
            assert manifest['email_ids'] == [row['id']] and manifest['feedback'] == 'record_only'
            data = root / 'datasets' / ('teacher' if condition == 'teacher' else 'heldout') / row['id']
            message = read_json(data / 'public/mailbox.json')['messages'][0]
            assert extract_rendered_features(message) == row['features']
            assert oracle(tuple(row['features'][v] for v in 'abcdef')) == row['expected']
            context = (path / 'frozen_context.md').read_text(encoding='utf-8')
            assert manifest['metadata']['context_sha256'] == hashlib.sha256(context.encode()).hexdigest()
            if condition == 'baseline': assert context == ''
            if condition == 'text_skill': assert context == (root / 'text_induction/skill.md').read_text(encoding='utf-8').strip()
            events = [json.loads(line) for line in (path / 'trace.jsonl').read_text(encoding='utf-8').splitlines()]
            requests = [e['payload'] for e in events if e['event'] == 'model_request']
            outputs = [e['payload'] for e in events if e['event'] == 'assistant_message']
            assert requests[0]['message_count'] == 2
            steps = read_json(path / 'react_steps.json')['steps']
            assert len(steps) == len(outputs)
            step_counts[len(steps)] += 1
            for step, output in zip(steps, outputs):
                assert parse_decision(output['content'])['action'] == step['action']
                assert 'reference_priority' not in step['observation']
                assert step['action']['arguments']['email_id'] == row['id']
                tool_counts[step['action']['name']] += 1
                decision_lengths.append(len(step['thought']))
                prompt_tokens.append(output['usage']['prompt_tokens'])
            assert steps[-1]['action']['name'] == 'submit_priority' and steps[-1]['observation']['terminal']
    summary = {'conditions': {name: {k: v for k, v in value.items() if k != 'episodes_detail'} for name, value in conditions.items()},
        'classifier_episodes': sum(c['episodes'] for c in conditions.values()), 'tool_counts': dict(tool_counts),
        'episode_steps': dict(step_counts), 'max_classifier_prompt_tokens': max(prompt_tokens),
        'thought_characters': {'min': min(decision_lengths), 'median': statistics.median(decision_lengths), 'max': max(decision_lengths)},
        'all_episodes_fresh_context': True, 'all_mail_facts_match_bits': True, 'all_reference_labels_match_true_policy': True,
        'training_labels_monotone_identifiability': {'determined': unique, 'total': 64},
        'heldout_training_overlap': 0, 'induction_feature_annotations_provided': True,
        'learned_skill_has_not_recovered_target_policy': True}
    write_json(root / 'FINAL_SUMMARY.json', summary)
    lines = ['# 单邮件任务试跑结果', '',
        '每次只处理一封邮件，重新创建进程、环境和对话。工具为read_email、submit_priority，提交后立即结束。', '',
        'Qwen3-4B；物理GPU 8；Anaconda cll；temperature=0；原生thinking关闭。', '',
        '| 条件 | 邮件数 | 正确数 | 工具调用 | 格式错误 |', '| --- | --- | --- | --- | --- |']
    names = {'teacher': '提供政策：20条单邮件经验', 'baseline': '12条新组合：无skill',
             'learned_skill': '同12条：使用JSON导出失败后的原文skill', 'text_skill': '同12条：普通文字归纳skill'}
    for name, result in conditions.items():
        lines.append(f"| {names[name]} | {result['episodes']} | {result['correct']} | {result['tool_calls']} | {result['format_errors']} |")
    lines += ['', f"共{summary['classifier_episodes']}个独立分类任务，每个都是2次工具调用；全部任务重置上下文。最大分类输入{max(prompt_tokens)} token。", '',
        '单邮件执行流程已验证，当前配置的分类和归纳仍不稳定。20条经验的原始预测全部保留；正确标签在后台计算后单独附加，执行期间不反馈正确性。', '',
        '经验参考标签经验证，在既定单调规则范围内仍能唯一确定64/64种赋值；这与模型是否实际归纳正确是两项检查。', '',
        '## 归纳阶段实际发生的情况', '',
        '归纳器收到20封邮件、实际预测/理由、研究者核验的bool特征标注和正确标签，未收到原始政策或测试案例。本轮先检查有特征标注时的规则归纳。', '',
        '两次JSON输出均有额外数组嵌套，无法按约定执行；原文作为skill单独做了测试。之后仅去掉JSON格式要求，再生成一次普通文字skill。所有输出均未进行语义修改，测试前冻结，未用测试成绩修正规则。', '',
        '文字skill重复列出要求d=1的P0条件，与H08（111000，正确P0）冲突；它未统一解释全部20条经验。原文在text_induction/skill.md。', '',
        '## 查看文件', '',
        '- runs/teacher/H01/react_trace.md：一条完整的真实单邮件轨迹。',
        '- runs/teacher/H02/react_trace.md：另一条独立轨迹，保留原始分类结果。',
        '- EXPERIENCES_REAL.json：20条真实交互与独立的正确标签。',
        '- FINAL_SUMMARY.json：四种条件的统计与隔离、事实、标签核验结果。',
        '- REPORT.md：逐条分类结果、归纳输入和测试说明。', '',
        '测试为12个未出现在经验中的组合，每类3个，三个测试条件使用同一组邮件。该小试跑不用于估计整体泛化水平；旧批量与本轮还存在提示词、工具、4条样例及换行展示差异。', '']
    (root / 'FINAL_REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('study', type=Path)
    finalize(parser.parse_args().study)
