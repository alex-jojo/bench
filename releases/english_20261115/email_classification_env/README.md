# 邮件分类

MX01–MX12 各有 12 道测试题，共 144 道。每个实例有一套独立的优先级规则，`training20` 包含 10 条正确、10 条错误的合成提交。每次测试只分类当前的一封邮件，公开反馈为 `label_correct` 和 `task_success`。真实优先级由该实例 `test12/author/answer_key.json` 在评分时提供。

## 运行入口

从仓库根目录执行。`mail_mixed.json` 是正式配置，`mail.json` 指向同一文件。`prepare` 和 `check` 可以在没有推理服务时运行。

```bash
python -B -m email_classification_env instances
python -B -m email_classification_env --instance MX01 --case Q01 show
python -B -m skill_experiments prepare --config skill_experiments/configs/mail_mixed.json --out results/mail_prepare_NEW
python -B email_classification_env/one_step_mail.py prepare --out results/direct_NEW
python -B email_classification_env/run_mail_success_skill.py prepare --out results/trace2skill_NEW
python -B email_classification_env/one_step_mail.py prepare --minimal-direct --out results/direct_minimal_NEW
python -B -m skill_experiments.qwen_merge20 mail_mixed --offline-check
python -B -m offline_skill_pyramid.mail check
python -B -m offline_skill_pyramid.mail check --seeds optimizer
```

共享配置默认选择 `direct given_rules direct20 qwen_one qwen_twenty trace2skill`。`--conditions` 可指定子集。标准 direct 带公开的规则结构说明；`--minimal-direct` 使用历史精简对照的原始任务与输出格式提示词。两者读取相同的测试邮件。保留的 `one_step_mail.py` 和 `run_mail_success_skill.py` 分别默认选择 direct 和混合反馈 Trace2Skill。

### Qwen Merge20 和 SkillPyramid

Qwen Merge20 将每个实例的 20 份 Qwen 单轨迹 skill 一次归纳成一份，再用于该实例的 12 道测试题。SkillPyramid 默认使用相同的 20 份种子建立原生金字塔，对每道题调用原生 `skill_create` 两阶段生成该题的 skill，最后执行一次分类。`--seeds optimizer` 可从当前 20 条训练轨迹调用原生 SkillOptimizer，按记录的真实对错分别生成成功技能或失败经验，再走相同的构建和评测流程。原有 `run_mail_skill_pyramid.py` 入口默认选择 optimizer。每个实例单独构建，测试期间金字塔冻结。

英文邮件套件保留原题号、原始六项布尔事实、评分与反馈。模型读取英文题面、英文训练历史及英文合同。默认的 Qwen20、BGE 和 Merge20 种子存放在 `storage/skill_pyramid/mail_core12_english_v1/prepared`。其中 28 份技能的中文引文有英文译本，其余 212 份正文逐字节保留。`ENGLISH_EDITION.json` 记录原始与派生摘要。原始响应和旧版冻结种子保存在历史运行目录和 `storage/skill_pyramid/mail_core12_v1/prepared`。

如需以英文训练文本重新运行 Qwen20 并导入全新的原生模型输出，请在一轮完整的英文 Qwen20 实验结束后使用新目录。导入会核对训练字节、原始响应与冻结记录。

```bash
python -B -m offline_skill_pyramid.mail prepare-seeds --source-run results/ENGLISH_QWEN20_RUN --prepared storage/skill_pyramid/mail_qwen20_new/prepared
```

运行真实评测时，复制同目录的 `mail_mixed.json` 到本机配置，填写 `endpoints.test` 和 `endpoints.extraction` 的 `base_url`、`gpu_index`、`gpu_uuid`。共享实验和金字塔接受 `--config`。Qwen Merge20 接受 `--endpoint-config`，文件为单个端点的三个字段。使用新的结果目录。

```bash
python -B -m skill_experiments run --config skill_experiments/configs/mail.local.json --out results/mail_run_NEW
python -B -m skill_experiments.qwen_merge20 mail_mixed --endpoint-config endpoint.local.json
python -B -m offline_skill_pyramid.mail run --config skill_experiments/configs/mail.local.json --out results/pyramid_NEW
```

## 归档

旧的 M01-DANY、Boolean12、MX 360 题数据，旧版脚本、提示词和迁移前源码存放在实验盘的 `storage/archives/mail_before_core12_20261112_mAjPwB/`。`CONTENTS.json` 记录来源和文件哈希，`SHA256SUMS` 用于校验压缩包。历史模型输出和冻结的多环境部署保留原有版本，便于重放。
