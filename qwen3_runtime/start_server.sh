#!/bin/bash
set -euo pipefail
cd /home/chenzhipeng/cll
storage=/media/chenzhipeng/cll/email_classification_env
source /home/chenzhipeng/anaconda3/etc/profile.d/conda.sh
conda activate /home/chenzhipeng/anaconda3/envs/cll
export CUDA_VISIBLE_DEVICES=GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8
export CUDA_DEVICE_ORDER=PCI_BUS_ID
export TMPDIR="$storage/tmp"
export XDG_CACHE_HOME="$storage/cache"
export PYTHONPYCACHEPREFIX="$storage/cache/pycache"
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
export PYTHONUTF8=1
mkdir -p "$TMPDIR" qwen3_runtime/logs "$CUDA_CACHE_PATH"
exec "$CONDA_PREFIX/bin/python" -u qwen3_runtime/serve_qwen3.py --port 18008 --max-model-len 16384
