# 早期 P01（legacy_P01）历史说明

本文及 `build*.py`、`mechanism.py` 针对早期单实例 P01。当前 P01–P12 repaired v4
使用主 `README.md` 和 `data/puzzle12_repaired_v4`；两者的 P01 布局和目标不同。
旧命令在服务器使用 `--data /home/chenzhipeng/cll/bench/data/p01_state_prediction_v1`。
以下保留历史实验记录，不是当前十二实例套件的构建或运行指南。

Python标准库实现。固定20条合成学习经验，测试改为12道独立下一状态预测题。
每题给当前棋盘与指定按钮，只允许一次完整棋盘提交。公开接口不加载答案或转移规则。

从工作区根目录构造新原型：

```powershell
python -m state_prediction_env.build
python -m state_prediction_env.audit
python -m state_prediction_env.serve --case T01
```

默认数据：`output/p01_state_prediction_20261104_v1/data`。
构造器拒绝覆盖已有目录；重建请指定全新`--out`。

离线判分：

```powershell
python -m state_prediction_env.evaluate --predictions 路径/predictions.jsonl
```

每行包含`id`和九位字符串`next_state`，可带字符串`reason`。
重复或未知题号报错；缺失、格式错误和棋盘不完全一致均计错。
若指定`--out`，结果文件必须尚不存在。判分报告属于作者侧，不传回答题会话。

归纳方法只读取`data/public/training/learner_pack.json`及公开布局。
skill-only答题只接收冻结skill、当前一题、公开布局和测试说明。
`private/`、作者预览、参考预测、manifest、实现代码不属于模型输入。
本地文件目录不是安全边界，未来执行控制器应仅传公开消息。

`mechanism.py`和构造器为作者工具；`session.py`只读取公开文件。
`audit.py`用独立坐标模拟器核验4608种状态—动作组合、132次历史点击、12道测试、
公开输入边界、单次提交、缺失/非法预测计分，以及9种预定义片面规则。
所有检查均为离线程序输出。

## 用 Trace2Skill 学习 P01 的状态转移

新版英文规则归纳入口为 `python -m state_prediction_env.run_trace2skill_upstream`，
prompt profile 为 `english_transition_v2`。
用上游 success analysis 处理 12 条成功轨迹，error analysis 处理 8 条失败轨迹，
再交给上游 `CombinedParallelSkillEvolver`。Qwen 归纳、Trace2Skill 分析、初始 SKILL.md
和 MAP/MERGE/TRANSLATION/VERIFICATION 共用英文的三类 glyph 转移规则学习目标。
成功分析保留有区分力的状态转移证据，失败分析区分终局失败与实际发生的逐步变化。
MAP 等系统提示词移除了表格专用对象和例子，补丁格式与合并、翻译、验证算法沿用上游。
生成的整个 skill 目录逐字放入测试上下文。

```bash
cd /home/chenzhipeng/cll/bench
PY=/home/chenzhipeng/anaconda3/envs/cll/bin/python
"$PY" -m state_prediction_env.run_trace2skill_upstream extract --gpu 8 \
  --out results/p01_trace2skill_upstream_extract_v1
"$PY" -m state_prediction_env.run_trace2skill_upstream test --gpu 8 \
  --extraction results/p01_trace2skill_upstream_extract_v1 \
  --out results/p01_trace2skill_upstream_test30_v1
```

该入口提取预算为 8192，要求所选服务支持 8K 输出。可加 `--dry-run` 做零生成预检。
下面的旧入口使用此前的 P01 专用提示词，供已有运行与历史结果使用。

服务器入口为 `python -m state_prediction_env.run_trace2skill`。在
`/home/chenzhipeng/cll/bench` 执行，使用已有的 `cll` Python 环境和固定版本的
`Trace2Skill` 检出。默认走 GPU 8 的既有服务，提取和作答均为 4K。
需要 8K 提取时，显式指定 `--gpu 2`，会复用其既有服务，作答仍为 4K。
开始前选择空闲的服务。以下命令用 GPU 2 演示，输出目录必须为新目录。

```bash
cd /home/chenzhipeng/cll/bench
PY=/home/chenzhipeng/anaconda3/envs/cll/bin/python

"$PY" -m state_prediction_env.run_trace2skill extract --gpu 2 --scope all \
  --out results/p01_trace2skill_all_extract_v1

"$PY" -m state_prediction_env.run_trace2skill test --gpu 2 \
  --extraction results/p01_trace2skill_all_extract_v1 \
  --out results/p01_trace2skill_all_test30_v1
```

用 `--scope success-only` 和不同的输出目录运行只看 12 条成功轨迹的对照组。
两个条件都使用四个 MAP 批次、一次 REDUCE，再由上游程序应用单个
`SKILL.md` 补丁。全量组每批包含 3 条成功、2 条失败轨迹，成功组每批包含
3 条成功轨迹。终局失败只标记轨迹来源，每步仍作为环境观测输入。
提取读取公开 `learner_pack.json` 和其中的布局，测试题与作者答案分离。

两条命令都可加 `--dry-run` 做零生成的 tokenizer 预检。测试预检需要已完成的提取目录。
提取完成时根目录的 `SKILL.md` 会记录哈希，任何一个 MAP 批次或 REDUCE 失败都会阻止冻结。
测试逐题提交一次，`METRICS.json` 按只翻自身、联动右邻、联动左邻分别计分。
两阶段保留请求、原始响应和分开的 thinking 与最终输出。

六组对比入口为 `python -m state_prediction_env.run_comparison --out results/<新目录>`。
默认使用 `--prompt-profile english_transition_v2`；`--prompt-profile legacy`
显式选择历史中文归纳与旧 P01 专用 Trace2Skill 提示。历史记录回放依据保存的 profile 分派。
全部使用物理 GPU 8，在同一套均衡 30 题上串行运行直接做、完整规则、
直接 20 条轨迹、一次总结 20 条轨迹、分别总结 20 条轨迹、Trace2Skill。
每条独立 skill 的首次完整输出逐字保存，20 份按 H01—H20 顺序一起提供给测试。
提取预算 8192，测试预算 4096，需要 GPU8 服务的 `max_output_tokens >= 8192`。
逐条独立提取 20 份 skill 的输出预算已提高到 16384。
`--dry-run` 检查固定条件 90 个测试请求与 21 个提取请求，实际 skill 生成后再检查其测试上下文。
进度见 `progress.json`，各组分数见 `SUMMARY.md`，完整日志会自动归档。

已有 20 份独立 skill 中缺少 H03、H13、H14 时，用
`python -m state_prediction_env.recover_twenty_skills --out results/<新目录>`
复用其余 17 份，补齐三份后原样拼接并测试相同 30 题。要求 GPU8 服务的
`--max-output-tokens 16384`，测试预算仍为 4096。该入口保留旧版失败与已完成结果。
