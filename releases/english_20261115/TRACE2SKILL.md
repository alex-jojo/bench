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

邮件通过 `skill_experiments` 的 `trace2skill` 条件调用固定版本的 Combined 演化器。每实例 10 条成功轨迹交给成功分析，10 条失败轨迹交给错误分析；分类环节评测该实例的 12 道 core12 题。模型生成的引用文件随 skill 目录一起冻结。见[邮件运行说明](email_classification_env/README.md)。

## 依赖与运行边界

Trace2Skill 邮件入口绕过电子表格 CLI，使用上游演化器及现有依赖。SkillPyramid 上游声明 Python >=3.11，依赖以其 `pyproject.toml` 为准。原服务器继续复用现有 Anaconda `cll` 环境，不由整理步骤创建环境、安装依赖或启动模型服务。

每封邮件的分类仍为一次独立模型调用；技能抽取和技能构建的多次调用单独记录。数据、生成技能、原始响应及结果存于外部实验目录，不进入 Git。离线验证方法见根 README；真实抽取或评测须明确启动对应入口。
