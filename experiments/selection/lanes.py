"""Command entry point for the protocol-specific lanes worker."""
import sys
from pathlib import Path

# Keep the local experiment module first when loading the shared worker.
sys.path.insert(1, str(Path(__file__).resolve().parents[1]))
from _workers.lanes import launch, run_cli, work


if __name__ == "__main__":
    run_cli()
