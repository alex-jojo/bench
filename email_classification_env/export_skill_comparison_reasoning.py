"""Export complete or explicitly truncated reasoning without changing model results."""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

from bench import read_json, write_json
from react_qwen import split_native_thinking


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-root', type=Path, required=True)
    args = parser.parse_args()
    root = args.run_root
    assert read_json(root / 'progress.json')['status'] == 'complete'
    with zipfile.ZipFile(root / 'holdout30_thinking_old_new_skills.zip') as z:
        assert z.testzip() is None
    assert not (root / 'REASONING_EXPORT.json').exists(), 'Already exported; preserve the first export'
    metrics = read_json(root / 'metrics.json')
    inventory = []
    raw_hashes = {}
    for key in ['old_skill', 'new_skill']:
        condition = root / 'conditions' / key
        rows = read_json(condition / 'results.json')['items']
        full = [f'# {key}：含完整或明确标注截断reasoning的30条实际轨迹', '',
                '推理文本转写自模型原始响应。未闭合或未产生最终JSON时保留该状态，不推测或补写分类。', '']
        for row in rows:
            qid = row['id']
            run = condition / 'runs' / qid
            source = run / 'raw_response.json'
            received = source.exists()
            if received:
                raw_hashes[str(source.relative_to(root))] = sha(source)
                response = read_json(source)
                content = response['choices'][0]['message']['content']
            else:
                content = ''
            reasoning, final = split_native_thinking(content)
            closed = '</think>' in content
            incomplete = '<think>' in content and not closed
            if incomplete:
                reasoning = content.split('<think>', 1)[1]
                final = ''
                (run / 'native_thinking_incomplete.txt').write_bytes(reasoning.encode('utf-8'))
            state = ('已闭合' if closed else '未闭合；保留原始未完成输出' if incomplete else
                     '未生成可分离的原生推理块' if received else '未收到模型响应')
            inventory.append({'condition': key, 'id': qid, 'reasoning_closed': closed,
                              'incomplete_native_reasoning': incomplete, 'reasoning_characters': len(reasoning),
                              'finish_reason': row['finish_reason'],
                              'recorded_prediction': row['predicted'], 'raw_response_sha256': sha(source) if received else None})
            full += [f'## {qid}', '', '### 初始 Observation', '', '```json',
                     json.dumps(read_json(run / 'initial_observation.json'), ensure_ascii=False, indent=2),
                     '```', '', f'### Native reasoning：{state}', '', '````text',
                     reasoning if reasoning else '[没有可分离的原生推理文本；完整响应另见raw_response.json。]', '````', '', '### 最终回答', '']
            if final:
                full += ['````text', final, '````', '']
            else:
                full += ['没有可分离的最终回答；没有从推理正文中猜测标签。', '']
            full += ['### 记录的动作与程序返回', '', '```json',
                     json.dumps({'action': row['action'], 'observation': row['observation']}, ensure_ascii=False, indent=2),
                     '```', '']
        (condition / 'TRAJECTORIES_WITH_REASONING_30.md').write_bytes(('\n'.join(full) + '\n').encode('utf-8'))
    assert all(sha(root / path) == digest for path, digest in raw_hashes.items())
    write_json(root / 'REASONING_EXPORT.json', {'export_only_no_model_calls': True,
        'predictions_metrics_skills_and_raw_responses_unchanged': True,
        'incomplete_reasoning_recovered_from_raw_response': [r for r in inventory if r['incomplete_native_reasoning']],
        'items': inventory})
    (root / 'provenance/code/export_skill_comparison_reasoning.py').write_bytes(Path(__file__).read_bytes())
    original_summary = root / 'SUMMARY_ORIGINAL_DRIVER.md'
    original_summary.write_bytes((root / 'SUMMARY.md').read_bytes())
    lines = ['# Thinking提取新skill：新旧skill的30题实测', '',
        '一次thinking提取新skill；提取prompt和20条人造经验与旧提取一致。提取调用不含真规则、旧skill、测试邮件或答案。首份最终正文原样固定。', '',
        '两份skill答题均开启thinking：temperature=0.6、top_p=0.95、后端top_k=20、max_tokens=4096。相同30题，每题一次模型调用，最多一次提交。分类时不提供原规则或20条轨迹。', '',
        '| skill | 正确/30 | 总准确率 | 已提交 | 错误标签 | 未提交 | 预算截断次数 | 四类平均准确率 |',
        '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for key, title in [('old_skill', '旧skill：非thinking提取'), ('new_skill', '新skill：thinking提取')]:
        m = metrics[key]
        lines.append(f"| {title} | {m['correct']}/30 | {m['accuracy']:.2%} | {m['submitted']}/30 | {m['submitted']-m['correct']} | {m['missing']} | {m['truncated_response_count']} | {m['balanced_accuracy']:.2%} |")
    lines += ['', '未提交按错误计入30题总分；预算截断可能同时造成格式错误和未提交，这些不是互斥计数。没有为得到分类而重试、补写或从未完成reasoning中提取标签。', '',
        '共1次新提取、60次分类调用。采样未固定seed，本报告是一轮同配置对比。两份skill均保留P1须有截止时间的错误限制，与训练经验H11冲突；这条作者核查未用于修改skill或给测试Agent提示。', '',
        '## 逐题对照', '', '| 题号 | abcdef | 正确标签 | 旧skill | 新skill |', '| --- | --- | --- | --- | --- |']
    for row in read_json(root / 'comparison.json')['items']:
        lines.append(f"| {row['id']} | {row['bits']} | {row['expected']} | {row['old_skill']} | {row['new_skill']} |")
    lines += ['', '## 数据与轨迹', '',
        '- NEW_SKILL.md / OLD_SKILL.md：两份实际skill，均未修改。',
        '- extraction：新提取的原始request、完整模型响应、native reasoning及最终正文。',
        '- conditions/old_skill/TRAJECTORIES_WITH_REASONING_30.md：旧skill组完整轨迹，含截断标记。',
        '- conditions/new_skill/TRAJECTORIES_WITH_REASONING_30.md：新skill组完整轨迹，含截断标记。',
        '- native_thinking_incomplete.txt：从原始响应单独恢复的未闭合推理；原始响应和评分没有改变。', '']
    (root / 'SUMMARY.md').write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
    archive = root / 'holdout30_thinking_old_new_skills_complete_records.zip'
    assert not archive.exists()
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(root.rglob('*')):
            if path.is_file() and path.suffix != '.zip':
                z.write(path, path.relative_to(root).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
    print(json.dumps({'archive': str(archive), 'sha256': sha(archive),
        'incomplete_reasoning_records': sum(r['incomplete_native_reasoning'] for r in inventory)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
