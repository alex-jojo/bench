"""Export held-out tool interactions in each family's public history layout."""
from skill_experiments.adapters import review_initial
from skill_experiments.model import json_object
from onboarding_letter_env.core import public_order


def trajectory(instance, case, log, result, *, messages=None):
    success = result['exact']
    if type(success) is not bool:
        raise ValueError('A completed, graded episode is required')
    steps = []
    for turn in log:
        action = turn['action'] if turn['usable'] else None
        if action is not None:
            # Only PR accepts Markdown-fenced tool calls. Preserve other malformed
            # replies verbatim so their rejection can be reproduced from the record.
            if instance.startswith('PR') or action.lstrip().startswith('{'):
                try:
                    action = json_object(action)
                except ValueError:
                    pass
        steps.append({'action': action, 'observation': {**turn['event'], 'reward': turn['reward']}})

    record = {'id': case['id'], 'steps': steps}
    if instance.startswith('MR'):
        from meeting_room_env.transcript import transcript
        if messages is None:
            raise ValueError('MR export requires the recorded conversation')
        return transcript(case['id'], messages, steps, success)
    record['source'] = 'model_interaction'
    if instance.startswith('OL'):
        return {**record, 'work_order': public_order(case), 'task_success': success}
    outcome = {'task_success': success}
    initial = case['initial']
    if instance.startswith('PR'):
        initial = review_initial(case)
        outcome['termination_reason'] = result['termination_reason']
    return {**record, 'task_id': case['id'], 'initial': initial, 'outcome': outcome}
