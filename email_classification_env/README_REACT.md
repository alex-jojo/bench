> 历史部署/实验说明：保留原文供复现。当前一步任务、M01-DANY 截止时间定义和运行入口以仓库根目录 README.md 为准。

# Qwen3-4B + ReAct

当前默认是单邮件一步分类：完整邮件作为初始Observation，模型一次提交后结束。使用one_step_mail.py或服务器run_one_step_mail.sh，说明见README_SINGLE_MAIL.md。本文以下保留旧的批量ReAct配置作历史参考。

实现分三层：

1. Qwen3-4B模型服务：仅使用物理GPU 8，在127.0.0.1:18008提供chat-completions接口。
2. react_qwen.py：最小显式ReAct执行器，维护上下文、调用模型、解析动作、执行工具、回传观察、保存日志。
3. bench.py：邮件环境和后台评分。模型只能接触四个工具，不能读后台答案文件。

每轮模型输出的协议（这是格式示意，不是预造轨迹）：

    {"thought":"一句简短的当前判断","action":{"name":"read_email","arguments":{"email_id":"M001"}}}

工具实际执行结果再以Observation回传，直到模型选择finish或预算结束。
Thought是模型实际生成的简短决策说明，不是人工补写。Qwen原生长thinking默认关闭，ReAct仍可进行逐轮决策。

## 运行

使用Anaconda的cll环境，手动激活：

    cd /home/chenzhipeng/cll
    source /home/chenzhipeng/anaconda3/etc/profile.d/conda.sh
    conda activate cll

启动脚本已固定使用此环境，无需先手动激活。

    cd /home/chenzhipeng/cll/email_classification_env
    ./run_react.sh --policy-mode given --limit 3 --out runs/qwen3_react_given_3_20261031

given明确提供政策，是接口/执行试跑。hidden不提供政策，可作为无skill基线：

    ./run_react.sh --policy-mode hidden --out runs/qwen3_react_hidden_20_20261031

如果给出从经验提炼的skill：

    ./run_react.sh --policy-mode hidden --skill /home/chenzhipeng/cll/your_skill.md --out runs/qwen3_react_skill_20_20261031

默认不提供逐封正确性反馈。需要在线反馈时显式使用 --feedback label_after_submit，并作为独立条件报告。
每次使用新的输出目录。完整批次为20封；--limit仅用于小规模检查。

## 看轨迹

- react_trace.md：逐步Thought / Action / Observation，人读版。
- react_steps.json：对应结构化记录。
- trace.jsonl：原始模型输出、用量和实际工具调用。
- initial_prompt.md：模型确实看到的政策/skill和任务。
- predictions.json、report.json、run_summary.json：提交结果和后台分数。
- conversation.json：实际交互消息。

框架不注入正确动作，不在错误提交后偷偷更正。给政策试跑的分数不能当作“从经验学会了政策”的成绩。

## 模型与运行时

项目代码位于 /home/chenzhipeng/cll。
数据、结果、缓存和运行日志位于 /media/chenzhipeng/cll/email_classification_env。
代码目录的data、runs、日志目录通过软链接指向大容量盘。
模型入口为 /media/chenzhipeng/cll/email_classification_env/models/Qwen3-4B，软链接只读复用 /media/public/models/huggingface/Qwen/Qwen3-4B。
GPU固定为索引8，UUID GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8。
Anaconda环境为 /home/chenzhipeng/anaconda3/envs/cll，复用服务器已存在的环境。
模型服务代码位于 /home/chenzhipeng/cll/qwen3_runtime。
这是轻量Transformers串行推理服务，适合第一轮单Agent实验，不声称等同vLLM吞吐或完整OpenAI API实现。

官方模型说明与thinking开关：https://huggingface.co/Qwen/Qwen3-4B

## 实跑风格参考（2026-10-31）

服务器数据目录：/media/chenzhipeng/cll/email_classification_env/style_study_20261031。

新增四个独立5封任务，正确数分别为3/5、3/5、4/5、1/5；另外的20封长批次提交18封后触及当前16K上下文预算。共116次真实工具动作、38次分类提交，覆盖同一组20封不同邮件，全部没有格式错误。

STYLE_REPORT.md整理了实际措辞和动作节奏；observations.json保留统计及原始判断、理由、预测；完整API交互和可读轨迹在对应运行目录。所有运行都提供政策、关闭原生thinking、temperature=0、仅确认提交。后续构造轨迹时参考这些具体输出，合成数据另存，不改写真实轨迹。测试真值继续由bool规则计算。

三个短任务反复使用list_emails、read_email、submit_priority；一个短任务一次列出后逐封处理。简短判断长度中位数16字符。这种短判断和JSON格式也受到本次系统提示词约束，不等同于模型完整的内部推理。
