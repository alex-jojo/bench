#!/bin/bash
set -euo pipefail
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
repo_root=$(dirname -- "$script_dir")
. "$repo_root/qwen3_runtime/runtime_env.sh"
export HF_HOME="$XDG_CACHE_HOME/huggingface"
exec "$bench_python" "$script_dir/react_qwen.py" "$@"
