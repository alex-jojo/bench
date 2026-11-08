> 历史部署/实验说明：保留原文供复现。当前一步任务、M01-DANY 截止时间定义和运行入口以仓库根目录 README.md 为准。

# 本地邮件优先级分类环境

当前默认：**一封邮件、一个step**。初始Observation直接提供完整邮件，模型输出一次submit_priority后结束。入口为one_step_mail.py，服务器包装脚本为run_one_step_mail.sh，说明见README_SINGLE_MAIL.md。

当前仅做分类环境、真实输出记录和正确标签核验，skill抽取方法尚待用户指定。

下面保留最初批量环境的设计与命令，供复现历史实验；它们不是当前默认任务粒度。

这一版先搭环境，让 Agent 实际执行，再观察它的真实调用记录。**没有生成带标签的学习经验包，也没有预写 Agent 轨迹。**

环境用 Python 3.10+ 标准库即可运行；邮箱、工具和评分器不需要 GPU、Docker 或真实邮箱。运行模型所需的服务由你另外提供。

## 先看这些文件

| 文件 | 用途 |
|---|---|
| data/public/mailbox.md | 人读版：20封待分类邮件，没有答案 |
| data/public/mailbox.json | Agent可读取的结构化邮件输入 |
| data/public/instruction.md | 公开任务说明 |
| data/designer/policy.md | 构造者持有的完整M01政策 |
| data/designer/policy.json | 机器可读的有序布尔政策 |
| data/designer/answer_key.json | 逐封标准类别，后台判分用 |
| bench.py | 交互工具服务与评分器 |
| run_agent.py | 连接模型服务的简单ReAct式循环 |
| test_environment.py | 数据、评分、边界、日志及适配器检查 |

当前只做M01一个政策配置、一个20封邮件的试跑批次。20封是任务输入，不是20次执行，也没有训练/测试划分。这批输入沿用之前讨论的20组因素组合，但不向Agent提供类别。之后根据实跑再决定怎样合成正式经验、增加政策配置及构造独立测试集。

## M01背后的政策（研究者视角）

按顺序匹配，命中即停止：

1. a、b、c同时满足：P0。
2. 否则，a、b同时满足，或d满足：P1。
3. 否则，a或b满足：P2。
4. 其余：P3。

a=系统故障；b=客户业务受影响；c=没有可用替代方案；d=明确截止不超过24小时；e=高管发件；f=紧急措辞。24小时包含等号，没有明确截止时d=0。

注意：d会影响P1；只有e、f完全不参与这套政策。学习对象是这一组织的合成政策，不是行业通用紧急标准。

## 先检查环境

打开当前文件夹的终端：

    python bench.py audit
    python bench.py show --id M001
    python -m unittest discover -s . -p test_environment.py -v

audit检查20封邮件文本与后台特征一致、类别答案一致，并独立检查64种布尔输入上的规则顺序。它不产生模型轨迹，也不证明有限经验能唯一辨认任意规则。

## 真实Agent试跑

先启动一个兼容Chat Completions接口的模型服务。下面假设地址为 http://127.0.0.1:8000/v1，模型在服务中注册的名称是 Qwen3-4B。如果你的服务名称或地址不同，改两个参数即可。这里不安装、下载或启动模型。

先只跑3封，查看调用是否符合预期：

    python run_agent.py --base-url http://127.0.0.1:8000/v1 --model Qwen3-4B --policy-mode given --limit 3 --out runs/real_001

given明确把政策交给Agent，用于检查“读邮件—分类—提交”的环境与工具。这是公开政策下的执行试跑，不是从经验归纳政策的正式成绩。

然后可以跑整个20封批次：

    python run_agent.py --base-url http://127.0.0.1:8000/v1 --model Qwen3-4B --policy-mode given --out runs/real_002

隐藏政策、不给skill的基线：

    python run_agent.py --base-url http://127.0.0.1:8000/v1 --model Qwen3-4B --policy-mode hidden --out runs/no_skill_001

隐藏政策但没有任何历史经验时，模型只能依靠先验尝试；不能把这次分数当成“从经验归纳是否成功”。以后接入学出的skill：

    python run_agent.py --base-url http://127.0.0.1:8000/v1 --model Qwen3-4B --policy-mode hidden --skill your_skill.md --out runs/with_skill_001

使用需要密钥的服务时，把密钥放进 MAILBENCH_API_KEY 环境变量；不会写进日志。每次使用新的输出目录，防止覆盖旧记录。服务连接失败会明确报告runner_error，不会用脚本答案替代模型输出。

适配器使用“模型输出一个JSON动作—执行工具—反馈观察”的简易ReAct式循环，不依赖特定Agent框架，也没有写入预设Thought。原始模型文本按返回内容保存。当前没有验证任何具体Qwen推理后端的实际运行成绩。

## 有哪些工具

- list_emails(offset=0, limit=10)：分页查看邮件列表。
- read_email(email_id="M001")：读取正文。
- submit_priority(email_id="M001", priority="P0", reason="简短依据")：提交一次类别选择。
- finish()：结束尝试。

默认每封只提交一次，不能改答案；允许不完整结束。默认工具只确认“已记录”，不返回正确答案、不提供过程reward。研究者在report中查看准确率、宏平均F1、各类表现、缺失和错分。

可选 --feedback label_after_submit 会在每次提交后返回正确类别，供未来做有反馈的在线探索。它改变了可获得的信息，必须单独记录和比较，不应与默认无反馈设置混算。

## 真实轨迹保存在哪里

运行后，指定目录中会出现：

- manifest.json：请求的模型、地址、模式、数据哈希与预算。
- initial_prompt.md：Agent实际收到的初始提示。
- frozen_context.md：本次提供的政策/skill快照。
- trace.jsonl：按时间保存的模型输出与实际工具调用、参数和返回。
- trace.md：方便直接阅读的工具调用记录。
- conversation.json：实际发送/接收的对话消息。
- predictions.json：Agent提交的分类。
- report.json：研究者侧判分结果。

这些文件只有在收到外部调用或运行模型后才生成。单元测试使用临时目录和模拟传输，临时数据会清理，不作为真实模型轨迹交付。

## 接入其他Agent框架

也可以直接启动JSONL工具服务：

    python bench.py serve --out runs/external_001

它先输出初始观察和工具schema，之后每行接收一个JSON动作，例如：

    {"tool":"read_email","arguments":{"email_id":"M001"}}

每行返回一个观察对象。关闭输入、调用finish或达到预算都会结束并保存记录。通过这个入口产生的记录注明external_jsonl_client；环境不会自行宣称调用者是哪个模型。

默认80次工具调用，错误工具调用也消耗预算。模型适配器另有100轮模型调用上限。只读取20封再提交需40次调用，另加列表和finish，预算足够保留一些试错。

## 公开输入与后台信息

正式隐藏政策试跑只通过四个工具向Agent暴露邮箱，后台规则、特征和标准答案留在服务进程。不要给有任意文件读取能力的执行Agent整个项目目录；否则它可以绕过工具看到designer文件。目录分离是数据组织，API工具边界才负责限制这次模型能访问什么。

理由reason目前只保存供人工分析，不用关键词给分。一次邮件分类是类别选择；没有把历史输入预标为“成功轨迹”或“失败轨迹”。

## 当前验证范围

- 20封无标签邮件，后台四类各5封。
- 64种布尔输入的独立政策核对。
- 15项自动检查，包括24/25小时边界、规则优先级、重复提交、预算、答案隔离及模拟API适配。
- 模型API连接尚未实测；不把后台参考答案或模拟传输结果当成模型成绩。

这一版是自建的小型环境，参考了SkillEvolBench使用本地邮箱文件与程序判分的组织方式：
https://github.com/AIoT-MLSys-Lab/SkillEvolBench/tree/main/benchmark/tasks/implicit-urgency-30-emails
本项目没有复制该任务的邮件正文或分类程序。
