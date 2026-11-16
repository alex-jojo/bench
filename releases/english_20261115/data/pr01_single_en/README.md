# PR01 20条训练轨迹与12道测试题

本包为合成数据，工具反馈由现有确定性环境真实执行获得，实际模型调用为0。

- [20条训练轨迹索引](public/training/TRAJECTORIES_20.md)
- [20条完整训练轨迹](public/training/TRAJECTORIES_20_FULL.md)
- [12道测试题索引](public/test/QUESTIONS_12.md)
- [12道完整测试题](public/test/QUESTIONS_12_FULL.md)
- [公开任务接口](public/INTERFACE.md)
- [作者答案](private/ANSWERS_REVIEW.md)
- [训练反馈唯一性证书](private/IDENTIFIABILITY.json)
- [离线审计](AUDIT.json)

## 学习者输入与作者文件

归纳skill时只使用public/INTERFACE.md、public/tools.json及public/training/的一种完整表示。
Markdown、JSONL是相同记录的不同表示，不要重复拼接。不得读入测试问题或private/。
测试时只提供共享接口、工具定义、一个public/test/questions.jsonl中的问题，以及归纳出的skill。
private/cases保存执行器需要的材料，不能作为模型上下文。

每个T情境对应两条独立会话，申请和材料相同，过程状态重新开始。R编号只是经历编号，不是新规则。
20条按批准骨架固定构造：12成功、6漏检提交失败、2实际12步耗尽；没有伪造思考或真实模型来源。

## 唯一性范围

适用政策对所有申请固定一致。每项核验是否适用，只由上述五个公开业务属性决定，至多依赖其中两个属性；不依赖申请编号、材料编号、供应商名称、动作顺序或其他核验的结果。这个限制不说明具体适用条件；请从训练经历的逐步反馈归纳条件，再应用到新申请。
在此范围内枚举292种不同函数；仅从保存的训练逐步反馈恢复，每项剩余1种行为函数，覆盖全部48种合法属性组合。
同义表达式合并；不声称排除范围之外的任意例外程序，也不保证模型一定能学会。
训练与测试完整五属性组合无重合，申请/材料ID也无重合。测试保留已批准的12组条件和缺陷逻辑，使用全新实例。

## 执行与审计

从工作区根目录：

```bash
python -B -m parallel_review_env.build_training20 --audit <本数据目录>
python -B -m parallel_review_env.build_training20 --serve <本数据目录> --case-id Q01
python -B -m parallel_review_env.build_training20 --serve <本数据目录> --case-id T1 --training
```

serve首行输出初始消息与工具schema，然后每行输入一个工具JSON；测试模式不暴露评分。
现有旧run_test12固定校验历史test12_v1字节，不能直接用它运行这个新数据包；本包提供独立JSONL执行入口。

## 评分边界

继续使用现有评分器：过程分仅计算必要核验是否完成；最终任务还要求报告适用集合、事实、证据和结论正确。
这里8条失败轨迹全部缺必要核验，不制造满过程分失败样例。额外检查得0分，但不得把不适用项列入最终报告。
12步内全查8项再全部上报不会通过；这12种全查上报捷径均经过审计。
这里没有改变线上评分器、历史数据、运行进程或模型设置。
如果以后要把终局改为仅检查必要项覆盖，需要另行解决12步内全查的捷径。
