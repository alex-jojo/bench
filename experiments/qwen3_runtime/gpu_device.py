"""Select one physical GPU and keep service identity consistent with nvidia-smi."""
import os
import subprocess


def select_gpu(default_devices):
    visible = os.environ.get("CUDA_VISIBLE_DEVICES")
    requested = os.environ.get("BENCH_GPU_INDEX")
    if requested is None:
        if visible not in default_devices:
            raise ValueError("Select a configured GPU by UUID or set BENCH_GPU_INDEX")
        return default_devices[visible], visible

    index = int(requested)
    if index < 0:
        raise ValueError("BENCH_GPU_INDEX must be a non-negative physical index")
    uuid = subprocess.check_output(
        ["nvidia-smi", "-i", str(index), "--query-gpu=uuid", "--format=csv,noheader"],
        text=True,
    ).strip()
    if not uuid.startswith("GPU-") or len(uuid.splitlines()) != 1:
        raise ValueError("Could not identify the requested physical GPU")
    if visible is not None and visible not in (str(index), uuid):
        raise ValueError("BENCH_GPU_INDEX conflicts with CUDA_VISIBLE_DEVICES")
    os.environ["CUDA_VISIBLE_DEVICES"] = uuid
    return index, uuid
