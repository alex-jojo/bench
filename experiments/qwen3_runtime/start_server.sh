#!/bin/bash
set -euo pipefail
repo_root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd -P)
. "$repo_root/experiments/qwen3_runtime/runtime_env.sh"
cd "$repo_root"
if [ -z "${BENCH_GPU_INDEX:-}" ]; then
    export CUDA_VISIBLE_DEVICES=GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8
fi
export CUDA_DEVICE_ORDER=PCI_BUS_ID
export HF_HOME="$storage/cache/huggingface"
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export HF_HUB_DISABLE_TELEMETRY=1
export TOKENIZERS_PARALLELISM=false
export TORCH_HOME="$storage/cache/torch"
export TORCHINDUCTOR_CACHE_DIR="$storage/cache/torchinductor"
export TRITON_CACHE_DIR="$storage/cache/triton"
export CUDA_CACHE_PATH="$storage/cache/cuda"
export OMP_NUM_THREADS=4
export MKL_NUM_THREADS=4
mkdir -p "$CUDA_CACHE_PATH"
exec "$bench_python" -u experiments/qwen3_runtime/serve_qwen3.py --port 18008 --max-model-len 16384
