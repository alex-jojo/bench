"""Run native per-question SkillPyramid on the current mail suite."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from offline_skill_pyramid.mail import main
    main(default_seeds="optimizer")
