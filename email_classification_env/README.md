# 邮件分类环境

M01 与其余实例共用一套规则解释器、会话、工具接口和评分器。实例之间的差异由已有的邮件、政策和答案文件提供，不通过实例编号硬编码。环境核心只依赖 Python 3.10+ 标准库，不调用模型。

## 代码入口

- `policy.py`：解释按顺序匹配的布尔 DNF 政策；具体公式由政策 JSON 传入。
- `dataset.py`：统一读取单邮件目录、单实例目录、多实例套件或测试集目录。
- `catalog.py`：工具参数定义；一步任务只提供 `submit_priority`。
- `session.py`：批量兼容会话与当前单邮件一步会话；各实例复用同一类。
- `scoring.py`：准确率、缺失预测、混淆矩阵及分类指标。
- `io_utils.py`：JSON 读写和旧运行器源码快照依赖清单。
- `__main__.py`：无模型的 JSONL 环境入口。
- `bench.py`：保留原导入名称与批量 CLI，转发到上述公共实现。
- `one_step_mail.py`、`react_qwen.py`：原模型运行器；环境类从 `session.py` 导入。
- `build_*.py`、`run_*.py`：历史数据构建与实验脚本，分别使用公共规则、会话和评分逻辑。

## 单实例和多实例共用

从仓库根目录执行：

```bash
python -m email_classification_env --data data/boolean12_v2 instances
python -m email_classification_env --data data/boolean12_v2 --instance M01 --case T01 show
python -m email_classification_env --data data/boolean12_v2 --instance M02 --case T01 serve --out results/mail_M02_T01_NEW
```

`serve` 首先输出完整邮件和工具定义。客户端输入一行：

```json
{"tool":"submit_priority","arguments":{"email_id":"T01","priority":"P2","reason":"客户端依据"}}
```

上例只演示格式，不代表 T01 的正确答案。每题独立、只允许一次调用，提交后结束；错误动作和非法输入也结束本题。反馈仅确认提交，不返回正确标签或对错。`--out` 可省略；指定时必须使用全新目录，保存实际调用与后台评分。环境进程不请求模型、不抽取技能。

已有单邮件目录也使用同一入口：

```bash
python -m email_classification_env --data data/single_email serve
```

Python 接口同样统一：

```python
from email_classification_env import OneStepEmailEnvironment

single = OneStepEmailEnvironment('data/single_email')
instance = OneStepEmailEnvironment('data/boolean12_v2', instance='M02', case='T01')
observation = instance.observation()
```

`MailDataset` 直接读取冻结数据，不复制题目，不创建逐题数据目录。套件包含多个实例时必须显式指定 `--instance`；实例包含多封邮件时，一步任务必须指定 `--case`。实例数和测试题数由数据决定，不固定为 12 和 30。

## 数据与政策

兼容两种已有格式：

- 单邮件／旧批量数据：`public/mailbox.json` 与 `designer/answer_key.json`。
- MX01–MX12 精简版使用 `instances/MXxx/test12/public/questions.jsonl` 与 `test12/author/answer_key.json`。
- 实例套件：`instances/Mxx/test30/public/questions.jsonl` 与 `test30/author/answer_key.json`；政策在该实例的 `author/policy.json`。

也可将 `--data` 直接指向实例目录或其 `test12`、`test30` 子目录。`show`、实例发现和公开邮件读取不访问作者答案。会话在后端读取标签用于离线评分，标签不会进入初始 Observation 或默认提交反馈。不能把整个源码与作者文件目录当作隔离后的模型输入。

当前混合邮件数据位于服务器 `storage/mail_mixed_core12_v1`。
每实例 12 题，四个优先级各至少 2 题。保留原邮件和题号。筛选优先覆盖规则实际被检查时的各组布尔赋值和多个规则同时成立时的判级顺序，其次覆盖单变量翻转导致的判级变化。
`author/CORE_SELECTION.json` 记录选题和覆盖明细。`python -m email_classification_env.build_mixed_mail_core12 --source SOURCE --out NEW_DIRECTORY` 可从原 MX 套件复现，构建时需要 SciPy。

当前公共政策解释器保留原有 `rules[].any_of`＋`default` 的有序 DNF 格式，没有改写任何实例政策、截止时间定义或优先级方向。新的混合布尔政策设计尚未自动接入本环境。

原模型运行器仍可按原命令使用。M01-DANY 运行继续通过 `--task-instruction` 传入对应数据集的公开说明，避免历史默认 24 小时说明混入当前政策。原提示词、模型参数和输出解析保持原样。

## 离线评分和验证

```bash
python -m email_classification_env --data data/boolean12_v2 --instance M02 score --predictions predictions.json
python -B -m unittest email_classification_env.tests.test_shared_environment -v
```

预测文件沿用原格式 `{"items":[{"email_id":"T01","priority":"P2"}]}`。缺失计错，重复 ID 和未知 ID 报错，reason 不参与评分。评分结果属于作者端材料。

测试使用标明 `OFFLINE_ONLY` 的临时接口夹具，不生成模型成绩。可设置 `MAIL_ENV_TEST_TMPDIR` 指定可写临时目录。服务器请指向 media 存储中的新验证目录。

原部署和实验说明保存在 `README_LEGACY.md`，其默认路径、旧政策和任务数量均是历史记录；单邮件模型运行说明另见 `README_SINGLE_MAIL.md`、`README_REACT.md`。本次整理没有迁移或修改冻结数据、历史运行和部署目录。
