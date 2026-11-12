# bench

邮件优先级分类实验的源码仓库。默认任务是一封邮件、一个独立的一步 episode：初始 Observation 包含完整邮件，只调用一次模型，只允许 `submit_priority`，提交后自动结束。错误或未完成输出保留原样，不重试、不补造答案。

## 文件结构

- `email_classification_env/`：环境、模型适配、数据构建、实验执行脚本和离线测试。
- `email_classification_env/one_step_mail.py`：当前默认的一步入口。
- `email_classification_env/policies/m01_dany.md`：当前固定政策的原始变量定义及有序规则表述。
- `qwen3_runtime/`：本地 Qwen3-4B 服务源码和现有服务器包装脚本。
- `qwen3_runtime/requirements.txt`：现有 Anaconda `cll` 环境中四项模型依赖的版本记录。

本仓库只收录源码、测试和必要文档。模型权重、数据目录、实验结果、原始模型响应、缓存、日志、压缩包、部署记录及机器进程状态均不提交。原始实验及冻结输入仍在原存储目录，未移动、删除或重跑。

## 当前政策与历史版本

按顺序匹配：`abc -> P0`；否则 `ab OR d -> P1`；否则 `a OR b -> P2`；其余 `P3`。

`a` 为服务故障，`b` 为客户业务受影响，`c` 为没有可用替代方案，`d` 为存在明确截止时间；剩余多少小时不参与分级。`e`（高管发件）和 `f`（紧急措辞）不参与规则。完整默认表述见 [m01_dany.md](email_classification_env/policies/m01_dany.md)。

`build_data.py`、早期校准脚本和原有 README 中保留了旧的 24 小时阈值政策及批量/两步实验。它们用于历史复现，不能作为当前 M01-DANY 的默认说明。`policies/m01_dany_plain_chinese_v1.md` 是历史诊断改写。

`learn_*` 等早期 prompt 归纳是探索记录；后续明确授权的规则、direct20、旧 skill、新 skill 条件也分别保留执行代码。不要把探索方法当作用户已定义的 skill 提取方法，不混合条件或版本。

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
ln -s ../storage/boolean12/mails_v2 data/boolean12_v2
ln -s ../storage/data email_classification_env/data
ln -s ../storage/runs email_classification_env/runs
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

## 当前实验入口

```bash
python email_classification_env/one_step_mail.py --help
python email_classification_env/run_m01_direct20_thinking30.py --help
python email_classification_env/run_m01_thinking_baseline30.py --help
python email_classification_env/run_m01_thinking_skill_comparison30.py --help
```

当前 M01-DANY 运行必须通过 `--task-instruction` 传入对应数据集的 `public/instruction.md`，避免混入旧的 24 小时说明。单题输入只包含一封邮件，答案仅用于离线评分。

本地 Qwen 服务使用 `http://127.0.0.1:18008/v1`。原服务器沿用已配置的 GPU 8。在其他 NVIDIA 服务器上，先按 `nvidia-smi` 的物理索引设置 `BENCH_GPU_INDEX`，再启动所需服务；若已设置 `CUDA_VISIBLE_DEVICES`，它须指向同一张卡。`qwen3_runtime/start_server.sh` 启动 16K 服务。需要 32K 上下文和 16K 输出的共享实验使用 `state_prediction_env/serve_gpu8.py`，见 [运行环境](qwen3_runtime/ENVIRONMENT.md)。

历史复现实验可能校验特定 GPU 身份、数据版本和冻结哈希。旧 Boolean12 工具另需 `boolean12_pipeline_support_20261102_v1`；可用 `BENCH_BOOLEAN12_SUPPORT` 指向包含 `SOURCE_HASHES.json` 的原始支持包。已生成的历史运行清单保留采集时的路径与进程身份。迁移后用本机配置重新执行新运行的预检。

## Git 与第三方依赖

仓库名称为 `bench`，与旧的 `gradalign` Git 历史独立。

Trace2Skill 和 SkillPyramid 均作为固定版本 Git 子模块管理，`.gitmodules` 使用官方 URL。首次克隆可用 `git clone --recurse-submodules https://github.com/alex-jojo/bench.git`。

Trace2Skill 当前入口为 `email_classification_env/run_mail_success_skill.py`，使用最小邮件分析适配及上游补丁提示词；SkillPyramid 入口为 `email_classification_env/run_mail_skill_pyramid.py`。参见 [第三方版本说明](TRACE2SKILL.md)、[邮件 Trace2Skill](email_classification_env/README_TRACE2SKILL.md)、[SkillPyramid](email_classification_env/README_SKILL_PYRAMID.md)。
