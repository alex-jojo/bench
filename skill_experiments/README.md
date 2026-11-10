# 六组skill实验的共用pipeline

## 新版混合邮件（mail_mixed）与 Trace2Skill

`MixedMailAdapter` 接受每例20条合成记录（10成功、10失败），检查
`LABEL_CONTRACT.json` 文件哈希和明确的 `label_correct/task_success`。
false仅排除提交类别，不提供正确类别；Thought/reason不作为已验证政策。
成功记录走上游Success Memory分析，失败记录走Failure Cause/Memory分析，
随后共用固定版本的 `CombinedParallelSkillEvolver`。仅适配邮件任务和反馈语义，
不额外回传原始邮件到MAP/MERGE/verification，不增加规则语义验证器。
旧 `mail` 成功示范入口保留，两个数据契约不能混用。

新profile为 `email_classification_env/prompts/mail_mixed_english_v4_trace2skill`。
归纳、测试和共享公开结构提示词与已有v4部署逐字一致。新增分析模板基于固定
上游，保留原有报告结构；MAP使用Combined模板的邮件领域替换。每份模板来源和
哈希记录在 `profile_manifest.json`。私有政策和测试答案仅用于given_rules或提交后评分。

服务器配置 `skill_experiments/configs/mail_mixed.json` 引用现有MX01–MX12数据，
默认只选Trace2Skill，可通过 `--conditions` 选择六组。数据不复制进Git；输出应为
新目录，填写已获授权服务的endpoints后才能run。分析/验证16K，演化8K，测试4K。
这是一份新批次配置，不复刻历史逐实例8K/16K续跑。

```bash
python -B -m skill_experiments prepare --config skill_experiments/configs/mail_mixed.json --out /media/chenzhipeng/cll/email_classification_env/bench_runs/mail_mixed_prepare_NEW
python -B -m unittest skill_experiments.test_mixed_mail -v
```

prepare仅执行CPU检查，不发送模型请求。endpoints默认留空，防止接入工作启动推理。

本目录归档现有公共实验流水线。本次同时补齐邮件和 Puzzle 的提示词；配置文件中的数据、tokenizer、输出和模型服务路径是示例，运行前应按实际机器修改。归档和暂存不会启动实验。PR01/BR01 适配器保留原源码，其环境与数据另行提供；部分历史测试依赖作者工作区的冻结夹具，不随本次源码归档复制。

公共 token 计数已独立到 `tokenization.py`，邮件和 Puzzle 不需要导入 PR01 的提示词导出器。Puzzle 的环境源码快照会包含刚整理的公共环境模块和实例配置。实验方式、提示词文本、输出预算和评分逻辑沿用归档源码。

本次只提交最新实际引用的两套提示词：邮件 `mail_priority_english_v3_format`（11 个运行模板及 1 个版本清单），Puzzle `english_transition_v3_format`（11 个模板）。旧版本与未引用的备用模板留在本地，不纳入本次暂存；模板正文保持原样。邮件代码默认路径和配置示例均明确指向最新版，源码快照只收录实际引用的模板。

邮件环境、PR01和Puzzle共用实验编排、模型调用记录、上下文预检、skill冻结、失败处理与汇总。环境adapter提供数据和prompt、交互协议、终止条件及评分。后续环境只需实现adapter接口。

PR01 十二实例示例 `configs/pr01_af_twelve.example.json` 已在原有三组上启用 `trace2skill`，指定仓库的固定上游及独立 16K 分析／验证预算。W01–W12 流程依赖环境通过 `workflow_dependency_env` 自身运行器复用同一个 `UpstreamTrace2Skill`，配置见 `workflow_dependency_env/configs/run.example.json`；这样保留该环境逐步执行、反馈、效率和过程评分以及已有审计。两处均使用原版成功／失败分析与 Combined 演化，只适配公开记录和任务词汇，不向演化阶段额外补原始证据。

| 条件ID | 实验 | 每个实例的参考信息 | 额外提取 |
|---|---|---|---|
| direct | 无上下文 | 只有任务接口与当前题目 | 无 |
| given_rules | 给规则 | 当前实例完整真实规则 | 无 |
| direct20 | 给20条轨迹 | 当前实例全部20条训练经历 | 无 |
| qwen_one | Qwen写一条 | 从全部20条提取的一份完整skill | 1次 |
| qwen_twenty | Qwen写20条 | 分别从每条经历独立提取，20份原文拼接 | 20次 |
| trace2skill | Trace2Skill | 固定版本上游产生的完整skill目录 | 分析、MAP、MERGE及有界翻译/验证 |

“Qwen写一条”指全部20条经历写一份skill；“Qwen写20条”指每条经历独立写一份skill，再原文拼接，不再总结。六组在同一个环境实例中使用相同测试问题、模型与测试参数，各题重置上下文。

## 结构

```text
pipeline.py       六种条件、实例隔离、提取/测试/失败状态、六列表格
model.py          同一模型调用入口、实际token预检、第一份原始响应、无重试
trace2skill.py    固定上游算法桥接；所有环境统一调用分析报告解析入口
analysis_reports.py 共享的失败报告格式兼容，保留原文和独立解析审计
adapters.py       MailAdapter / PR01Adapter，环境自己的数据、prompt、会话和评分
puzzle_adapter.py Puzzle十二实例，10成功/10耗尽，单步预测与实际转移分组
audit.py          从第一份原始模型输出重放每一题、精确校验上下文与skill字节
configs/         邮件与PR01配置示例
```

公共生命周期：冻结数据和prompt → 固定请求CPU预检 → 逐组准备参考信息或提取skill → 冻结完整输出 → 逐题独立执行 → 原始响应重放 → 生成统一六列表格及统计。

所有环境（Mail、PR01、Puzzle、BR01及未来adapter）默认经过共享解析入口，策略版本为 `shared_analysis_error_grouped_v1`，无需adapter单独启用。成功报告保持上游原解析结果；失败报告的标准编号格式保持原结果，复数分组标题下完整、有序的字段（含 `## Title: value`）可按条目提取。缺字段、重复字段、混合编号/分组格式、嵌套代码示例或无法分清归属时整份报告仍失败。每份原始分析 `.md` 保持模型原文，另存 `.parse.json`；兼容解析时另存 `.normalized.md`，记录原文/规范结构哈希及字段保留检查。策略文件在分析开始前保存，所以提取失败也有版本记录。这不修正模型归纳的规则。

邮件默认使用 `mail_priority_english_v3_format`，Puzzle 使用 `english_transition_v3_format`。旧版提示词保存在原工作区和冻结部署中，不随本次提交收录。PR01 的可选配置及历史实验仍保留各自语义；旧服务器冻结部署与历史实验不会随当前源码修改切换。

环境差异有明确接口，不放进公共循环：

| 接口 | 邮件 | PR01 |
|---|---|---|
| 当前配置的实例/测试 | 12实例，每个30题 | 1实例，12题 |
| 训练 | 每实例20条正确标签记录 | 20条，12成功/8失败 |
| 单题交互 | 完整邮件，一轮提交 | 材料核验与报告，最多12次调用 |
| 模型动作格式 | thought + action/name/arguments | tool + arguments |
| 测试反馈 | record_only确认，不显示正确标签 | 不显示reward、适用数量、适用集合或终局正确性 |
| 主成绩 | P0–P3分类是否正确 | 现有评分器的完整任务成功 |
| 过程诊断 | 无 | 必要核验完成率，另报满过程分题数 |
| Trace2Skill | SuccessParallelSkillEvolver | CombinedParallelSkillEvolver |

邮件的正确标签来自已批准的gold-labeled训练数据契约，不能从record_only确认推出。PR01材料缺陷与适用性独立，重复0分不代表不适用。原数据与旧实验语义保持不变。

## 使用

本地CPU准备，不调用模型、不访问GPU服务：

```powershell
python -B -m skill_experiments prepare --config skill_experiments/configs/pr01.json --out output/fresh_pr01_prepare
python -B -m skill_experiments prepare --config skill_experiments/configs/mail.json --out output/fresh_mail_prepare
python -B -m skill_experiments prepare --config skill_experiments/configs/puzzle.json --out output/fresh_puzzle_prepare
```

使用实际Qwen3-4B tokenizer计算输入长度。每一项固定输入和输出预算之和必须符合配置中的上下文上限，任何超限都在发送前停止。真正生成skill后、Trace2Skill演化请求和多轮执行历史仍逐次重新检查，绝不裁剪或偷偷总结。

运行前复制配置，填写服务器上的绝对data/tokenizer/upstream/out路径，并显式配置现有服务。例如：

```json
{
  "endpoints": {
    "test": {"base_url": "http://127.0.0.1:18006/v1", "gpu_index": 6, "gpu_uuid": "填实际UUID"},
    "extraction": {"base_url": "http://127.0.0.1:18006/v1", "gpu_index": 6, "gpu_uuid": "填实际UUID"}
  }
}
```

示例配置默认端点为空，因此不能意外启动实际推理。可以对提取和测试指定不同服务；pipeline不会启动、停止或替换服务，也不会自动占用新GPU。它验证服务ready、物理GPU及UUID、上下文/输出上限，并校验每次响应的runtime。GPU使用应在调用run前按当前实验的授权和可用性安排。

```bash
python -B -m skill_experiments run --config /absolute/config.json
python -B -m skill_experiments run --config /absolute/config.json --instances M01 M02 --conditions direct qwen_one
python -B -m skill_experiments audit --config /absolute/config.json
```

prepare和run都要求全新的out目录；prepare目录不能直接作为run目录。run会在自己的新目录再次准备。这个版本不自动续跑、不导入历史分数，也不重新发送已开始但状态不确定的请求。

Trace2Skill要求干净、固定提交`3d0b52a140f002a512930252b613c49048f7d5ac`。继承上游分析解析器和成功/混合演化类，20条分析→20个MAP→4→1，保留translation、verification以及create/reference操作。每个实际内部模型请求同样记录和计数。若上游MAP/MERGE仅生成部分结果，拒绝用部分skill测试。

## 失败及统计

- 第一次提取输出截断、thinking未闭合或最终skill为空：保存输出，跳过该条件/实例测试。20份skill中任何一份不完整都不能用剩余19份代替。
- HTTP错误或不确定调用：保存FATAL并停止，不自动重发。
- 超出上下文：发送前停止，不裁剪skill、轨迹或历史。
- 测试输出格式错误或没有正确提交：由环境按自身协议计入失败；PR01非法调用仍占预算，邮件只有一次输出。
- 抽取失败的实例不进入已测试准确率分母；AGGREGATE另报planned、skipped_tests和extraction_failed_instances，不能只展示排除后的分数。
- PR01最终成功和过程完成率分开汇报，继续使用现有评分器，不借此次pipeline重构改变任务定义。

```text
out/
  manifest.json / PREFLIGHT.json
  provenance/                     数据、prompt及公共pipeline源码快照
  prepared/                       所有固定的模型消息
  calls/000001/...                 每次请求、第一份原始响应、thinking、final、状态
  conditions/<condition>/instances/<instance>/
    SKILL.md / FROZEN.json         完整最终skill字节及哈希
    individual_skills/             qwen_twenty的20份独立原文
    trace2skill/                   上游分析、演化、完整skill目录与bundle
    cases/<id>/STEPS.json / RESULT.json
    METRICS.json
  RESULTS.json / AGGREGATE.json / SUMMARY.md
  CALL_LEDGER.json / AUDIT.json / COMPLETE.json
```

生成的references等文本逐字进入测试上下文，不只读取SKILL.md；生成脚本只作为文本，不执行。运行期间校验prompt源哈希，重放审计要求匹配的源码和prompt；历史版本请从相应冻结快照审计。

## 已完成的验证范围

本实现是新增公共入口，没有切换任何既有邮件/PR01驱动或重跑历史实验。普通离线测试让两种实际数据走完六条件；真实固定上游源码的无网络模型桩测试额外执行20分析、20MAP、5MERGE、translation、references创建和完整目录加载。这些都是代码验证，不是模型成绩。真实GPU推理仅由明确调用run启动。
## Trace2Skill reference and evidence repair (2026-11-09)

The clean pinned upstream checkout remains unchanged. The shared adaptation
preserves complete model patches, resolves Markdown links with markdown-it-py
(available in the cll environment), and validates the staged file graph. Missing
targets and unlinked new Markdown files are reported to the existing verification
loop with their original file bodies retained. Invalid drafts are never frozen.
Root-relative guessing by basename is not performed. Reference-style links,
anchors, nested document paths and URI-escaped names share the same resolver.

MAP, MERGE and verification user-message builders are inherited without an
override from the pinned Trace2Skill implementation. Evolution receives only the
original parsed analysis items and upstream skill/patch inputs. No additional
raw trajectories, layout records or semantic rule validator are added. The
earlier evidence-input enhancement was removed on 2026-11-09 at the user's
direction; it is not retained as an optional mode.

As of 2026-11-10, shared-pipeline skill generation defaults to 16384 output
tokens in every environment: all-trajectory induction, each individual skill,
and Trace2Skill analysis, MAP, MERGE, translation and verification. This output
budget includes native thinking and the final answer. Optional `analysis_tokens`
and `verification_tokens` fall back to `extraction_tokens`; explicit overrides
remain supported for matching historical configurations. The context window
remains 32768 and tests remain 4096. Service-cap checks, fixed analysis preflight,
request recording and replay auditing use the same phase budget selection.
Old results require their matching frozen source; do not replay or resume them
using this changed implementation. Existing running deployment copies are not
modified by edits to the main repository.
