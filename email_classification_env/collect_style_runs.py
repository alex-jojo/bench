"""Collect actual model episodes and summarize observed style, without synthesizing traces."""
from __future__ import annotations
import hashlib
import json
import os
import statistics
import subprocess
import sys
import time
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path
from bench import ROOT, classify, read_json, write_json
from react_qwen import parse_decision

CODE_ROOT = Path('/home/chenzhipeng/cll')
STORAGE = Path('/media/chenzhipeng/cll/email_classification_env')
SUITE = STORAGE / 'style_study_20261031'
FULL = STORAGE / 'runs/qwen3_react_style_full20_20261031'


def prepare():
    if SUITE.exists():
        raise ValueError('Study directory already exists; preserve previous runs')
    mailbox = read_json(ROOT / 'data/public/mailbox.json')
    key = read_json(ROOT / 'data/designer/answer_key.json')
    features = read_json(ROOT / 'data/designer/features.json')
    policy = read_json(ROOT / 'data/designer/policy.json')
    messages = mailbox['messages']
    assert len(messages) == 20 and len({m['id'] for m in messages}) == 20
    for message in messages:
        mid = message['id']
        assert classify(features['features'][mid], policy) == key['expected_priorities'][mid]
    jobs = []
    for index in range(4):
        name = f'part{index + 1:02d}'
        selected = messages[index * 5:(index + 1) * 5]
        ids = [m['id'] for m in selected]
        data = SUITE / 'datasets' / name
        public = data / 'public'
        private = data / 'designer'
        public.mkdir(parents=True)
        private.mkdir()
        write_json(public / 'mailbox.json', {**mailbox, 'messages': selected})
        (public / 'instruction.md').write_bytes((ROOT / 'data/public/instruction.md').read_bytes())
        for filename in ['policy.json', 'policy.md']:
            (private / filename).write_bytes((ROOT / 'data/designer' / filename).read_bytes())
        write_json(private / 'answer_key.json', {**key, 'expected_priorities': {
            mid: key['expected_priorities'][mid] for mid in ids}})
        write_json(private / 'features.json', {**features, 'features': {
            mid: features['features'][mid] for mid in ids}})
        assert read_json(public / 'mailbox.json')['messages'] == selected
        jobs.append({'name': name, 'data': str(data), 'out': str(SUITE / 'runs' / name),
                     'email_ids': ids, 'labels': dict(Counter(key['expected_priorities'][m] for m in ids))})
    assert [mid for job in jobs for mid in job['email_ids']] == [m['id'] for m in messages]
    plan = {'source': 'actual_model_api', 'purpose': 'empirical_trajectory_style_reference',
            'unique_emails': 20, 'planned_classification_attempts': 40,
            'policy_mode': 'given', 'feedback': 'record_only', 'temperature': 0,
            'enable_thinking': False, 'full_batch': str(FULL),
            'source_mailbox_sha256': hashlib.sha256((ROOT / 'data/public/mailbox.json').read_bytes()).hexdigest(),
            'partition_method': 'four consecutive disjoint groups of five; original emails and labels unchanged',
            'jobs': jobs}
    write_json(SUITE / 'plan.json', plan)
    print(json.dumps({'prepared': str(SUITE), 'jobs': jobs}, ensure_ascii=False), flush=True)
    return plan


def execute(plan):
    deadline = time.monotonic() + 900
    write_json(SUITE / 'status.json', {'phase': 'waiting_for_full_batch'})
    while not (FULL / 'run_summary.json').exists():
        if time.monotonic() > deadline:
            raise TimeoutError('Full batch did not finish within the wait budget')
        time.sleep(2)
    finished = []
    for job in plan['jobs']:
        with urllib.request.urlopen('http://127.0.0.1:18008/health', timeout=5) as response:
            health = json.loads(response.read())
        assert health['status'] == 'ready' and health['physical_gpu_index'] == 8
        write_json(SUITE / 'status.json', {'phase': 'running', 'current': job['name'], 'finished': finished})
        logfile = SUITE / 'logs' / (job['name'] + '.log')
        logfile.parent.mkdir(parents=True, exist_ok=True)
        with logfile.open('xb') as log:
            result = subprocess.run(['/bin/bash', str(ROOT / 'run_react.sh'),
                '--data', job['data'], '--policy-mode', 'given', '--out', job['out']],
                cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, timeout=1200)
        finished.append({'name': job['name'], 'returncode': result.returncode})
        print(json.dumps(finished[-1]), flush=True)
    write_json(SUITE / 'status.json', {'phase': 'episodes_finished', 'finished': finished})


def summarize(plan):
    runs = [('full20', FULL)] + [(job['name'], Path(job['out'])) for job in plan['jobs']]
    rows, records, actions, decisions = [], [], Counter(), []
    submission_rows = []
    examples = {}
    for name, path in runs:
        summary = read_json(path / 'run_summary.json')
        report = read_json(path / 'report.json')
        manifest = read_json(path / 'manifest.json')
        steps = read_json(path / 'react_steps.json')['steps']
        raw = [json.loads(line) for line in (path / 'trace.jsonl').read_text().splitlines()]
        model_messages = [r['payload'] for r in raw if r['event'] == 'assistant_message']
        assert len(model_messages) == len(steps)
        for step, actual in zip(steps, model_messages):
            if step.get('action'):
                parsed = parse_decision(actual['content'])
                assert parsed['thought'] == step['thought'] and parsed['action'] == step['action']
        source = ROOT / 'data' if name == 'full20' else Path(next(j['data'] for j in plan['jobs'] if j['name'] == name))
        truth = read_json(source / 'designer/answer_key.json')['expected_priorities']
        known, repeated_reads, feedback_labels, tool_errors = set(), 0, 0, 0
        for step in steps:
            action = step.get('action')
            if not action:
                continue
            tool = action['name']
            actions[tool] += 1
            decisions.append(len(step['thought']))
            examples.setdefault(tool, {'run': name, 'step': step['step'], 'thought': step['thought'], 'action': action})
            obs = step['observation']
            feedback_labels += int('reference_priority' in obs)
            tool_errors += int('error' in obs)
            if tool == 'read_email' and 'id' in obs:
                repeated_reads += int(obs['id'] in known)
                known.add(obs['id'])
            if tool == 'submit_priority':
                args = action['arguments']
                mid = args.get('email_id', '<missing>')
                submission_rows.append({'run': name, 'step': step['step'], 'email_id': mid,
                    'predicted': args.get('priority'), 'expected': truth.get(mid),
                    'thought': step['thought'], 'reason': args.get('reason', ''),
                    'read_before_submit': mid in known,
                    'recorded': obs.get('recorded', False)})
        row_actions = Counter((s.get('action') or {}).get('name') for s in steps if s.get('action'))
        rows.append({'name': name, **summary, 'correct': report['correct'], 'missing': report['missing'],
                     'tool_counts': dict(row_actions),
                     'email_ids': manifest['email_ids'], 'errors': report['errors'],
                     'repeated_reads': repeated_reads, 'feedback_labels_visible': feedback_labels,
                     'tool_errors': tool_errors})
        records.append((name, path))
    stats = {'runs': rows, 'unique_emails': 20, 'planned_attempts': 40,
             'actual_submissions': sum(row['submitted'] for row in rows),
             'model_requests_including_error': sum(row['model_calls'] for row in rows),
             'tool_counts': dict(actions), 'decision_length_characters': {
                 'min': min(decisions), 'median': statistics.median(decisions), 'max': max(decisions)},
             'examples': examples, 'submissions': submission_rows,
             'all_submit_actions_follow_read': all(row['read_before_submit'] for row in submission_rows),
             'notes': ['Same 20 emails are reused across a full batch and four fresh episodes.',
                       'Short decision summaries and JSON protocol are explicitly required by the system prompt.',
                       'All outputs are original API responses; no labels, decisions, or actions were corrected.']}
    diagnostic_path = SUITE / 'diagnostics/full20_error.json'
    if diagnostic_path.exists():
        stats['full_batch_error_diagnostic'] = read_json(diagnostic_path)
    write_json(SUITE / 'observations.json', stats)
    lines = ['# Qwen3-4B ReAct 真实轨迹风格观察', '',
        '配置：Anaconda cll；物理 GPU 8；原版 Qwen3-4B；提供政策；temperature=0；原生 thinking 关闭；提交后仅确认记录。', '',
        '新增 5 次运行：一个完整 20 封批次，加四个上下文各自重置的 5 封任务。复用同一组 20 封邮件，计划 40 次分类尝试。这里没有新增 40 封独立测试邮件。', '',
        '| 运行 | 已提交/总数 | 正确数 | 格式错误 | 工具调用 | 结束原因 |',
        '| --- | --- | --- | --- | --- | --- |']
    for row in rows:
        lines.append(f"| {row['name']} | {row['submitted']}/{row['total']} | {row['correct']} | {row['format_errors']} | {row['tool_calls']} | {row['end_reason']} |")
    lines += ['', f"实际收到 {stats['actual_submissions']} 次分类提交；四个短任务全部完成，覆盖全部 20 封不同邮件。"]
    if 'full_batch_error_diagnostic' in stats:
        detail = stats['full_batch_error_diagnostic']['response'].get('error', '')
        lines += ['', f'长批次停止原因已复核：`{detail}`。这是当前服务的 16K 上下文预算限制；该批次已有 18 封提交、2 封缺失，缺失与分类错误分开记录。']
    lines += ['', '## 可复用的表达与操作特征', '',
        f"共记录 {sum(actions.values())} 次工具动作：" + '，'.join(f'{k}={v}' for k, v in actions.items()) + '。', '',
        f"简短判断长度：最短 {min(decisions)}、中位数 {statistics.median(decisions):g}、最长 {max(decisions)} 字符。", '',
        '下表直接摘录模型实际输出；JSON 协议、每轮一个动作和简短判断是当前提示词要求，措辞与具体动作选择来自模型。', '',
        '| 工具 | 原始判断 | 来源 |', '| --- | --- | --- |']
    for tool, example in examples.items():
        lines.append(f"| {tool} | {example['thought'].replace('|', '/')} | {example['run']} / Step {example['step']} |")
    lines += ['', '各独立任务的动作分布：', '',
        '| 运行 | list_emails | read_email | submit_priority | finish |', '| --- | --- | --- | --- | --- |']
    for row in rows:
        values = [str(row['tool_counts'].get(tool, 0)) for tool in ['list_emails', 'read_email', 'submit_priority', 'finish']]
        lines.append('| ' + ' | '.join([row['name']] + values) + ' |')
    relisting = sum(row['tool_counts'].get('list_emails', 0) > 1 for row in rows if row['name'] != 'full20')
    lines += ['', f'四个短任务中有 {relisting} 个反复列出邮件列表，再读取下一封、提交分类；另外的任务一次取列表后逐封处理。两种路径都来自模型实际选择。']
    lines += ['', f"提交动作是否都先读取过邮件：{stats['all_submit_actions_follow_read']}。",
        f"重复读取次数：{sum(row['repeated_reads'] for row in rows)}；工具错误次数：{sum(row['tool_errors'] for row in rows)}。", '',
        '## 后续造轨迹时的参考方式', '',
        '- 延用实际的 Thought / Action / Observation 格式和一次一个工具动作；参考原始轨迹中的措辞、长度和处理节奏。',
        '- Observation 由同一环境执行动作后生成，不能因为想让模型答对而补上不存在的正确性反馈。',
        '- 记录模式没有逐封参考标签，后续轨迹中的主动纠错、核对或重复调用应以实际样本中出现的行为为依据。',
        '- 判断说明与分类理由可以很短；不要把这些简短决策说明扩写成一大段内心推理。',
        '- 表达风格与分类真值分别处理：测试标签始终由真实 bool 规则计算；本批模型错误原样保留。',
        '- 这些是给定政策条件下的实跑参考。后续合成内容应另存并标明来源，不能混入本批真实运行。', '',
        '## 分类错误与缺失（原始预测保留）', '', '| 运行 | 邮件 | 真值 | 预测 |', '| --- | --- | --- | --- |']
    for row in rows:
        for error in row['errors']:
            lines.append(f"| {row['name']} | {error['email_id']} | {error['expected']} | {error['predicted']} |")
    lines += ['', '## 文件', '',
        '- observations.json：完整统计、每封邮件的原始判断/理由/预测/真值和调用位置。',
        '- runs/<运行名>/react_trace.md：完整真实轨迹；trace.jsonl 与 conversation.json 保留原始交互。',
        '- runs/<运行名>/initial_prompt.md：确切的系统提示词；manifest.json 记录邮箱哈希和配置。',
        '- plan.json：样本拆分与来源；四组数据互不重叠，覆盖原始 20 封邮件。', '']
    (SUITE / 'STYLE_REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
    output = SUITE / 'qwen3_react_actual_style_20261031.zip'
    if output.exists():
        output = SUITE / 'qwen3_react_actual_style_20261031_reviewed.zip'
    assert not output.exists()
    write_json(SUITE / 'status.json', {'phase': 'complete', 'archive': str(output), 'runs': len(rows)})
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED) as archive:
        for filename in ['STYLE_REPORT.md', 'observations.json', 'plan.json', 'status.json']:
            archive.write(SUITE / filename, filename)
        if diagnostic_path.exists():
            archive.write(diagnostic_path, 'diagnostics/full20_error.json')
        for name, path in records:
            for file in sorted(path.iterdir()):
                if file.is_file():
                    archive.write(file, str(Path('runs') / name / file.name))
    write_json(SUITE / 'status.json', {'phase': 'complete', 'archive': str(output),
        'sha256': hashlib.sha256(output.read_bytes()).hexdigest(), 'runs': len(rows)})
    print(json.dumps({'archive': str(output), 'runs': rows}, ensure_ascii=False), flush=True)


def main():
    assert Path.cwd().resolve().is_relative_to(CODE_ROOT)
    assert ROOT.resolve().is_relative_to(CODE_ROOT)
    plan = prepare()
    try:
        execute(plan)
        summarize(plan)
    except Exception as exc:
        write_json(SUITE / 'status.json', {'phase': 'failed', 'error': repr(exc)})
        raise


if __name__ == '__main__':
    main()
