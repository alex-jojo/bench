> 历史部署/实验说明：保留原文供复现。当前一步任务、M01-DANY 截止时间定义和运行入口以仓库根目录 README.md 为准。

# 服务器 Anaconda cll 环境

代码位于 `/home/chenzhipeng/cll`。
本实验的数据、结果、缓存、临时文件和大日志位于 `/media/chenzhipeng/cll/email_classification_env`。
服务器已存在 Anaconda 环境 `/home/chenzhipeng/anaconda3/envs/cll`，直接复用。

```bash
cd /home/chenzhipeng/cll
source /home/chenzhipeng/anaconda3/etc/profile.d/conda.sh
conda activate cll
which python
# /home/chenzhipeng/anaconda3/envs/cll/bin/python
```

模型服务和 ReAct 脚本会激活该环境，并将缓存放在大容量盘。
模型服务仅使用物理 GPU 索引 8。
模型入口 `/media/chenzhipeng/cll/email_classification_env/models/Qwen3-4B` 软链接只读复用公共目录原版 Qwen3-4B，避免复制权重。

模型服务启动命令（若已运行，无需重复启动）：

```bash
cd /home/chenzhipeng/cll
./qwen3_runtime/start_server.sh
```

服务地址是 `http://127.0.0.1:18008/v1`，健康检查是 `/health`。
ReAct 实际试跑命令：

```bash
cd /home/chenzhipeng/cll/email_classification_env
./run_react.sh --policy-mode given --limit 3 --out runs/qwen3_react_given_3_manual
```

每次输出目录需使用新名称。`given` 会明确提供政策，适合检查模型和工具能否正常交互；不能把此条件的分数当成规则归纳能力。

ReAct 的执行循环由 `react_qwen.py` 实现：Qwen 生成简短决策说明与工具动作，程序执行工具，把实际 Observation 返回 Qwen，直到完成或用尽预算。无需额外训练 ReAct 模型。
