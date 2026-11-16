# 已有 Qwen20 skill 的离线整合

当前邮件的构建与逐题评测使用 `python -B -m offline_skill_pyramid.mail`。`check` 校验 MX01–MX12 的 144 道题和种子，`run` 对每题调用原生 `skill_create`。命令和种子来源见[邮件环境](../email_classification_env/README.md)。下面的通用桥接命令供单独导入和构建使用。

四类环境共用一份桥接代码：mail_mixed（MX01–MX12）、puzzle（P01–P12）、
pr01_suite（PR01–PR12）、workflow_dependency（W01–W12）。每个环境、每个实例
独立整合自己的20份 skill，不合并不同组织或机制，不重新从轨迹提取 skill。

这里 offline 指整合期间不与环境交互、没有测试题驱动的生成或在线更新。
真正的 Relation Analyzer / Builder 整合仍需要模型调用。
prepare 和 preflight 只执行 CPU 检查，不发送模型请求。

输入选择写在独立 SOURCE_PLAN 中。共享 pipeline 读取 individual_skills/Hxx.md
或 Rxx.md；流程依赖读取 individual/Rxx.md。只接收完整20份集合，校验原始
raw_response 的 stop/closed、首次输出、final.txt、组合文件和冻结哈希。
缺失或不完整集合记录 unavailable，不补抽、不使用19份，不自动改用其他实验。
旧机制记为 ready_legacy，默认不参与 run；显式 --include-legacy 才可选择。

每份原文复制到 originals，包装为 collection/L0/<trace>/SKILL.md。
包装只添加唯一 name 和原文首个标题作为 description，原文保留为完整字节后缀，
不去代码围栏、不修正规则、不让模型重新命名或总结。上游加载器自身对正文做
外侧空白 trim；索引描述不构成新增的规则证据。

run 调用干净固定版本 a0284bda729284c843f0caaba412bfca2d445947 的原生
build_pyramid，使用上游支持的 BM25 和原版关系 prompt。只替换模型工厂为 bench
已有 RecordedModel，保留实际请求、首份原始响应、native thinking、final、预算和
物理GPU身份检查。默认32K上下文、16K整合输出，native thinking/.6/.95/top_k20。
没有新建或重启服务，没有 HTTP 自动重试；错误后禁止继续派发请求，不使用残缺结果。
上游自己的分组、改写、层级修复和解析逻辑保持原样；模型错误仍可能导致原生组跳过，
原生结果完整保存在 NATIVE_RESULT.json，不把结构完整当作规则正确。

原生限制保持原样：BM25 使用每个正文的前1600字符，初次关系判定使用前6000字符；
Builder读取传入组的完整正文。因此本接入不声称上游每一步都看到全部正文。
preflight 计算实际初始 Analyzer 请求，Builder、修复和后续轮次逐次检查完整当前请求。
超长不自动截断、压缩或改预算。整合调用数量由实际分组和关系结果决定，不固定为一次。

产物为原生 L*/<skill>/ 层级、NATIVE_RESULT.json、全层级 CONTEXT.txt、FROZEN.json。
CONTEXT.txt 包含全部生成的 SKILL.md（含原子/抽象节点），保持引用目标可见。
下一阶段可将该文本作为现有环境 session.messages("skill", context) 的固定参考信息，
沿用原来的执行、反馈和评分。此入口仅构建/导出，不调用 skill_create、SkillOptimizer、
self_evolution、环境 step 或测评；没有增加环境专用整合 prompt。

从仓库根目录运行。来源计划的 `upstream`、`sources[].source_run` 和运行配置的 `tokenizer` 分别相对各自 JSON 文件解析。示例 tokenizer 路径按 `offline_skill_pyramid/runtime.example.json` 的目录编写。

```bash
python -B -m offline_skill_pyramid prepare --config source_plan.json --out results/fresh_prepared
python -B -m offline_skill_pyramid preflight --prepared results/fresh_prepared --tokenizer storage/models/Qwen3-4B --receipt results/fresh_preflight.json
```

未来明确启动整合时，复制 runtime.example.json，填写已授权本地服务地址、物理GPU及UUID。
默认 endpoints 为空，不能意外发送推理请求；输出目录必须全新。

```bash
python -B -m offline_skill_pyramid run --prepared results/fresh_prepared --out results/fresh_build --runtime offline_skill_pyramid/runtime.local.json --groups mail_mixed/MX01
```

运行 CPU 控制：

```bash
python -B -m unittest offline_skill_pyramid.tests -v
```

CPU模型桩结果只验证输入隔离、完整性和代码调用，不是实际模型整合结果或准确率。
