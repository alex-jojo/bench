"""Prepare Qwen skills and downstream test prompts for the three non-Boolean families."""
from . import bool_skills


def main():
    bool_skills.main(families=True)


if __name__ == "__main__":
    main()
