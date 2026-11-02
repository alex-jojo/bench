#!/bin/bash
set -euo pipefail
cd /home/chenzhipeng/cll/email_classification_env
storage=/media/chenzhipeng/cll/email_classification_env
source /home/chenzhipeng/anaconda3/etc/profile.d/conda.sh
conda activate /home/chenzhipeng/anaconda3/envs/cll
export TMPDIR="$storage/tmp"
export XDG_CACHE_HOME="$storage/cache"
export PYTHONPYCACHEPREFIX="$storage/cache/pycache"
export PYTHONUTF8=1
exec "$CONDA_PREFIX/bin/python" one_step_mail.py "$@"
