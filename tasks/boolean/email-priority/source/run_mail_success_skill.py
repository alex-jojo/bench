"""Run the current 144-question mail benchmark from a checkout."""
from pathlib import Path
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[4]
    sys.path.insert(0, str(root))
    from skill_experiments.__main__ import main
    main(default_config=root / "experiments/skill_experiments/configs/mail_mixed.json", default_conditions=["trace2skill"])
