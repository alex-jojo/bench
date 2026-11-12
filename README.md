# bench

当前邮件分类基准使用 MX01–MX12，每个实例 12 封独立测试邮件，共 144 题。每个实例有自己的分级规则和 20 条合成训练轨迹，其中 10 条提交正确、10 条提交错误。分类器每题看到一封完整邮件，提交一次 `submit_priority` 后结束。反馈只说明所提交的类别是否正确。

从仓库根目录运行以下 CPU 预检。共享实验覆盖 direct、given_rules、direct20、qwen_one、qwen_twenty 和 trace2skill。另有任务说明精简的 direct 对照、Qwen Merge20 和原生 SkillPyramid。运行命令、两种金字塔种子来源和归档说明见[邮件环境](email_classification_env/README.md)。

```bash
python -B -m email_classification_env instances
python -B -m skill_experiments prepare --config skill_experiments/configs/mail_mixed.json --out results/mail_prepare_NEW
python -B -m skill_experiments.qwen_merge20 mail_mixed --offline-check
python -B -m offline_skill_pyramid.mail check
```

## 迁移到新服务器

以下命令从克隆后的仓库根目录执行。先初始化固定版本的第三方源码。

```bash
git submodule update --init --recursive
```

把实验存储放在 `storage/`，或在新服务器上将 `storage` 链接到已有实验盘。例如，当实验目录与仓库同级且名为 `bench-storage` 时，按需建立以下入口。

```bash
ln -s ../bench-storage storage
mkdir -p storage/bench_runs data
ln -s storage/bench_runs results
ln -s ../storage/state_prediction/puzzle12_repaired_v4 data/puzzle12_repaired_v4
```

这些命令用于新克隆。按所跑任务提供外部输入：混合邮件读取 `storage/mail_mixed_core12_v1/`，本地 Qwen 与 tokenizer 读取 `storage/models/Qwen3-4B/`。大文件可以使用本机挂载或软链接。迁移实验盘时检查链接目标，尤其是模型权重。`results/`、缓存、模型和数据均由本机管理。

Shell 包装脚本优先使用 `BENCH_PYTHON` 指定的解释器，其次是仓库 `.venv/bin/python`，最后从 `PATH` 查找。可激活自己的环境后运行 `export BENCH_PYTHON="$(command -v python)"`。模型服务依赖版本见 `qwen3_runtime/requirements.txt`，Trace2Skill 适配器的附加依赖见 `skill_experiments/requirements-trace-adapter.txt`。SkillPyramid 的依赖和 Python 版本要求见子模块 `pyproject.toml`。

配置 JSON 中的相对路径以该配置文件的位置解析；命令行参数中的相对路径以调用目录解析。移动配置文件时一起调整其中的相对路径。共享实验运行前在本机配置 `endpoints` 的 `base_url`、`gpu_index` 和 `gpu_uuid`。

## 离线检查

邮件和 Puzzle 的环境接口测试使用 Python 3.10+ 标准库与临时夹具。

```bash
python -B -m unittest email_classification_env.tests.test_shared_environment \
  state_prediction_env.tests.test_shared_environment
python -B -m email_classification_env --data storage/mail_mixed_core12_v1 instances
```

第二条命令需要混合邮件数据。更多无模型测试见 [共享实验测试说明](skill_experiments/TESTING.md)。

## 第三方依赖

Trace2Skill 和 SkillPyramid 通过 Git 子模块固定版本。机器上的模型运行环境见[运行说明](qwen3_runtime/ENVIRONMENT.md)，算法接入见[第三方版本说明](TRACE2SKILL.md)。历史实验、训练数据、模型权重和结果位于外部存储。
