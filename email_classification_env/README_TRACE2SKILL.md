# 邮件 Trace2Skill 当前实现

当前默认方法为 `Trace2Skill_upstream_prompts_mail_minimal_v1`，固定上游 revision `3d0b52a140f002a512930252b613c49048f7d5ac`。

轨迹分析仅使用已确认的最小邮件适配。Markdown 分析由上游 `parse_success_items` 解析。MAP MERGE TRANSLATION VERIFICATION 的系统提示词和输入构造方法直接继承上游，不追加原来的中文规则，不要求 scope evidence reasoning_checks，不限制模型只能生成一份文件。

当前源码中的旧中文 MAP MERGE prompt 已删除，旧自定义演化类已替换为上游类的记录包装。初始 skill 只保留任务接口与输出格式，删除了“此处尚未归纳分类经验”的占位句。

## 完整 skill 的使用

上游可生成 references 等辅助文本。实际生成目录逐字节冻结在 `skill/`；为满足每题一次调用的邮件协议，所有生成文本按路径顺序原文装入测试上下文 `SKILL.md`，不摘要、不改写、不执行生成脚本。`SKILL_BUNDLE.json` 记录各文件和上下文哈希。所有30道完整请求都要预留4096输出检查长度；放不下时禁止截断。

这是对上游按需读取引用文件方式的执行接口适配，不改变抽取提示词。单文件产物直接按原字节作为上下文。

## 执行入口

批量入口 `run_boolean12_remaining_pipeline.py` 的 Trace2Skill 分支已调用当前实现。direct20 和 Qwen 一次总结分支保持原实验协议。

单独抽取：

```bash
cd /home/chenzhipeng/cll/bench
/home/chenzhipeng/anaconda3/envs/cll/bin/python email_classification_env/run_mail_success_skill.py extract \
  --traces <本实例20条轨迹.jsonl> --verified-labels <训练标签.json> \
  --out <全新目录>
```

这会产生实际模型调用，只有明确要求运行实验时才启动。`--check-only` 仅检查上游版本，不进行推理，也不声称完整生成后的上下文已通过预检。

## 保留的工程边界

每次请求保存完整请求响应和 native thinking，不重发状态不确定的调用。延续现有协议：MAP 或 MERGE 完整性失败时，不把上游回退的部分产物拿去测试。该拒绝部分产物的策略明确属于实验包装层。格式校验检查文件路径、引用、YAML 和长度，不声称验证分类语义。抽取8192、测试4096、thinking开启、.6/.95/top_k20、未固定种子。

`boolean12_pipeline_support_20261102_v1` 是历史冻结支持包，保留给已完成实验的审计；新抽取入口不会调用其中的旧中文演化器。已有结果和归档不修改，旧恢复入口只用于历史，不能对当前方法混用。
