"""Wait for the existing driver, then audit/archive; zero model calls."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

root, driver_pid = Path(sys.argv[1]), int(sys.argv[2])
ready = root.parent / (root.name + '.READY.json')
while True:
    try:
        os.kill(driver_pid, 0)
    except ProcessLookupError:
        break
    time.sleep(10)
progress = json.loads((root / 'PROGRESS.json').read_text())
if progress['stage'] != 'complete':
    ready.write_text(json.dumps({'status': 'driver_failed', 'progress': progress}, indent=2))
    raise SystemExit(1)
audit = Path(__file__).with_name('audit_mail_skill_pyramid.py')
result = subprocess.run([sys.executable, str(audit), str(root)], capture_output=True, text=True)
(root / 'AUDIT_LOG.txt').write_text(result.stdout + result.stderr, encoding='utf-8')
if result.returncode:
    ready.write_text(json.dumps({'status': 'audit_failed', 'returncode': result.returncode}))
    raise SystemExit(result.returncode)
metrics = json.loads((root / 'METRICS.json').read_text())
build = json.loads((root / 'BUILD_REPORT.json').read_text())
rows = json.loads((root / 'RESULTS.json').read_text())['items']
wrong = [r['id'] for r in rows if not r['correct'] and r['predicted'] != 'MISSING']
missing = [r['id'] for r in rows if r['predicted'] == 'MISSING']
lines = ['# SkillPyramid 原生接口：自然邮件实验', '',
         f"最终正确 {metrics['correct']}/30，准确率 {metrics['accuracy']:.2%}。",
         f"错误标签 {len(wrong)} 条，缺失 {len(missing)} 条。", '',
         '输入是未改动的 H01–H20 合成成功轨迹。使用原生成功优化器、build_pyramid 和逐题两阶段 skill_create。',
         '测试期间冻结金字塔；每封邮件最多一次实际分类调用和一次环境提交。',
         'Qwen3-4B native thinking，temperature0.6、top_p0.95、backend top_k20、max_tokens4096，GPU8。', '',
         f"构建输入20个 skill，最终得到 {build['pyramid']['total_skills']} 个 skill，层分布 {build['pyramid']['layer_histogram']}。",
         '若只有 L0，这是上游关系分析/合并输出，不是人工构造的多层金字塔。', '',
         f"本次新框架调用 {metrics['framework_calls']}，实际分类调用 {metrics['classification_calls']}；复用先前H01调用 {metrics['prior_reused_calls']}。",
         f"全部累计真实模型调用 {metrics['cumulative_actual_calls']}。测试正常路径是2次生成skill＋1次分类。", '',
         '上游源码固定在 a0284bda729284c843f0caaba412bfca2d445947，未修改。',
         '运行时增加窄范围解析保护：带NAME/CONTENT标签的skill进入原生纯文本解析，防止正文的动作JSON被误认成整个skill。',
         'H01复用首次原始输出；未重新生成或人工修改skill规则。失败v1、原始响应和复用记录均保留。', '',
         '错误标签：' + (', '.join(wrong) or '无'),
         '缺失：' + (', '.join(missing) or '无'), '',
         'LOCAL_AUDIT.json 为离线核验；没有新增模型调用。训练/构建成本与逐题运行成本均保留。',
         '本实验保留逐题两阶段技能生成，但按用户要求关闭测试期间在线self-evolution。', '']
(root / 'REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
archive = shutil.make_archive(str(root) + '_audited', 'zip', root_dir=root.parent, base_dir=root.name)
p = Path(archive)
ready.write_text(json.dumps({'status': 'audited_complete', 'metrics': metrics, 'archive': archive,
                             'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}, indent=2))
print(ready.read_text(), flush=True)
