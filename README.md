# bench

邮件优先级分类实验的源码仓库。默认任务是一封邮件、一个独立的一步 episode：初始 Observation 包含完整邮件，只调用一次模型，只允许 `submit_priority`，提交后自动结束。错误或未完成输出保留原样，不重试、不补造答案。

## 文件结构

- `email_classification_env/`：环境、模型适配、数据构建、实验执行脚本和离线测试。
- `email_classification_env/one_step_mail.py`：当前默认的一步入口。
- `email_classification_env/policies/m01_dany.md`：当前固定政策的原始变量定义及有序规则表述。
- `qwen3_runtime/`：本地 Qwen3-4B 服务源码和现有服务器包装脚本。
- `qwen3_runtime/requirements.txt`：现有 Anaconda `cll` 环境中四项模型依赖的版本记录。

本仓库只收录源码、测试和必要文档。模型权重、数据目录、实验结果、原始模型响应、缓存、日志、压缩包、部署记录及机器进程状态均不提交。原始实验及冻结输入仍在原存储目录，未移动、删除或重跑。

## 当前政策与历史版本

按顺序匹配：`abc -> P0`；否则 `ab OR d -> P1`；否则 `a OR b -> P2`；其余 `P3`。

`a` 为服务故障，`b` 为客户业务受影响，`c` 为没有可用替代方案，`d` 为存在明确截止时间；剩余多少小时不参与分级。`e`（高管发件）和 `f`（紧急措辞）不参与规则。完整默认表述见 [m01_dany.md](email_classification_env/policies/m01_dany.md)。

`build_data.py`、早期校准脚本和原有 README 中保留了旧的 24 小时阈值政策及批量/两步实验。它们用于历史复现，不能作为当前 M01-DANY 的默认说明。`policies/m01_dany_plain_chinese_v1.md` 是历史诊断改写。

`learn_*` 等早期 prompt 归纳是探索记录；后续明确授权的规则、direct20、旧 skill、新 skill 条件也分别保留执行代码。不要把探索方法当作用户已定义的 skill 提取方法，不混合条件或版本。

## 环境与离线检查

分类环境与环境测试只需要 Python 3.10+ 标准库。服务器继续复用 `/home/chenzhipeng/anaconda3/envs/cll`，不创建其他虚拟环境。

以下命令生成独立的旧政策测试夹具并运行环境测试；不调用模型、不生成真实轨迹：

```bash
source /home/chenzhipeng/anaconda3/etc/profile.d/conda.sh
conda activate cll
cd /home/chenzhipeng/cll/bench/email_classification_env
export TMPDIR=/media/chenzhipeng/cll/email_classification_env/tmp
export PYTHONPYCACHEPREFIX=/media/chenzhipeng/cll/email_classification_env/cache/pycache
python build_data.py --out data
python -m unittest discover -s . -p 'test_*.py' -v
```

`data/` 是被忽略的生成目录。不要将旧测试夹具当作当前 M01-DANY 数据，也不要用此命令覆盖已有实验数据。

## 当前实验入口

```bash
python one_step_mail.py --help
python run_m01_direct20_thinking30.py --help
python run_m01_thinking_baseline30.py --help
python run_m01_thinking_skill_comparison30.py --help
```

当前 M01-DANY 运行必须通过 `--task-instruction` 传入对应数据集的 `public/instruction.md`，避免混入旧的 24 小时说明。单题输入只包含一封邮件，答案仅用于离线评分。

服务器现有数据和实验位于 `/media/chenzhipeng/cll/email_classification_env/`。包装脚本和部分实验脚本仍保留原部署路径 `/home/chenzhipeng/cll/`；本次整理保持实验与模型逻辑不变，仅规范文本换行。直接在此仓库执行时使用 Python 入口和明确的数据、输出参数。其他机器复用前需调整服务器路径。

现有 Qwen 服务使用 `http://127.0.0.1:18008/v1`，仅限物理 GPU 8。公共权重只读复用，不写入仓库。整理仓库不会启动或改变服务。

## GitHub 提交

仓库名称为 `bench`，与旧的 `gradalign` Git 历史独立。新仓库未设置远程地址；源码已暂存供审阅，尚未 commit 或 push。确认 GitHub 上的目标仓库后，为本仓库设置其远程地址再提交。
