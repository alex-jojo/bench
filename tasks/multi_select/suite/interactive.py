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


def opening(instance, case_id, condition, skill=None):
    env = Env(instance)
    case = next((q for q in env.tests if q['id'] == case_id), None)
    if case is None:
        raise ValueError(f'Unknown test case: {case_id}')
    return env.case_opening(case, condition, reference(env, condition, skill), show_step_rewards=False)
