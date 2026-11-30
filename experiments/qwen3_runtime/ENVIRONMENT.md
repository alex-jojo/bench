# Local Qwen3-4B runtime

Run from the repository root. Place weights at `storage/models/Qwen3-4B` or link a read-only model directory there. Caches and temporary files live under `storage/cache` and `storage/tmp`. Set `BENCH_PYTHON` to select the interpreter. Dependencies are pinned in `requirements.txt`.

```bash
export BENCH_PYTHON="$(command -v python)"
./qwen3_runtime/setup_runtime.sh
```

The original server used physical GPU 8. Check `nvidia-smi` and set `BENCH_GPU_INDEX` for your host. The example uses GPU 0. Reuse an existing endpoint when one is running.

```bash
export BENCH_GPU_INDEX=0
./qwen3_runtime/start_server.sh
```

For 32K-context experiments use a service with 16K output capacity and configure the matching port, physical GPU and UUID. Use a fresh state file for each startup.

```bash
mkdir -p storage/runtime
python tasks/state_prediction/board/source/serve_gpu8.py --port 18008 --max-model-len 32768 \
  --max-output-tokens 16384 --state-file storage/runtime/service-new.json
```

The example serves `http://127.0.0.1:18008/v1` with a `/health` endpoint. A sample ReAct run follows.

```bash
./email_classification_env/run_react.sh --policy-mode given --limit 3 --out results/qwen3_react_given_3_manual
```

Use a fresh output directory. The `given` condition supplies the policy and measures model/tool execution with those rules available.

In `react_qwen.py`, Qwen proposes the next action and the environment returns the observed result. The loop stops at completion or budget exhaustion. It requires no additional ReAct model training.
