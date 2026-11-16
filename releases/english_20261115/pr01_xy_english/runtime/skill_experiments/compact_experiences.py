"""Public-only projection; no author policy, test question or answer access."""
import json

CHECKS = tuple('ABCDEFXY')


def project(rows):
    output = []
    for row in rows:
        first = {c: None for c in CHECKS}
        for step in row['steps']:
            action, event = step['action'], step['observation']
            obs = event['observation']
            if action['tool'] != 'inspect' or obs.get('ok') is not True:
                continue
            c = action['arguments']['check_id']
            assert c == obs['check_id'] and c in first
            if first[c] is None:
                reward = event['reward']
                assert type(reward) is int and reward in (0, 1)
                first[c] = reward
        output.append({'trajectory_id': row['id'], 'profile': row['initial']['application']['profile'],
                       'first_successful_inspection_reward': first})
    return output


def compact_experiences(rows):
    header = ('The following are compact observations from the same 20 independent training sessions.\n'
              'For each check, the recorded value is its first successful inspection reward in that session: '
              '1 means applicable; 0 means inapplicable; null means unobserved. '
              'Repeated inspections are omitted, and state resets between trajectories. '
              'Material defects do not cancel applicability reward. These are historical training rewards; '
              'live test rewards remain hidden.\n'
              'The fixed policy has one Boolean applicability function per check. Each function depends '
              'on at most two of the five public profile attributes, independent of identifiers, material '
              'quality and action order, as stated in the original training request.\n')
    return header + '\n'.join(json.dumps(row, ensure_ascii=False, separators=(',', ':')) for row in project(rows)) + '\n'
