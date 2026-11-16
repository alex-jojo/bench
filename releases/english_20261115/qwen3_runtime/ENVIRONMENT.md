# Qwen3-4B 本地运行环境

从仓库根目录运行。将本地权重放在 `storage/models/Qwen3-4B`，可链接到只读模型目录。缓存及临时文件位于 `storage/cache` 和 `storage/tmp`。解释器可由 `BENCH_PYTHON` 指定，依赖版本见同目录 `requirements.txt`。

```bash
export BENCH_PYTHON="$(command -v python)"
./qwen3_runtime/setup_runtime.sh
```

原服务器默认使用现有的 GPU 8 配置。其他机器使用 `nvidia-smi` 确认目标物理索引后设置 `BENCH_GPU_INDEX`。以下示例选择 GPU 0；在已运行服务的机器上复用相应端点。

```bash
export BENCH_GPU_INDEX=0
./qwen3_runtime/start_server.sh
```

对于需要 32K 上下文的共享实验，使用支持 16K 输出的服务入口，并填写相符的端口、物理 GPU 和 UUID。为每次启动选择新的状态文件。

```bash
mkdir -p storage/runtime
python state_prediction_env/serve_gpu8.py --port 18008 --max-model-len 32768 \
  --max-output-tokens 16384 --state-file storage/runtime/service-new.json
```

服务地址是 `http://127.0.0.1:18008/v1`，健康检查是 `/health`。
ReAct 实际试跑命令：

```bash
./email_classification_env/run_react.sh --policy-mode given --limit 3 --out results/qwen3_react_given_3_manual
```

每次输出目录需使用新名称。`given` 会明确提供政策，适合检查模型和工具能否正常交互；不能把此条件的分数当成规则归纳能力。

ReAct 的执行循环由 `react_qwen.py` 实现：Qwen 生成简短决策说明与工具动作，程序执行工具，把实际 Observation 返回 Qwen，直到完成或用尽预算。无需额外训练 ReAct 模型。
