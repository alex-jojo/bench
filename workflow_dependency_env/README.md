# 流程依赖冲突环境

这是 bench 仓库中的 W01–W12 环境源码，不是运行快照或模型实验驱动。

- `core.py`：动作接口、工件状态、正向 AND 前置、不可逆报废、公开反馈、提交验收及评分。与已验证的 20261110_v2 后端逐字节一致，仅文件名改为 core.py。
- `configs/W01.json` 至 `W12.json`：12 套固定工艺配置，含加工前置和产品验收条件。每组配对的验收条件相同；12 套加工依赖（含间接依赖）均不同。
- `instances.py`：按实例加载配置并检查依赖合法性。
- `adapter.py`：连接外部训练／测试数据，创建独立执行任务。需要显式指定数据目录，且会拒绝与当前机制不同的数据；没有模型调用。
- `tests/test_environment.py`：不同依赖的实际行为、评分、反馈隐藏和数据版本保护检查。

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

使用 Python 标准库，不依赖旧项目代码、模型 API 或机器绝对路径。训练／测试轨迹、模型、日志和实验结果继续存放在外部数据目录，不属于此源码包。
服务器上旧 `workshop_suite12_gpu6_20261109_v1` 实验仍使用冻结旧规则，与本包新 W12 分开统计；本包没有改变该运行。
