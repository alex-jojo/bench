# BR01 v5：依赖流程训练20与测试12

四个训练快照，二十条实际合成工具回放；十五条完整成功、四条错误提交、一条三十二次调用耗尽。十二道新记录测试，六个独立后台世界及其受控配对上下文。

训练重点为真实引用依赖、参数绑定、冗余/虚假前置及结果复用。公共局部规则不提供动作顺序。训练与测试实体 ID 隔离。

学习只读 public/training/LEARNER_PACK.json，或其原始等价视图。测试只给冻结 skill、当前任务和工具。private/ 和本 README 为作者材料，不应整目录交给学习器。

private/EVIDENCE_CERTIFICATE.json 是限定候选范围的证据证书；私有 RECOVERED_WORKFLOW.json 只由公开训练恢复并先冻结，再通过十二题实际工具执行。该十二题全过是程序检查，不是模型结果。

服务器显式使用：python -m business_trace_env.serve --data data/br01_dependency_v5 --training --case TR00 --feedback；测试将参数改为 --case WF01，不使用 --training/--feedback。

初始有效成果计入已有完成，不算新增奖励；附加错误链不计目标成果。WF11/WF12 明确不提供可选工具。旧 v1–v4 数据保持不变。
