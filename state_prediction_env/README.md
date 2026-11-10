# Puzzle 状态预测环境

早期单实例 P01 与 P01–P12 套件共用参数化转移、数据读取、单次提交和整盘评分。环境核心只依赖 Python 3.10+ 标准库，不调用模型。实例的布局、规则和学习目标保存在配置中，不为每个实例复制一套代码。

当前推荐数据是 P01–P12 repaired v4，服务器稳定入口为
`/home/chenzhipeng/cll/bench/data/puzzle12_repaired_v4`。
该入口链接到 `/media/chenzhipeng/cll/email_classification_env/state_prediction/puzzle12_repaired_v4`，
其中 96 个数据文件逐字节复制自已核验的冻结版本，不依赖某次实验安装目录。

## 公共代码

- `core.py`：唯一的参数化转移实现。规则由点击格更新、邻格范围、四位真值表和边界处理组成；同时提供 A–I 字符串和整数状态接口。
- `instances.py`：读取并校验实例配置，提供作者侧 `PuzzleInstance.predict()`。
- `configs/P01.json`—`P12.json`：冻结 repaired v4 的十二份作者配置，内容与原数据中的 author_config.json 一致。
- `configs/legacy_P01.json`：早期单实例配置，与套件 P01 分开保存。
- `dataset.py`：解析单实例或套件路径；公开题面和作者文件由不同方法读取。
- `session.py`：公开答题接口、严格 JSON 校验、一次提交后结束。该模块不读取规则或标准答案。
- `scoring.py`：整盘正确率、逐格诊断、分组统计和作者侧终局评分。
- `adapter.py`：各实例共用的环境接入接口；技能提取方法不放在环境内核中。
- `puzzle_prompts.py`：原有学习记录与题目的提示词组织。
- `serve.py`、`evaluate.py`：原命令与导入名称的兼容入口。
- `mechanism.py`：早期 P01 的常量、候选规则和诊断兼容接口，转移计算委托给 `core.py`。

## P01 的两个版本

早期 P01 的布局是 `g2 g3 g1 / g2 g1 g3 / g3 g2 g1`。十二实例套件的 P01 使用另一份布局和学习目标。它们同名，但不是同一份实例数据。

作者侧显式选择：

```python
from state_prediction_env.instances import PuzzleInstance

legacy = PuzzleInstance.load('legacy_P01')
current = PuzzleInstance.load('P01')
other = PuzzleInstance.load('P02')
after = other.predict('000000000', 'A')
assert legacy.configuration_id == 'legacy_P01'
assert current.configuration_id == 'P01'
```

对实际数据应使用 `PuzzleInstance.from_data(data, instance='P02')`，它从所选数据读取作者配置并核对公开布局。早期数据仅在规则文本和旧配置匹配时才使用 legacy 配置，不根据 P01 名称直接套用套件规则。作者配置与实现代码不应进入隐藏规则答题上下文。

`mechanism.py` 的旧 `advance()` 与 `build*.py` 始终保留早期 P01 的语义；
构建器的 `--help` 明确标记 LEGACY。它们不会重建或更新十二实例数据。
旧 `serve`、`evaluate` 和 `PredictionSession.load()` 的无 `--data` 兼容调用，
默认读取仓库 `data/p01_state_prediction_v1`，路径从包位置解析，与当前工作目录无关。
十二实例入口要求显式选择数据与实例，避免按 P01 名称猜测版本。

## 十二实例如何扩充

十二实例来自四类邻格更新方式与三类空间范围组合：

- P01–P03：点击格前态为 1 时翻转邻格。
- P04–P06：每次点击都翻转邻格。
- P07–P09：将邻格写为固定 0 或固定 1。
- P10–P12：将邻格写为点击格原值或其取反。

每类分别使用右／左、右／下、右＋下／左＋上三种范围组合。复合范围指两个相邻格，不是对角格。符号布局、符号对应的规则角色及学习目标也按实例配置。

当前 repaired v4 数据共 240 条学习轨迹与 144 道测试：每实例 20 条轨迹（10 次成功、10 次真实耗尽预算失败），以及 12 道单步预测题。旧 P01 数据和历史结果保持原样；共享接口不把实例数、轨迹数或题目数硬编码为 12、20、12。

## 统一运行入口

从仓库根目录执行，`--data` 指向现有数据，不要求复制或移动它：

```bash
python -m state_prediction_env --data data/puzzle12_repaired_v4 instances
python -m state_prediction_env --data data/puzzle12_repaired_v4 --instance P02 --case T01 show
python -m state_prediction_env --data data/puzzle12_repaired_v4 --instance P02 --case T01 serve
```

第一行输出完整公开题面；随后输入一行预测：

```json
{"next_state":"000000000","reason":"可选解释"}
```

上例仅说明格式，不代表 T01 答案。每题只允许一次提交；非法格式也结束本题。接口只返回是否记录和是否结束，不返回答案或对错。没有目标棋盘或点击探索接口。

`--data` 可指向套件的 data 目录、包含 data 的打包目录，或单个实例目录。套件必须显式选实例。早期单实例直接使用其数据目录即可：

```bash
python -m state_prediction_env --data data/p01_state_prediction_v1 --case T01 serve
```

原命令也保留：

```bash
python -m state_prediction_env.serve --data data/puzzle12_repaired_v4 --instance P02 --case T01
python -m state_prediction_env.evaluate --data data/puzzle12_repaired_v4 --instance P02 --predictions predictions.jsonl
```

## Python 接口与评分

```python
from state_prediction_env.session import PredictionSession
from state_prediction_env.scoring import score

session = PredictionSession.load(data, 'T01', instance='P02')
initial = session.initial()
reply = session.submit_text('{"next_state":"000000000"}')
report = score(data, predictions, instance='P02')  # 作者侧，含标准答案
```

预测 JSONL 每行包含 `id` 和九位字符串 `next_state`，可附字符串 `reason`。整盘全部正确才算答对；缺失和格式错误计错；重复或未知题号报错。逐格正确率仅作诊断。原 `from state_prediction_env.evaluate import score` 继续可用。

接入其他执行控制器可使用 `adapter.PuzzleAdapter`。它统一提供实例发现、学习轨迹、题目、会话和给规则条件；`PuzzleEpisode.grade()` 只允许在提交结束后调用，并在作者端读取答案。它不包含 Qwen 请求、Trace2Skill 演化或 GPU 管理。

## 离线验证与兼容范围

```bash
python -B -m unittest state_prediction_env.tests.test_shared_environment -v
```

测试夹具标为 OFFLINE_ONLY，不是模型轨迹或成绩。可设置 `PUZZLE_ENV_TEST_TMPDIR` 指向可写临时目录。服务器测试临时文件应放在 media 存储。

本次整理验证新旧转移、冻结轨迹、题目答案、提示词与评分的等价性，不重新生成数据、不抽取 skill、不调用模型、不修改已有部署。历史实验继续使用各自冻结的源码和数据，不能用新版代码重新解释旧成绩。

旧 `build*.py` 仍是早期 P01 的数据构建脚本；十二实例原始设计、轨迹构建和 repaired v4 修订脚本属于作者侧工作流，本次没有重新执行或搬入模型运行接口。后续同类扩展可新增配置并复用内核；当前公开状态格式仍固定为 3×3、两色和九位字符串，改变棋盘大小需同步调整协议与评分。

原 P01 部署与实验命令保存在 `README_LEGACY.md`。

## 实验配置路径

`skill_experiments/configs/puzzle.json` 使用上述稳定十二实例数据、仓库的 `results/`
输出位置和服务器已有 tokenizer。相对路径均由配置文件所在目录解析。
生成参数、提示词目录、六种条件和实例列表保持原设置。
配置更新不会启动实验，也不会修改历史部署使用的冻结配置。
以后启动新实验必须选一个尚不存在的输出目录；CPU 预检使用 `prepare`，
只有显式执行 `run` 才发送模型请求。
