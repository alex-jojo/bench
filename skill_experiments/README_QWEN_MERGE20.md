# Qwen20 skill 单次归纳

`qwen_merge20` 对每个实例读取 20 份经过校验的逐轨迹 skill final，按来源 ID
排序，完整发送给 Qwen3-4B 一次。合并请求只包含这些原文、实例 ID 和
`qwen_merge20_prompt.txt`。原始回答、thinking、最终正文和请求均保存在调用目录。
完整的首次最终正文冻结为 `SKILL.md`，供该实例的测试题共用。邮件始终从当前 `test12` 取题和评分。
邮件、Puzzle、PR01 走共享评测入口，Workflow 走原有的多步评测入口和过程评分。

## 运行

在服务器的 bench 目录使用已有 cll Python。邮件默认测试全部 MX01–MX12，共 144 题；其他环境默认测试首实例。其他服务器可传入 `--endpoint-config endpoint.json`；文件包含同一服务的 `base_url`、`gpu_index` 和 `gpu_uuid`。

```bash
# 从仓库根目录执行
PY=python

"$PY" -u -B -m skill_experiments.qwen_merge20 mail_mixed
"$PY" -u -B -m skill_experiments.qwen_merge20 puzzle
"$PY" -u -B -m skill_experiments.qwen_merge20 pr01_suite
"$PY" -u -B -m skill_experiments.qwen_merge20 workflow_dependency
```

也可串行运行全部邮件实例和其他三个环境的首实例。

```bash
"$PY" -u -B -m skill_experiments.qwen_merge20 all
```

邮件从 `storage/skill_pyramid/mail_core12_v1/prepared` 读取与当前训练轨迹匹配的 240 份种子。`--mail-prepared` 可指定迁移后的目录。其他环境加 `--all-ready` 可选择各自清单中所有 `ready` 实例。终端会列出清单中未就绪
和旧机制实例。加 `--check-only` 可检查源文件哈希、上下文预算、测试数据和
所选服务的健康状态。`--offline-check` 使用本地 tokenizer 做相同的输入检查，跳过服务连接。

命令在前台显示当前实例、合并调用、题号、测试步骤和结果。每次等待模型时每 15 秒
刷新一次等待时长。每次启动都在 `bench/results` 对应的媒体盘目录创建独立结果目录。
`progress.json` 记录实例进度，`RESULTS.json` 记录结果，各实例目录包含
`SOURCE_SKILLS.json`、`SKILL.md`、`CALL_LEDGER.json` 和逐题产物。
长时间运行时，可在服务器的 tmux 中输入同一条命令。

模型使用现有 GPU8 本地服务 `127.0.0.1:18008`。上下文 32,768，
合并生成预算 16,384，测试生成预算 4,096。thinking 开启，temperature 0.6，
top_p 0.95，top_k 20。合并输出不完整或初始评测上下文超限时，保留调用并记录
该实例为跳过。网络或运行时失败时保留现场并停止当前批次。
