# Sourced by launchers after they determine repo_root.
storage="$repo_root/storage"
if [ -n "${BENCH_PYTHON:-}" ]; then
    bench_python=$BENCH_PYTHON
elif [ -x "$repo_root/.venv/bin/python" ]; then
    bench_python="$repo_root/.venv/bin/python"
else
    bench_python=$(command -v python || command -v python3)
fi
export TMPDIR="$storage/tmp"
export XDG_CACHE_HOME="$storage/cache"
export PYTHONPYCACHEPREFIX="$XDG_CACHE_HOME/pycache"
export PYTHONUTF8=1
mkdir -p "$TMPDIR" "$XDG_CACHE_HOME"
