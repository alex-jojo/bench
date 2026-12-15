"""Render the native opening of an interactive test case."""
from experiments.four_systems.experiment import Env


def reference(env, condition, skill):
    if (condition == 'skill') != (skill is not None):
        raise ValueError('Use --condition skill together with --skill-file.')
    if condition == 'given_rules':
        return env.rules()
    if skill is not None and not skill.strip():
        raise ValueError('Expected a nonempty skill file.')
    return skill or ''


def opening(instance, case_id, condition, skill=None, *, expanded_letter=False):
    if expanded_letter and instance.startswith("OL"):
        from experiments.four_systems.ol_v1_id_only import OriginalLetter
        env = OriginalLetter(instance)
    else:
        env = Env(instance)
    case = env.test_case(case_id)
    return env.case_opening(case, condition, reference(env, condition, skill), show_step_rewards=False)
