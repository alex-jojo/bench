#!/bin/sh
set -eu
cll_root=/home/chenzhipeng/cll
cd "$cll_root/email_classification_env"
case "$(pwd -P)" in "$cll_root"/*) ;; *) printf '%s\n' 'Project escaped cll' >&2; exit 2;; esac
export TMPDIR="$cll_root/.tmp"
export XDG_CACHE_HOME="$cll_root/.cache"
export PYTHONPYCACHEPREFIX="$cll_root/.cache/pycache"
export PIP_CACHE_DIR="$cll_root/.cache/pip"
export HF_HOME="$cll_root/.cache/huggingface"
export PYTHONUTF8=1
mkdir -p "$TMPDIR" "$XDG_CACHE_HOME"
action=audit
if [ "$#" -gt 0 ]; then action="$1"; shift; fi
case "$action" in
 audit) exec python3 bench.py audit "$@" ;;
 test) exec python3 -m unittest discover -s . -p test_environment.py -v "$@" ;;
 show) exec python3 bench.py show "$@" ;;
 tools) exec python3 bench.py tools "$@" ;;
 serve) exec python3 bench.py serve "$@" ;;
 score) exec python3 bench.py score "$@" ;;
 run) exec python3 run_agent.py "$@" ;;
 *) printf '%s\n' 'Use audit, test, show, tools, serve, score or run' >&2; exit 2 ;;
esac
