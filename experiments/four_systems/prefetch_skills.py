"""Command entry point for the protocol-specific prefetch skills worker."""
import sys
from pathlib import Path

# Keep the local experiment module first when loading the shared worker.
sys.path.insert(1, str(Path(__file__).resolve().parents[1]))
from _workers.prefetch_skills import forward_position, instance, main, occupancy, one, publish, run_cli, tasks


if __name__ == "__main__":
    run_cli()
