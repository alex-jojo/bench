"""Export held-out tool interactions in each family's public history layout."""
from skill_experiments.adapters import review_initial
from skill_experiments.model import json_object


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
    if instance.startswith(('MR', 'OL')):
        from multi_select.chat_history import transcript
        from multi_select.structured_history import structured_record
        if messages is None:
            raise ValueError('Export requires the recorded conversation')
        chat = transcript(case['id'], messages, steps, success)
        return structured_record(instance, chat, source='model_interaction')
    record['source'] = 'model_interaction'
    outcome = {'task_success': success}
    initial = case['initial']
    if instance.startswith('PR'):
        initial = review_initial(case)
        outcome['termination_reason'] = result['termination_reason']
    return {**record, 'task_id': case['id'], 'initial': initial, 'outcome': outcome}
