> 历史部署/实验说明：保留原文供复现。当前一步任务、M01-DANY 截止时间定义和运行入口以仓库根目录 README.md 为准。

# 单邮件任务与实跑

范围更正：用户尚未指定skill抽取方法。ReAct只承担任务执行；下列learn_*脚本是助手额外添加的临时prompt探索，不属于用户已确定的抽取方案，其测试成绩不作为该方案的结果。当前正式工作停留在环境、20条独立单邮件轨迹和正确标签。抽取与skill评测待方法确定后再接入。原始探索记录保留备查。

当前默认每个任务只有一封邮件、一个step。初始Observation直接提供发件人、主题、正文等完整信息，模型只调用一次submit_priority提交分类，随后结束。每个任务重新创建进程、环境和对话，最多调用一次模型，输出错误也不增加下一轮。

代码位于 /home/chenzhipeng/cll/email_classification_env；当前一步版数据与结果位于 /media/chenzhipeng/cll/email_classification_env/one_step_mail_study_20261101。
使用已有Anaconda cll环境和物理GPU 8上的Qwen3-4B服务。temperature=0，原生thinking关闭。

## 文件

- one_step_mail.py：当前默认的一步分类环境及一次模型调用执行器。
- run_one_step_mail.sh：自动激活Anaconda cll并设置项目缓存路径的服务器入口。
- run_one_step_mail_study.py：使用与前版相同的H01—H20邮件，执行20个独立一步任务，只做分类和标签核验。
- test_one_step_mail.py：完整初始输入、直接提交、终止和单次预算检查。
- single_mail_react.py、run_single_mail_study.py：旧的读取后提交两步版，保留用于复现实验。
- learn_from_single_mail.py：由20条经验归纳冻结skill，使用12个新布尔组合做独立的无skill/归纳skill测试。
- learn_single_mail_text_skill.py：JSON规则导出两次格式失败后，补充仅输出文字skill的条件；参考相同经验与同一组固定测试邮件。
- test_single_mail.py：隔离、终止、反馈和错误预测保留的检查。

这些研究脚本使用固定的实验版本目录，并拒绝覆盖已有实验；新的实验需要使用新目录。

## 经验和评估

经验包EXPERIENCES_REAL.json保留模型真实动作、原始预测和理由。reference_priority由真实bool政策在后台核验后单独附加，在执行过程中不作为Observation提供给模型。

旧的额外探索中，归纳器获得研究者核验的bool特征标注；该临时方法未经用户指定，不属于当前分类试跑。当前一步版没有抽取或使用归纳skill。

原始模型生成即使不符合要求也完整保留。格式要求失败时，原文可作为文字skill做诊断测试，其成绩不能替代“已成功恢复可执行规则”的证据。

REPORT.md、summary.json、各任务react_trace.md和induction/text_induction目录提供完整输入、输出与统计。后续合成轨迹以单邮件实跑的格式和节奏为参考，另存并标明合成来源。

一步版的react_trace.md先展示完整初始邮件，再展示唯一的Step 1。初始邮件属于任务输入，不额外计作一个模型step；后台记录确认也不代表分类正确。
