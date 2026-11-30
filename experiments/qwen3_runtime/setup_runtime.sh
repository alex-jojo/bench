#!/bin/bash
set -euo pipefail
repo_root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd -P)
. "$repo_root/experiments/qwen3_runtime/runtime_env.sh"
export PIP_CACHE_DIR="$storage/cache/pip"
export CONDA_PKGS_DIRS="$storage/conda_pkgs"
if [ -z "${BENCH_PYTHON:-}${CONDA_PREFIX:-}${VIRTUAL_ENV:-}" ] && [ ! -x "$repo_root/.venv/bin/python" ] && command -v conda >/dev/null; then
    source "$(conda info --base)/etc/profile.d/conda.sh"
    conda activate cll || { conda create --name cll python=3.10 pip -y && conda activate cll; }
    bench_python="$CONDA_PREFIX/bin/python"
fi
"$bench_python" - <<'PY'
import sys, torch, transformers, accelerate, safetensors
from transformers import AutoTokenizer, AutoModelForCausalLM
print('Python environment:', sys.prefix)
print('torch:', torch.__version__, 'CUDA:', torch.version.cuda)
print('transformers:', transformers.__version__)
print('accelerate:', accelerate.__version__)
print('safetensors:', safetensors.__version__)
PY
