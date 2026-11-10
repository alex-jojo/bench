# 流程依赖冲突环境

这是 bench 仓库中的 W01–W12 环境源码及可复用实验运行器。

- `core.py`：动作接口、工件状态、正向 AND 前置、不可逆报废、公开反馈、提交验收及评分。与已验证的 20261110_v2 后端逐字节一致，仅文件名改为 core.py。
- `configs/W01.json` 至 `W12.json`：12 套固定工艺配置，含加工前置和产品验收条件。每组配对的验收条件相同；12 套加工依赖（含间接依赖）均不同。
- `instances.py`：按实例加载配置并检查依赖合法性。
- `adapter.py`：连接外部训练／测试数据，创建独立执行任务。需要显式指定数据目录，且会拒绝与当前机制不同的数据；没有模型调用。
- `tests/test_environment.py`：不同依赖的实际行为、评分、反馈隐藏和数据版本保护检查。
- `runner.py`：五组实验、归纳与执行隔离、逐步记录、统计和离线重放审计。
- `trace2skill.py`、`prompts/trace2skill_v1/`：复用公共 Trace2Skill 提取器与固定上游 Combined 演化器，适配公开轨迹字段和任务词汇。
- `cli.py`、`__main__.py`：配置校验、数据版本和 tokenizer 预检、冻结输入、启动及归档入口。
- `runtime_guard.py`：核对已有本地服务的进程、源码、物理 GPU 与显存；串行派发且不重试生成。
- `configs/run.example.json`：外部数据、输出目录、模型、服务地址和 GPU 的配置模板。
- `tests/test_runner.py`：自造小数据的四组实验、失败保存、超长跳过、防覆盖和记录篡改检查，无模型调用。
- `tests/test_trace2skill.py`：十二实例分析入口、真实固定上游的离线模型桩、成功／失败分流、完整引用文件、预算与失败审计检查。

关键修正：W11 的 G 只需要 F；W12 的 G 需要 B、F，但不需要先装配 E。两者目标 V 都只验收 G。
其余操作：A 主体预处理、B 主体成形、C 连接件激活、D 连接件塑形、E 装配、F 校准、G 调试、H 包装。

直接使用环境不需要训练数据或 GPU：

```python
from workflow_dependency_env import Episode, load_mechanism, make_task, command
import json

config = load_mechanism("W12")
task = make_task("W12", "example", list("CDF"), "local:G", "manual")
episode = Episode(config, task)
for node in "ABGS":
    result = episode.step(json.dumps(command(node, task["work_order_id"], "local:G")))
    feedback = result["observation"]
print(episode.grade())
```

向模型提供 `episode.messages()` 和每步 `result["observation"]`。配置、完整 result 的作者诊断和 grade 只供环境后端／评估器使用；执行时不公开依赖答案或实时数值评分。
未知前置缺失或重复加工都会使唯一工件报废；独立合法顺序同样有效；每题重新初始化。

运行检查：

```bash
python -B -m unittest discover -s workflow_dependency_env/tests -v
```

基础环境和四组运行器测试使用 Python 标准库。Trace2Skill 的实际运行及真实上游离线测试还需要 `skill_experiments/requirements-trace-adapter.txt` 所列依赖和干净的固定版本 `Trace2Skill` 子模块。实际运行复用 bench 的公共模型记录、tokenizer 和 Trace2Skill 提取器，另需现有 transformers tokenizer 和本地模型服务。运行器没有复制公共提取算法或旧部署代码。
训练／测试轨迹、模型、日志和实验结果继续存放在外部目录，不属于此源码包。
服务器上旧 `workshop_suite12_gpu6_20261109_v1` 实验仍使用冻结旧规则，与本包新 W12 分开统计；本包没有改变该运行。

## 复用运行器

在 bench 根目录执行。先把配置模板复制到源码目录之外的实验控制目录，填写实际路径、端口、物理 GPU UUID 和正在使用的服务源码路径；示例中的占位路径不能直接运行。相对路径以配置文件所在目录为基准。`test` 和 `extraction` 可以配置到同一已有服务，也可以分别指定。

外部数据目录需要 `public/INDEX.json`、`public/TRAINING_SHARED.json`、`public/instances/Wxx/{TRAINING20.jsonl,TRAINING_CONTRACT.json}`、`evaluation/Wxx/QUESTIONS_12.json` 及 `private/Wxx/{MECHANISM.json,TEST_TASKS.json}`。每实例训练记录为 20 条（10 成功、10 失败）；可选 `ANSWER_KEY.json` 仅用于结果分类统计，不进入提示或决定动作。预检会逐实例核对当前机制，旧 W12 数据会被拒绝。题目和实例数量从实际选中数据计算。

```bash
python -B -m workflow_dependency_env preflight --config /path/to/run.json --receipt /path/to/preflight.json
python -B -m workflow_dependency_env run --config /path/to/run.json --receipt /path/to/preflight.json
python -B -m workflow_dependency_env audit --out /path/to/new-run-output
```

`preflight` 只读取数据、tokenizer、服务健康状态和 GPU 状态，生成校验凭据，不发送生成请求。`run` 必须显式执行，要求匹配且未变更的凭据；输出目录必须全新。每次请求前再次校验源码、数据、tokenizer 和服务身份，并检查完整当前上下文与输出预算。

五组按 `none` → `given_rules` → `qwen_one` → `qwen_twenty` → `trace2skill` 串行运行，也可在配置中选择子集。`qwen_one` 一次归纳全部 20 条记录；`qwen_twenty` 分别归纳后按记录顺序拼接 20 个完整原始 final，仅添加外部标题。默认两种归纳均为 16K 输出预算，执行为 4K，使用 native Thinking；每题重新开始执行历史。

`trace2skill` 按 `terminal.task_success` 将 10 成功、10 失败轨迹送入原版成功／失败分析，然后只把解析出的标准条目传入原版 `CombinedParallelSkillEvolver`。MAP、MERGE、translation、verification 的调度和用户消息由固定上游生成；不额外注入原始轨迹，不增加规则语义验证。最终 skill 主文件及所有引用文件原文进入测试上下文，环境反馈与评分沿用 `core.py`。

启用此组时配置必须指定 `upstream`。示例的分析、MAP／合并／翻译、verification 输出预算均为 16K；`analysis_tokens` 和 `verification_tokens` 可分别设置，省略时继承 `extraction_tokens`。`trace_max_calls` 是每实例提取总调用上限，默认 200。预检同时检查 20 条分析输入、上游版本及提示／公共桥接源码，服务输出上限必须覆盖各阶段最大预算；动态演化消息仍在每次派发前核对完整上下文。

当前服务器旧 `w01_suite12_four_gpu6_20261109_v1` 数据的 W01–W11 机制与当前源码一致，W12 仍是旧机制。完整十二实例的新实验需要匹配当前 W12 的独立数据，不能把旧 W12 机制文件替换成新配置后沿用原轨迹。

归纳不完整时保存首次响应并跳过对应实例的该组测试，不补抽或使用残缺 skill；完整 skill 超长时整组实例跳过，不截断。跳过数量单独报告，准确率分母只含实际执行题目。网络失败、运行中上下文超限或输入变化会保留现场并结束；相同输出目录不能重跑或续跑，以免重复请求。

输出含 `calls/` 下每次请求、首次原始响应、原生 reasoning、final 及状态，另有 `CALL_LEDGER.json`、逐题 `STEPS.json`／`RESULT.json`、`RESULTS.json`、`AGGREGATE.json` 和 `progress.json`。完成前使用当前环境重放全部已保存执行并检查提示和 skill，成功后生成 `AUDIT.json`、`evidence.zip` 及完成状态。独立 `audit` 无服务调用，需要原配置引用的数据与源码仍可读取且哈希一致。
