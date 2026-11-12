#!/bin/sh
set -eu
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
repo_root=$(dirname -- "$script_dir")
. "$repo_root/qwen3_runtime/runtime_env.sh"
export PIP_CACHE_DIR="$XDG_CACHE_HOME/pip"
export HF_HOME="$XDG_CACHE_HOME/huggingface"
action=audit
if [ "$#" -gt 0 ]; then action="$1"; shift; fi
case "$action" in
 audit) exec "$bench_python" "$script_dir/bench.py" audit "$@" ;;
 test) exec "$bench_python" -m unittest discover -s "$script_dir/tests" -t "$repo_root" -p test_shared_environment.py -v "$@" ;;
 show) exec "$bench_python" "$script_dir/bench.py" show "$@" ;;
 tools) exec "$bench_python" "$script_dir/bench.py" tools "$@" ;;
 serve) exec "$bench_python" "$script_dir/bench.py" serve "$@" ;;
 score) exec "$bench_python" "$script_dir/bench.py" score "$@" ;;
 run) exec "$bench_python" "$script_dir/run_agent.py" "$@" ;;
 *) printf '%s\n' 'Use audit, test, show, tools, serve, score or run' >&2; exit 2 ;;
esac
