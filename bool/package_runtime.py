"""Build the Boolean evaluation runtime from one Git revision."""
import argparse
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
PATHS = (
    "bool", "skill_experiments", "skillopt_bench", "order_checkout_env", "email_classification_env",
    "code_review_routing_pilot", "hotel_booking_env", "offline_skill_pyramid",
    "qwen3_runtime", "storage", "experiments", "workflow_dependency_env",
    "state_prediction_env", "pr01_xy_english", "parallel_review_env",
    # The retrieval helper imports the workflow action parser through this package.
    "report_refresh_env/__init__.py", "report_refresh_env/adapter.py",
    "report_refresh_env/core.py", "report_refresh_env/protocol.py",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Output .tar.gz path")
    parser.add_argument("--ref", default="HEAD", help="Git revision to package")
    args = parser.parse_args()
    # Preserve the published layout when packaging an older revision.
    catalog_paths = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "--name-only", args.ref, "--",
         "evaluation", "tasks", "baselines", "skills"],
        text=True,
    ).splitlines()
    subprocess.run(
        ["git", "-C", str(ROOT), "archive", "--format=tar.gz",
         "-o", str(args.output.resolve()), args.ref, "--", *PATHS, *catalog_paths],
        check=True,
    )


if __name__ == "__main__":
    main()
