# 第三方依赖与邮件接入

## 固定版本

- Trace2Skill：[官方仓库](https://github.com/Qwen-Applications/Trace2Skill)，目录 `Trace2Skill/`，revision `3d0b52a140f002a512930252b613c49048f7d5ac`。
- SkillPyramid：[官方仓库](https://github.com/xiongyuaay/skill_pyramid)，目录 `skill_pyramid/`，revision `a0284bda729284c843f0caaba412bfca2d445947`。

两个目录通过父仓库 gitlink 固定版本，`.gitmodules` 保留官方 URL。服务器曾通过镜像获取源码，镜像设置仅属于本机配置。不要在已有目录重复 clone 或直接改动上游源码。

```bash
git submodule update --init --recursive
git submodule status
```

原服务器的 Trace2Skill 使用 sparse checkout，不包含附带的电子表格数据集。普通递归克隆会遵循上游自己的检出配置。

## 当前邮件 Trace2Skill

入口为 `email_classification_env/run_mail_success_skill.py`，实现位于 `email_classification_env/mail_trace2skill_upstream.py`。轨迹分析仅做最小邮件适配；MAP、MERGE、TRANSLATION、VERIFICATION 的提示词及消息构造继承固定版本上游。

当前实现允许上游生成引用文件，冻结完整 skill 目录，并将生成文本原文装入一次分类调用的上下文。它不再使用早期中文 JSON 分析、scope/evidence 校验和单文件演化约束。

旧适配保存在 `email_classification_env/boolean12_pipeline_support_20261102_v1/`，仅供历史兼容和离线审计；不要把旧恢复流程与当前抽取方法混用。详见 [当前邮件适配](email_classification_env/README_TRACE2SKILL.md) 和 [源码整理说明](email_classification_env/REPOSITORY_GUIDE.md)。

## 依赖与运行边界

Trace2Skill 邮件入口绕过电子表格 CLI，使用上游演化器及现有依赖。SkillPyramid 上游声明 Python >=3.11，依赖以其 `pyproject.toml` 为准。原服务器继续复用现有 Anaconda `cll` 环境，不由整理步骤创建环境、安装依赖或启动模型服务。

每封邮件的分类仍为一次独立模型调用；技能抽取和技能构建的多次调用单独记录。数据、生成技能、原始响应及结果存于外部实验目录，不进入 Git。离线验证方法见根 README；真实抽取或评测须明确启动对应入口。
