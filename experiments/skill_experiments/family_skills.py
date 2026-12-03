"""Prepare skills and downstream test prompts for all four benchmark families."""
from . import bool_skills


def main():
    bool_skills.main(families=True)


if __name__ == "__main__":
    main()
