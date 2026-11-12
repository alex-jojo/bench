#!/bin/bash
set -euo pipefail
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
repo_root=$(dirname -- "$script_dir")
. "$repo_root/qwen3_runtime/runtime_env.sh"
exec "$bench_python" "$script_dir/one_step_mail.py" "$@"
