#!/bin/bash
set -euo pipefail
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
repo_root=$(CDPATH= cd -- "$script_dir/../../../.." && pwd -P)
. "$repo_root/experiments/qwen3_runtime/runtime_env.sh"
exec "$bench_python" "$script_dir/one_step_mail.py" "$@"
