# bench

[Offline SkillRefiner for mail and checkout](SKILLREFINER.md) includes setup, evaluation commands and scoring conventions.

[Meeting-room setup benchmark](meeting_room_env/README.md) includes 12 venues, 240 training replays and 144 held-out episodes.

六个英文基准的代码、题库和评分入口在 [current](releases/english_20261115/ENGLISH_EDITION.md)。从仓库根目录可直接运行以下环境：

- [订单优惠](order_checkout_env/README.md)：12 家商店，144 道测试订单。根目录版本含公共结构提示和新增的基线入口。
- [代码评审路由](code_review_routing_pilot/README.md)：12 个虚构仓库，混合规则版共 144 道文件归属题。
- [Gift-box packing](gift_box_env/README.md) covers 12 stores, 240 training replays and 144 held-out orders.

```bash
python -B -m order_checkout_env show --instance OD01 --case Q01 --condition direct
python -B code_review_routing_pilot/episode.py prompt CO01 Q01 --condition direct --mixed
python -B -m gift_box_env verify-suite
(cd current && python -B verification/verify_release.py --fixtures-only --out /tmp/bench-fixtures.json)
```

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

英文发行版及相对链接随 Git 克隆。基础环境检查使用 Python 3.10+，不需要模型。对于需要从仓库根目录读取模型或合成订单轨迹的基线，在新的 Linux 克隆中可建立以下本地入口；已有部署可继续使用原来的挂载。

```bash
ln -s current/storage storage
mkdir -p storage/bench_runs
ln -s storage/bench_runs results
```

模型评测另需本地 Qwen 权重、tokenizer 和端点。将权重挂载到 `current/storage/models/Qwen3-4B/`。复用冻结技能时，从服务器复制英文发行版下的 `storage/skill_pyramid/mail_core12_english_v1/` 和 `storage/skill_pyramid/english_seeds_v1/` 到克隆的 `current/storage/skill_pyramid/`；保留其目录结构和校验清单。历史结果和中文归档保存在实验服务器。

Shell 包装脚本优先使用 `BENCH_PYTHON` 指定的解释器，其次是仓库 `.venv/bin/python`，最后从 `PATH` 查找。可激活自己的环境后运行 `export BENCH_PYTHON="$(command -v python)"`。模型服务依赖版本见 `qwen3_runtime/requirements.txt`，Trace2Skill 适配器的附加依赖见 `skill_experiments/requirements-trace-adapter.txt`。SkillPyramid 的依赖和 Python 版本要求见子模块 `pyproject.toml`。

配置 JSON 中的相对路径以该配置文件的位置解析；命令行参数中的相对路径以调用目录解析。移动配置文件时一起调整其中的相对路径。共享实验运行前在本机配置 `endpoints` 的 `base_url`、`gpu_index` 和 `gpu_uuid`。

## 离线检查

邮件和 Puzzle 的环境接口测试使用 Python 3.10+ 标准库与临时夹具。

```bash
python -B -m unittest email_classification_env.tests.test_shared_environment \
  state_prediction_env.tests.test_shared_environment
python -B -m email_classification_env instances
```

第二条命令需要混合邮件数据。更多无模型测试见 [共享实验测试说明](skill_experiments/TESTING.md)。

## 第三方依赖

Trace2Skill 和 SkillPyramid 通过 Git 子模块固定版本。机器上的模型运行环境见[运行说明](qwen3_runtime/ENVIRONMENT.md)，算法接入见[第三方版本说明](TRACE2SKILL.md)。
