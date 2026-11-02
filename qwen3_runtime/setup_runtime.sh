#!/bin/bash
set -euo pipefail
cd /home/chenzhipeng/cll
storage=/media/chenzhipeng/cll/email_classification_env
export TMPDIR="$storage/tmp"
export XDG_CACHE_HOME="$storage/cache"
export PIP_CACHE_DIR="$storage/cache/pip"
export CONDA_PKGS_DIRS="$storage/conda_pkgs"
export PYTHONPYCACHEPREFIX="$storage/cache/pycache"
export PYTHONUTF8=1
source /home/chenzhipeng/anaconda3/etc/profile.d/conda.sh
if [ ! -x /home/chenzhipeng/anaconda3/envs/cll/bin/python ]; then
    conda create --name cll python=3.10 pip -y
fi
conda activate /home/chenzhipeng/anaconda3/envs/cll
python - <<'PY'
import sys, torch, transformers, accelerate, safetensors
from transformers import AutoTokenizer, AutoModelForCausalLM
print('Anaconda environment:', sys.prefix)
print('torch:', torch.__version__, 'CUDA:', torch.version.cuda)
print('transformers:', transformers.__version__)
print('accelerate:', accelerate.__version__)
print('safetensors:', safetensors.__version__)
PY
