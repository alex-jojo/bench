"""Classify native creator output errors separately from shared run failures."""
from skill_experiments.model import IncompleteSkill


def create_case_skill(api, **kwargs):
    try:
        return api.skill_create(**kwargs)
    except RuntimeError as exc:
        # The pinned upstream parser uses RuntimeError for malformed final text.
        if str(exc).startswith("Skill creation output must include NAME and CONTENT sections"):
            raise IncompleteSkill(str(exc)) from exc
        raise
