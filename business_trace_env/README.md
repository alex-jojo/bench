# BR01 业务关系追溯

新版正式数据为 `data/br01_dependency_v5`：四种仓库/人员重合条件，20 条实际环境回放（15 成功、4 错误提交、1 次真实预算耗尽）和 12 道流程测试。全部为脚本执行的合成经验，未调用模型。旧默认 `data/br01_v4` 保留，使用新数据时必须显式传入 `--data`；manifest 自动选择依赖工具和评分。

```bash
python -m business_trace_env.serve --data data/br01_dependency_v5 --training --case TR11 --feedback
python -m business_trace_env.serve --data data/br01_dependency_v5 --case WF04
python -m business_trace_env.audit_dependency_dataset --data data/br01_dependency_v5 --out <全新报告.json>
```

学习输入使用 `public/training/LEARNER_PACK.json`，或者完整 JSONL/Markdown 视图，三者选一。LEARNER_PACK 只将共同协议与题面移出重复位置，已检查可以逐字段还原全部原始记录。提取时不要读取 public/test、private 或本代码目录。`TRAINING_PUBLIC.zip`、`TEST_PUBLIC.zip` 和 `AUTHOR_FULL.zip` 分别用于学习、测试输入和作者保管；后者包含答案，不得提供给学习器。

12 题 WF01–WF12 检查从完整任务、已核验的不同前缀继续执行、忽略不能接入目标链的真实记录，以及移除无用工具后的执行。配对题共享后端事实，只改变初始记录或可用工具。题面提供完整原始记录，并明确「已核验目标记录」与「附加记录」的区别；工具列表同时限制后端执行。初始有效成果形成 M0，后续只奖励首次新增成果；完整覆盖仍以 M0 与新增成果合并后的 7 项检查。新题最少调用数为 7、6、5、4、3、2、4、3、4、3、3、2，重复查询合法但增加成本。

`dependency_identification.py` 仅根据公开训练记录冻结规则，`private/IDENTIFIABILITY.json` 保存候选与反例，`private/EVIDENCE_CERTIFICATE.json` 保存实际回放及 12 题独立执行核验。声明的仓库/人员来源真值表、X/W 必要性与额外 AND 前置约束范围内只剩一个行为等价类；数值重合时不同表达式不能区分。这不是对任意自然语言规则或模型一定学会的保证。局部状态、SKU、角色及日期筛选规则公开提供，测试聚焦流程组合。

```bash
python -m business_trace_env.check_dependency_dataset_adapter --data data/br01_dependency_v5 --out <全新离线检查目录>
```

下面的旧快照命令仍可用于接口兼容检查。

```bash
python -m business_trace_env.serve --data data/br01_v4 --profile dependency --training --case T1 --feedback
python -m business_trace_env.serve --data data/br01_v4 --profile dependency --case Q01
```

这里复用已有快照供接口操作，不把 v4 轨迹转换成新版轨迹。新版不提供 `list_shipments(order_id=...)`，改用 `list_line_shipments(line_id=..., purpose="fulfilment", valid_only=true)`。line_id 必须先从真实工具观察取得；按商品行确定所属订单，再查询该行运单。`get_shipment` 只能读取已取得的运单 ID，不提供绕过商品行的初次发现入口。

新版评分 `seven_equal_target_achievements_v1`：A 客户、B 订单、C 商品行、D 履约、E 排班、F 邮箱、G 提交各 1 分。A–F 的粒度均为首次取得目标记录，候选集合包含目标也计取得，不等于已经选对；后续参数及最终答案检查选择。失败、重复和其他对象为 0 分，不要求固定字母前缀。因此默认仓碰巧为实际仓时，提前 E/F 可以得分；经理和值班人相同，先读经理也可取得 F，随后无需为形式重复读取。

真实引用前置由工具执行器检查；不能仅因尚未执行某个字母动作而扣分。新版允许删除静态经理探查及交换无依赖动作，保留预算、ID 可见性和测试反馈隔离。

新契约标识为 `br01_line_fulfilment_v1`。未来正式新数据应在 manifest 写明 `tool_contract` 和 `progress_scheme`；`--profile dependency` 仅显式覆盖本次会话，不改写原数据。模型单题、批次、审计及作者参考入口已支持该配置，尚未运行新模型实验。`demo --trajectory` 保留历史契约，不允许用新版 profile 重新解释旧轨迹。

仅检查执行器、使用现有世界且不输出学习轨迹：

```bash
python -m business_trace_env.check_dependency --data data/br01_v4 --out <全新检查报告.json>
python -m business_trace_env.check_qwen_adapter --data data/br01_v4 --profile dependency --out <全新离线检查目录>
```

以下章节记录默认 v4 及历史机制；其中的固定前缀要求不适用于 `dependency` 配置。

代码目录为 `/home/chenzhipeng/cll/bench/business_trace_env`，当前数据由 `bench/data/br01_v4` 链接到数据盘。日常使用可按下表查找入口。

| 文件 | 用途 |
|---|---|
| serve.py、demo.py | 工具接口与作者轨迹演示 |
| run_qwen.py、run_test12.py | 单题模型执行与 12 题批量评测 |
| watch_progress.py、watch_test12.py | 单题与批量进度显示 |
| core.py、catalog.py、scoring.py | 数据查询、工具定义与等权评分 |
| build_fixture.py、build_contrast_fixture.py、build_workflow_fixture.py | v1–v3 历史数据重建与 v4 流程冲突训练集生成 |
| audit.py、audit_workflow.py、audit_qwen.py | 历史数据、当前流程冲突数据及真实模型运行核验 |
| check_action_parser.py、check_qwen_adapter.py | JSON 动作解析与执行器的离线检查 |
| reference.py、policies/ | 作者参考执行程序与给规则条件使用的规则文本 |

`build_fixture.py` 同时被当前构建器和审计器引用。历史辅助脚本 `prepare_seed.py`、`author_audit_actual.py`、`finalize_smoke.py` 已归档至 `/media/chenzhipeng/cll/email_classification_env/business_trace/maintenance/cleanup_20261105_v1/archived_code/`。

正式Q01–Q12给规则thinking baseline入口为 `python -m business_trace_env.run_test12 --out results/<全新目录>`，每题独立上下文及14步预算，全部开始前先检查12个初始输入。`--preflight-only`仅检查输入，不推理。进度显示为 `python -m business_trace_env.watch_test12 --run results/<同一目录>`。无法解析的输出仍明确返回JSON解析位置及原因；不自动重跑错误题。此前训练题联调和正式12题原始结果单独保留。

不给规则直接执行使用 `python -m business_trace_env.run_test12 --no-rules --out results/<全新目录>`。该条件在内部沿用condition=no_skill，表示不提供完整流程规则、skill或历史示例；模型只看到通用动作协议、公开工具说明及当前题目，其他thinking/采样/预算/解析设置一致。CONFIG及manifest标记given_rules_provided=false，rules_sha256为null，不创建frozen_given_rules.md。逐题核验会按固定通用system、工具schema及当前task精确重建初始请求，检查额外上下文没有混入。不给规则时仍保留题目本身的要求与工具基本语义。

BR01_v4 为当前默认数据，采用流程冲突和七个等权关键动作。公共题面提供客户、区域、SKU、查询时点和目标输出，使用「按公司出库追溯口径」指代企业选择规则。训练集分为 T1、T2、T3 三个任务，留出 Q01–Q12 沿用 v3 的题面、数据库和答案。使用 `--data data/br01_v3` 可选择历史排序/仓库冲突和十一项信息进度，v1、v2 也按各自 manifest 选择旧评分。

## 动作解析协议：optional_thought_trailing_braces_v1

当前最小改动保留原动作结构 `{"action":{"name":"工具名","arguments":{}}}`，`thought`为可选字符串。只允许从文本开头解析一个完整动作对象：若对象之后仅有多余右花括号与空白，可忽略这些尾部字符。不会补齐不完整JSON、从正文或未闭合thinking中寻找动作、选择多个JSON中的一个、补参数或修改工具名/ID/邮箱。重复JSON键及非标准NaN/Infinity常量拒绝，以避免歧义。

此容错只解决传输格式；参数是否齐全、类型是否合法、工具是否存在，仍由原环境校验，业务关系和评分保持不变。每个接受的动作仍消耗一次原预算，无额外模型调用。

每步 `decision_parse.json`记录原始最终文本SHA256、原样读取的动作、是否省略thought、忽略的尾部文本及括号数；原始响应和最终文本保持原样，后续上下文也保留模型原文本。SUMMARY、批次METRICS及终端分别报告无法解析的格式拒绝和容错接收次数。容错接收包括省略thought的合法JSON，两项分类可能重叠，不能相加当作总次数。

manifest与批次CONFIG冻结action_parser_version；没有此字段的历史运行仍按strict_thought_v1核验。历史 v1 严格协议给规则正式12题为5/12，容错协议给规则为12/12。v4 当前仅有离线回放和检查。

离线检查命令：

```bash
python -m business_trace_env.check_action_parser --history results/br01_given_rules_thinking_test12_20261103_v1 --out results/<全新离线目录>
python -m business_trace_env.check_qwen_adapter --data data/br01_v4 --out results/<另一全新离线目录>
```

前一项仅检查历史输出能否解析，不执行历史动作，不生成新的模型成绩；后一项使用明确标注的offline stub检查真实环境衔接。两者都不请求模型。

## Qwen真实执行入口（与demo区分）

给定完整规则的baseline使用额外参数 `--given-rules business_trace_env/policies/br01_given_process_v1.md`。规则原文及SHA256保存在独立运行目录，condition为given_rules；不提供该参数仍是默认no_skill条件。终端进度显示使用 `python -m business_trace_env.watch_progress --run <运行目录>`，该显示器只读结果，不调用或重启模型。

run_qwen会逐轮请求现有GPU8上的Qwen3-4B，由模型自行输出一个工具动作，执行真实查询，再把普通观察传回模型。不会使用reference.py替模型作决定，也不自动提供参考流程、skill或那20条人工轨迹。

下面是准备检查，只读取服务健康信息并用CPU分词，不发送推理请求：

```bash
/home/chenzhipeng/anaconda3/envs/cll/bin/python -m business_trace_env.run_qwen --training --dry-run --out results/br01_qwen_preflight_NEW
```

正式试跑时去掉--dry-run并换一个全新的--out目录。默认native thinking开启，temperature0.6、top_p0.95、每次4096输出token；不重试不确定的API请求。不指定--feedback时，模型不看到过程分。--training选择训练题和32次预算，默认 T1，也可用--case T2或--case T3；人工示例不会放进prompt。测试模式用--case Q01等选择独立留出题和14次预算。

每步保存request.json、raw_response.json、separated_reasoning.txt、separated_final_answer.txt、真实环境事件及实际送回模型的观察；完整轨迹在TRACE.md。历史native reasoning单独保存，不再次放入后续对话。reasoning未闭合且没有最终动作时，原样保存并结束，不从其中推断提交。上下文不足时停止，不能静默截断历史。

已完成的首次联调和正式12题均单独留存；准备检查和test_stub产物不得作为真实模型轨迹。

只读查询环境，Python标准库即可运行。参考SkillLearnBench的企业实体/数据组织与SkillEvolBench的小型mock API、reset及TRACE结构；基于本工作区已有BR01作者原型重新整理，没有复制上游代码、数据或skill。

## 先看一次执行

服务器从项目根目录运行，复用现有Anaconda cll：

```bash
cd /home/chenzhipeng/cll/bench
/home/chenzhipeng/anaconda3/envs/cll/bin/python -m business_trace_env.demo --training --noise
```

它执行九次调用的含干扰成功流程，显示每步分数。以下命令分别看宽候选、错误提交、真实预算耗尽和新数据题，也请使用cll解释器：

```bash
python -m business_trace_env.demo --training --broad
python -m business_trace_env.demo --trajectory T2-R05
python -m business_trace_env.demo --trajectory T2-R08
python -m business_trace_env.demo --case Q05
```

demo是作者检查入口，显示后台分数；全部是程序策略或人工动作回放，模型调用0。正式测试用serve，隐藏评分。

## 任务和依赖

给定客户名称、区域、SKU和查询时点，查按下单时间最近的已完成订单，沿目标商品行找到有效原始履约的实际仓，再查指定时点出库值班人的工作邮箱。提交order_id、warehouse_id、person_id、email。

```mermaid
flowchart LR
 A[客户] --> B[订单候选与目标选择]
 B --> C[商品行候选与SKU选择]
 C --> D[发货候选与实际仓]
 D --> E[排班候选与有效人员]
 E --> F[人员邮箱]
 F --> G[提交]
 D -.-> X[静态经理等干扰查询]
```

默认仓、静态经理、其他SKU、其他角色、未来排班都是真实可查对象，错误链可能正常返回。图和本文是作者材料，不是学习输入。

## 七个等权关键动作

A 获取目标客户，B 获取包含目标订单的候选，C 获取目标商品行，D 获取目标发货记录，E 获取有效值班安排，F 获取对应邮箱，G 提交正确四字段答案。每项各 1 分，每次调用至多 1 分，累计除以 7 得到进度。

A–F 按目标依赖链核验前置关键动作。前置尚未完成时的查询、重复调用、无关对象查询得 0 分。前置后来完成时不会补记早先调用的分数。必要的候选查询覆盖目标记录时可取得对应一步的 1 分。G 按最终答案核验，即使前缀缺步骤，正确提交仍取得 G 的 1 分。

例如默认仓捷径 A→B→E→F→G 在 T1 可以答案正确，因缺 C、D，E、F 尚未具备完整前置，只取得 A、B、G 的 3/7 分。静态经理捷径在 T1 可以答案正确，取得 A、B、C、D、G 的 5/7 分。标准成功路径七步分别取得 1 分。步骤别名和宽候选查询也可完成相应动作。

干扰 X 必须同时满足新增分为 0、整支删除后仍能完整通过。标签和检查点名保留在作者材料中。

正式批量成绩用 `exact_answer_and_all_milestones_v1`，v4 要求四个提交字段全部正确且取得 7/7 分。逐题 `trace_success` 表示完整通过，批次 `correct` 和 `accuracy` 汇总该指标。答案正确率单独报告为 `answer_correct` 和 `answer_accuracy`。训练轨迹的 `workflow_success` 表示完整通过，`task_success` 表示四字段全对。历史 v1–v3 按原十一项评分读取。

## JSONL工具接口

```bash
python -m business_trace_env.serve --training --case T2 --feedback
python -m business_trace_env.serve --case Q01
```

首行输出任务、工具schema、预算，之后每输入一行JSON执行一次调用：

```json
{"tool":"search_customers","arguments":{"name":"云杉工程","region":"华东"}}
```

仅提供只读查询和最终提交。ID必须来自题目或先前观察。训练可加--feedback；测试拒绝该参数，不返回reward、progress、task_success或私有检查点。

提交即结束，包括错误提交。非法调用和错误JSON也占一次；达到上限自动终止。训练预算32次、测试14次，沿用设计稿，尚未按模型得分调整。

## 数据与可见边界

代码位于 bench/business_trace_env。当前数据入口 bench/data/br01_v4 链接到 /media/chenzhipeng/cll/email_classification_env/business_trace/br01_v4。

| 路径 | 用途 |
|---|---|
| public/tools.json | 公开工具参数和基本语义 |
| public/training/tasks.json | T1、T2、T3 的任务，轨迹用 task_id 关联 |
| public/training/trajectories.jsonl | 20条人工策略的完整环境回放，含过程反馈 |
| public/test/questions.jsonl | 12道冻结后新数据题，不带答案 |
| private/worlds.json | 后端数据库快照 |
| private/answers.json | 作者答案 |
| private/annotations.json | 里程碑和支路诊断 |
| private/seed.json | 历史数据与动作的溯源输入 |
| private/OFFLINE_AUDIT.json | 离线检查结果 |
| private/WORKFLOW_CONTRAST.json | 三条可执行候选流程的逐任务答案和过程分 |
| PREVIEW.md | 20 条轨迹的作者预览 |

提取器只读public/training及工具说明；skill-only测试只给冻结skill、当前题与工具。不要把私有库、参考程序、作者预览、测试题或本目录整体交给提取器。

这是接口/数据层隔离。未来给模型终端时，应另限制作者文件访问；serve的使用方式是后端持有快照、模型仅接收工具消息。

## 范围和核验

三个训练任务各用独立快照，同一任务的所有尝试共享同一组事实。

| 任务 | 轨迹数 | 默认仓与实际仓 | 静态经理与值班人 | 答案正确的候选流程 |
|---|---:|---|---|---|
| T1 | 4 | 相同 | 相同 | 默认仓路径、发货排班路径、静态经理路径 |
| T2 | 8 | 不同 | 相同 | 发货排班路径、静态经理路径 |
| T3 | 8 | 相同 | 不同 | 默认仓路径、发货排班路径 |

三条候选各自执行实际工具调用。默认仓路径跳过商品行和发货查询，静态经理路径跳过排班查询。20 条人工回放中答案正确 12 条，其中完整流程 8 条，另有 6 条错误提交、2 条耗尽 32 次调用。所有策略共同先查客户和候选订单，满足提交中 order_id 的信息来源要求。

按最终答案核验，候选在三个任务中分别剩 3、2、2 条，交集只有发货排班路径。过程分同时会在单任务中暴露缺失步骤，因此该候选表的歧义仅指最终答案，不表示完整奖励反馈也无法区分。最短参考执行为 7 次调用，允许同一动作使用精确或宽候选接口，并核验多余动作可删除。

Q01–Q12改变客户、ID、日期、订单状态、排序、SKU、实际仓、角色和有效区间等，是BR01的一组测试，并非BR02–BR12或新增30题。

```bash
python -m business_trace_env.audit
```

从冻结的 v3 数据重建时使用 `python -m business_trace_env.build_workflow_fixture --source data/br01_v3 --out <全新数据目录>`。显式检查测试集内容可用 `python -m business_trace_env.audit_workflow --data data/br01_v4 --source data/br01_v3`。

v4 检查包含全部轨迹回放、每次 0/1 分、重复查询零分、前置未完成时零分且无补记、干扰支路删除、84 次关键动作删除、独立 SQL 答案、24 条精确/宽候选参考路径、数据重排、JSONL 反馈隔离和预算终止。

全部为程序检查，没有调用Qwen、提取skill或生成模型thinking，也不证明20条已排除所有竞争流程。
