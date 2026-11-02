"""A text-only skill condition, triggered by failed JSON-schema induction."""
from __future__ import annotations
import hashlib
import json
import time
import zipfile
from pathlib import Path
from bench import read_json, write_json
from react_qwen import completion
from run_single_mail_study import ROOT, STUDY, execute_job, summarize


def main():
    deadline = time.monotonic() + 900
    while True:
        status = read_json(STUDY / 'status.json')
        if status['phase'] == 'complete': break
        if status['phase'] == 'pipeline_error': raise RuntimeError(status)
        if time.monotonic() > deadline: raise TimeoutError('Initial pipeline did not finish')
        time.sleep(2)
    format_audit = read_json(STUDY / 'induction/format_audit.json')
    assert len(format_audit['format_errors']) == 2
    folder = STUDY / 'text_induction'
    folder.mkdir()
    write_json(folder / 'condition.json', {
        'trigger': 'Two invalid executable-rule JSON outputs; text-only output removes that extra requirement.',
        'condition_chosen_using_heldout_scores': False, 'original_policy_provided': False,
        'same_twenty_training_examples': True, 'feature_annotations_provided': True})
    payload = read_json(STUDY / 'induction/learner_inputs.json')
    system = ('你要从20条有正确标签的经验归纳邮件分类skill。'
        'features是研究者核验的布尔事实标注，correct_label是正确答案；agent_prediction和agent_reason可能有错。'
        '已知优先级顺序为P0高于P1高于P2高于P3，规则由正向布尔因素的AND/OR组成，任一位从0变1不会降低优先级。'
        '六个变量都允许参与，不要预设哪个变量无关。'
        '根据经验归纳能统一解释所有正确标签的简洁规则，并在输出前检查它们与20条正确标签是否一致。'
        '只输出最终中文skill正文：说明变量含义、按顺序执行的分类条件、时间边界和不影响分类的因素。'
        '可以用简洁的布尔表达式。不需要JSON，不输出分析过程或逐条讨论经验。')
    messages = [{'role': 'system', 'content': system},
                {'role': 'user', 'content': json.dumps(payload, ensure_ascii=False, separators=(',', ':'))}]
    write_json(folder / 'initial_messages.json', messages)
    write_json(STUDY / 'status.json', {'phase': 'text_skill_induction'})
    response = completion('http://127.0.0.1:18008/v1/chat/completions', 'Qwen3-4B', messages, 1200, '', 180)
    write_json(folder / 'raw_response.json', response)
    content = response['choices'][0]['message']['content']
    skill = folder / 'skill.md'
    skill.write_text(content, encoding='utf-8')
    write_json(folder / 'frozen_skill.json', {'path': str(skill), 'sha256': hashlib.sha256(skill.read_bytes()).hexdigest(),
        'source': 'actual_model_api', 'semantic_edits_by_author': False})
    cases = read_json(STUDY / 'heldout_plan.json')['cases']
    rows = []
    for case in cases:
        write_json(STUDY / 'status.json', {'phase': 'text_skill_testing', 'completed': len(rows), 'current': case['id']})
        rows.append(execute_job('text_skill', case, skill))
        write_json(STUDY / 'text_skill_results.json', summarize(rows))
    score = summarize(rows)
    summary = read_json(STUDY / 'summary.json')
    summary['heldout_text_skill'] = {k: v for k, v in score.items() if k != 'episodes_detail'}
    summary['text_skill_trigger'] = 'JSON-schema failure, without heldout-score feedback'
    write_json(STUDY / 'summary.json', summary)
    report = STUDY / 'REPORT.md'
    lines = ['', '## 补充条件：仅输出文字skill', '',
        '两次JSON规则输出均出现嵌套层级错误，因此额外运行一次文字skill归纳。此条件由格式问题触发，未向归纳器提供测试成绩或参考标签；使用相同20条经验和已冻结的12封测试邮件。', '',
        f"文字skill条件：{score['correct']}/{score['episodes']}，工具调用{score['tool_calls']}次，格式错误{score['format_errors']}次。", '',
        '模型实际输出保存在text_induction/skill.md；未进行语义修改。测试轨迹在runs/text_skill/Txx。', '',
        '| 邮件 | 真值 | 文字skill预测 |', '| --- | --- | --- |']
    lines += [f"| {row['id']} | {row['expected']} | {row['predicted']} |" for row in rows]
    with report.open('a', encoding='utf-8') as handle:
        handle.write('\n'.join(lines) + '\n')
    archive = STUDY / 'single_mail_actual_pipeline_20261101_text_skill.zip'
    assert not archive.exists()
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive)})
    with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as output:
        for path in sorted(STUDY.rglob('*')):
            if path.is_file() and path.suffix != '.zip':
                output.write(path, str(path.relative_to(STUDY)))
    write_json(STUDY / 'status.json', {'phase': 'complete', 'archive': str(archive),
        'sha256': hashlib.sha256(archive.read_bytes()).hexdigest()})
    print(json.dumps({k: v for k, v in score.items() if k != 'episodes_detail'}), flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        write_json(STUDY / 'status.json', {'phase': 'text_skill_error', 'error': repr(exc)})
        raise
