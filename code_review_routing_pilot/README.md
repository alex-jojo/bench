# 单文件评审团队归属环境

一项已经准备好评审的 PR 只修改一个文件。模型看到路径和四个团队，提交该仓库配置的文件负责团队。每个虚构仓库都有一份隐藏的 `CODEOWNERS`。每条匹配规则指定一个团队，末次匹配决定归属，首行 `*` 提供默认团队。

## 混合规则版（v2）

`data12_mixed/` 收录 12 个虚构仓库、240 条训练历史和 144 道测试题。运行时使用 `--mixed`。其中 `a` 表示支付模块，`b` 表示测试，`c` 表示自动生成，`d` 表示 v2 接口，`e` 表示数据模型，`f` 表示 Python。紧邻的字母表示“且”，`∨` 表示“或”。三条规则从左至右判断，全部落空时归核心维护组。

| 实例 | 第一优先 | 第二优先 | 第三优先 |
|---|---|---|---|
| CO01 | `af` → 支付组 | `bd` → 质量组 | `ce` → SDK 工具组 |
| CO02 | `bf` → 质量组 | `cd` → SDK 工具组 | `ae` → 支付组 |
| CO03 | `adf` → 支付组 | `be` → 质量组 | `c` → SDK 工具组 |
| CO04 | `cef` → SDK 工具组 | `a` → 支付组 | `bd` → 质量组 |
| CO05 | `bdf` → 质量组 | `ce` → SDK 工具组 | `a` → 支付组 |
| CO06 | `af` → 支付组 | `bd` → 质量组 | `c ∨ e` → SDK 工具组 |
| CO07 | `bdf` → 质量组 | `a` → 支付组 | `c ∨ e` → SDK 工具组 |
| CO08 | `cef` → SDK 工具组 | `b ∨ d` → 质量组 | `a` → 支付组 |
| CO09 | `a(d ∨ f)` → 支付组 | `be` → 质量组 | `c` → SDK 工具组 |
| CO10 | `b(d ∨ e)` → 质量组 | `af` → 支付组 | `c` → SDK 工具组 |
| CO11 | `bf` → 质量组 | `c ∨ (de)` → SDK 工具组 | `a` → 支付组 |
| CO12 | `c(e ∨ f)` → SDK 工具组 | `bd` → 质量组 | `a` → 支付组 |

例如 CO09 的支付组接管支付模块里属于 v2 或 Python 的文件。CO11 的 SDK 工具组维护生成文件，也维护手写的 v2 数据模型，前提是该文件还没有被优先级更高的 Python 测试规则接走。编译为 `CODEOWNERS` 时，同一条“或”规则的两种匹配模式相邻且归同一团队。

每仓库四个团队各 3 题，20 条历史中有 10 次正确提交和 10 次错误提交。将候选规则族扩大到允许 `x(y ∨ z)` 和 `(xy) ∨ z` 后，仅凭本仓库的历史反馈，12 个仓库都能从 155,520 套候选中唯一确定自己的规则。

每个“或”的两边都有分别单独成立、且该规则最终决定归属的测试题。以 CO11 为例，Q01 由自动生成这一项单独触发 SDK 工具组，Q11 由手写的 v2 数据模型触发同一团队。144 道测试题共用 39 条不同路径，每条都在不同仓库得到过不同归属。事后给同一路径固定选最有利的一个团队，最多能答对 56/144（38.9%）。这是从题包计算的上限，模型表现尚待实测。

### 模型看到的提示词

`python episode.py prompt` 返回可直接用于一次模型调用的两条英文消息。system 说明任务、一次提交和 `{"team":"<one listed team>"}` 格式，user 的 `Initial Observation` 只含当前任务句、路径和固定的四个选项。`CO01_Q01_direct20_prompt.txt` 展示该题实际使用的 20 条合成提交记录和完整提示词。

- `direct` 提供公共结构和当前待判文件，每题独立作答。
- `direct20` 在 system 中附本仓库的 20 条历史。每条含路径、当时提交的团队和对错。错误反馈只排除那个团队。
- `given_rules` 在 system 中附本仓库的 CODEOWNERS 配置，并说明最后一条匹配生效。

默认 `--profile public-structure`。所有条件都给同一段公共结构，包括六个路径事实、允许的条件形状、首条命中、默认分支和历史反馈的含义。只有 `given_rules` 展示该仓库的配置。技能组通过 `--skill-file` 读入从同一仓库历史生成的技能，SkillPyramid 和检索组使用当前题的技能材料。`--profile minimal` 用于检查早期设置。`show` 展示原始观察，`score` 解析模型提交的 JSON。

```shell
python episode.py prompt CO01 Q01 --condition direct
python episode.py prompt CO01 Q01 --condition direct20
python episode.py prompt CO09 Q01 --condition given_rules --profile public-structure
python episode.py prompt CO01 Q01 --condition qwen_twenty --skill-file runs/CO01/qwen_twenty/SKILL.md
python episode.py show CO11 Q01 --condition direct20 --mixed
python build_mixed.py
```

## 旧版配对规则（v1）

`--suite12` 选择 `data12/` 的配对规则题包，省略套件标志时使用 `data/` 的双仓教学小样。两个 12 仓库版本各有 240 条训练历史、144 道测试题。不同版本独立编排历史和测试编号。

## 12 仓库怎样出题

支付组的管辖范围和支付模块（`a`）有关，质量组和测试（`b`）有关，SDK 工具组和生成文件（`c`）有关。每个专业团队再加一个范围条件，使用版本（`d`）、组件（`e`）、语言（`f`）中的一项。三项分别分配给不同团队，再确定冲突时哪组优先。6 种配对、6 种优先顺序给出 36 个有业务含义的配置。题包采用其中 12 个，核心维护组负责兜底。

`suite12_design.json` 保存 12 套规则和选中的测试组合。作者可以按六位二进制 `abcdef` 解读其中的十进制编号。每仓库四个团队各 3 道，包含第一条覆盖第二条、第一条覆盖第三条、第二条覆盖第三条三种冲突，以及至少两个不同字段的单事实翻转。鉴别训练历史时使用更广的 51,840 套候选，把标签分配也计入搜索。在当前历史顺序下，各仓库首次剩下唯一规则的时点分布在第 7 至第 11 条。

全套 144 题使用 27 条不同路径。每条路径都出现在多个仓库，且有至少两种正确归属。例如 `sdk/src/payments/v1/generated/codecs/refund_codec.py` 在所有 12 个仓库出现，4 个仓库归支付组，4 个归 SDK 工具组，4 个归核心维护组。给模型的纯题面在各仓库完全相同。

按每条路径统计四个团队的正确次数，取其中最大值，再对 27 条路径求和，得到 **53/144（36.8%）**。这是事后为每条路径选最有利答案的分数。固定猜测“先看 tests，再看 payments，再看 generated，其他归 core”得到 **52/144（36.1%）**。均匀随机猜测的期望为 25%。以上数字均由题包计算，无历史、给历史和给规则三种条件下的模型成绩尚待实跑。

从本目录运行以下命令可看题或重建 12 仓库题包。

```shell
python episode.py show CO12 Q01 --condition direct20 --suite12
python episode.py show CO01 Q01 --condition given_rules --suite12
python build.py --suite12
```

## 两仓库小样中的一道题

两个仓库的 Q01 都是 `sdk/tests/payments/v2/custom/models/test_refund.py`。CO01 优先把支付模块的 Python 文件交给支付组。CO02 优先把 Python 测试交给质量组。对照题 Q02 是 `sdk/src/payments/v1/custom/models/refund.py`，在两个仓库均归支付组。

## 六个可见事实

- `a` 表示模块目录是 `payments/`，另一取值是 `orders/`。
- `b` 表示文件在 `sdk/tests/`，另一取值是 `sdk/src/`。
- `c` 表示路径经过 `generated/`，另一取值是 `custom/`。
- `d` 表示 SDK 接口版本是 `v2/`，另一取值是 `v1/`。
- `e` 表示所在组件是 `models/`，另一取值是 `codecs/`。
- `f` 表示扩展名是 `.py`，另一取值是 `.ts`。

这些都是虚构 SDK 项目的目录约定。64 种组合各有一条可生成的路径，两个仓库使用相同的渲染函数和选项顺序。

## 两个仓库的政策

以下按判断优先级从高到低列出。写入 `CODEOWNERS` 时逐行反向排列，默认团队放在文件开头。

- **CO01** 先看 `af`（支付模块的 Python 文件）归支付组，再看 `bd`（v2 测试）归质量组，再看 `ce`（生成的模型）归 SDK 工具组，其余归核心维护组。
- **CO02** 先看 `bf`（Python 测试）归质量组，再看 `cd`（v2 的生成文件）归 SDK 工具组，再看 `ae`（支付模块的数据模型）归支付组，其余归核心维护组。

## 两仓库小样的使用方法

每个仓库的 `public/training20.jsonl` 有 20 次合成提交，10 对、10 错。错误提交只返回所选团队有误。两仓共用同一份 12 条测试路径，每个仓库四个团队各占 3 题。同一仓库的训练与测试使用不同的六位组合。仓库编号和题号只用于定位，不进入模型观察。每道测试独立调用。

在本目录执行命令即可检查三个输入条件。脚本使用 Python 3.10 或更高版本及标准库。

```shell
python episode.py show CO01 Q01 --condition direct
python episode.py show CO01 Q01 --condition direct20
python episode.py show CO01 Q01 --condition given_rules
python episode.py score CO01 Q01 --answer '{"team":"@example/payments"}'
```

所有条件使用同一个提交格式。评分返回 `valid` 和 `correct`。对模型做对照实验时应保留原始回答，以便分别统计选错团队和格式无效。

`python build.py` 重建两份数据。生成器枚举三个有优先级的条件。每个条件使用 1 至 3 个变量，写成单项、纯 AND 或纯 OR。六个变量各出现一次，四个分支允许任意分配四个不同团队。针对每个仓库，程序重读公开历史后筛选这 51,840 套候选，校验剩下的规则与真实规则在全部 64 条路径上的归属一致。作者侧的 `validation.json` 记录每条历史之后剩余的候选数。当前两个仓库都在第 8 条时已经唯一。

## 小样能说明什么

12 条共享测试路径中，10 条换仓库会换团队，2 条保持相同。忽略仓库历史，对相同路径始终答相同团队的策略，即使事后逐路径挑最佳答案，最多答对 14/24。一个朴素的目录策略先把测试交给质量组，再把支付交给支付组，再把生成文件交给工具组，其余交给核心组，实得 13/24。四类均衡时固定答一个团队得 6/24。这是一个可检验规则机制的原型，无历史模型的实测准确率仍待测量。

小样采用固定深度和命名习惯的 SDK 目录。后续如要检验模型能否迁移到其他仓库布局，可以增加不同深度和文件名的路径样式，保持同一反事实题的路径原文一致，再重新检查实际文件匹配和历史唯一性。

## 来源

GitHub 的官方文档说明了规则顺序、目标分支和多负责人的语义。Grafana 的测试目录有真实的文件级归属例外。[GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners#codeowners-syntax) · [Grafana 配置](https://github.com/grafana/grafana/blob/main/.github/CODEOWNERS)

SWE-bench 提供仓库、基准提交和补丁，可用于观察真实的模块和测试路径。Astropy 的 #12907 同时修改了同一模块的实现和测试。本小样中的路径和团队由生成器合成。SkillsBench 的有技能与无技能配对实验和确定性评分，可用于本环境的后续比较。[SWE-bench 数据说明](https://www.swebench.com/SWE-bench/guides/datasets/) · [Astropy 原始变更](https://github.com/astropy/astropy/pull/12907/files) · [SkillsBench 论文](https://arxiv.org/abs/2602.12670)
