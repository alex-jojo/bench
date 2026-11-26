"""Configurable single-use CPU workshop; shared by history and test execution.

This backend implements the approved twelve-instance AND family. It has no
network or model dependency. Backend configuration and task fixtures are private.
"""
from copy import deepcopy
from .english import skill_text
from report_refresh_env.core import parse_action
from report_refresh_env.protocol import ACTION_INSTRUCTION, INSPECT_DESCRIPTION, messages as work_order_messages, resources
from collections import deque
import hashlib
import json

NODES = tuple('ABCDEFGH')
TOOLS = dict(zip(NODES, ('treat_core', 'form_core', 'activate_joint', 'shape_joint',
                        'assemble_unit', 'calibrate_bench', 'tune_unit', 'package_unit')))
TOOL_NODE = {v: k for k, v in TOOLS.items()}
ALL_TOOLS = tuple(sorted(TOOL_NODE)) + ('inspect', 'deliver', 'finish_work_order')
OUTPUTS = dict(zip(NODES, ('treated core output', 'formed core output', 'activated joint output',
                          'shaped joint output', 'assembly-station output', 'calibrated fixture output',
                          'tuning-station output', 'packaging-station output')))
PRODUCT_CODES = {'D': 'product-solis', 'E': 'product-luma', 'F': 'product-vela', 'G': 'product-nova',
                 'V': 'product-orion', 'I': 'delivered'}
DESCRIPTIONS = {
    'treat_core': 'Run the core-treatment station to produce its treated core output.',
    'form_core': 'Run the core-forming station to produce its formed core output.',
    'activate_joint': 'Run the joint-activation station to produce its activated joint output.',
    'shape_joint': 'Run the joint-shaping station to produce its shaped joint output.',
    'assemble_unit': 'Run the assembly station to produce its assembly-station output.',
    'calibrate_bench': 'Run fixture calibration to produce its calibrated fixture output.',
    'tune_unit': 'Run the tuning station to produce its tuning-station output.',
    'package_unit': 'Run the packaging station to produce its packaging-station output.',
    'inspect': INSPECT_DESCRIPTION,
    'deliver': 'Submit the current product for delivery acceptance and end the work order.',
    'finish_work_order': 'Submit the stated local or product target for acceptance and end the work order.',
}

COMMON_INSTRUCTIONS = '''Complete the work order using the fewest calls, including submission. All outputs named in starting_stock are available on the supplied workpiece before your first action.

Each processing tool requires all of its inputs and names the output it produces. Reuse supplied and completed outputs. A local order requires the named output. A product or delivery order requires all outputs in its acceptance rule. These rules are fixed within this instance. Perform only the missing processing needed for the requested deliverable. Independent legal operations may be reordered.

Processing is single-use. Repeating a completed operation or processing with a missing prerequisite permanently scraps the only workpiece and ends the order. Every attempted action costs one call. Applied processing costs one work unit. With no work units left, a processing attempt has no effect. Successful processing and inspection report available_outputs. Inspection also reports the operations completed on this order. Inspection and submission cost zero work units. Use the specified submission tool when the workpiece meets the target. Submission ends the order.'''

SYSTEM = COMMON_INSTRUCTIONS + ACTION_INSTRUCTION


def shuffled(items, key):
    return sorted(items, key=lambda value: hashlib.sha256((key + ':' + value).encode()).hexdigest())


def tool_schema(name):
    return {'type': 'function', 'function': {'name': name, 'description': DESCRIPTIONS[name],
        'parameters': {'type': 'object', 'properties': {'work_order_id': {'type': 'string'}},
                       'required': ['work_order_id'], 'additionalProperties': False}}}


def required(config, goal):
    if goal.startswith('local:'):
        node = goal.split(':')[1]
        if node not in NODES:
            raise ValueError('Unknown local output')
        return {node}
    return set(config['goals'][goal])


def needed_outputs(config, initial, goal):
    present = set(initial)
    result = set()
    todo = list(required(config, goal) - present)
    while todo:
        n = todo.pop()
        if n in present or n in result:
            continue
        result.add(n)
        todo.extend(config['rule'][n])
    return result


def shortest_plan(config, initial, goal):
    need = required(config, goal)
    queue = deque([(frozenset(initial), [])]); seen = {frozenset(initial)}
    while queue:
        state, actions = queue.popleft()
        if need <= state:
            return actions + ['S']
        for n in NODES:
            if n in state or not set(config['rule'][n]) <= state:
                continue
            next_state = state | {n}
            if next_state not in seen:
                seen.add(next_state); queue.append((next_state, actions + [n]))
    raise ValueError('No feasible plan')


def goal_description(goal):
    if goal.startswith('local:'):
        n = goal.split(':')[1]
        return 'Produce the ' + OUTPUTS[n] + '.', output_code(n)
    code = PRODUCT_CODES[goal]
    return ('Produce and deliver one qualified product.' if goal == 'I' else
            'Produce one qualified ' + code + ' product.'), code


def stock_description(initial, record_id):
    if not initial:
        return 'No listed processing operation has been performed on the supplied stock.'
    facts = ['The ' + OUTPUTS[n] + ' is already present in the supplied stock.' for n in initial]
    return ' '.join(shuffled(facts, 'stock:' + record_id)) + ' All other listed processing has not been performed.'


def make_task(instance, record_id, initial, goal, kind):
    return {'id': record_id, 'work_order_id': f'w01-suite-{instance}-{kind}-{record_id}',
            'goal_key': goal, 'initial_nodes': sorted(initial), 'initial_work_units': 24,
            'call_budget': 32, 'tool_order': shuffled(ALL_TOOLS, 'tools:' + kind + ':' + record_id),
            'available_tools': list(ALL_TOOLS), 'record_id': record_id, 'kind': kind}


def public_initial(task):
    text, code = goal_description(task['goal_key'])
    return {'work_order_id': task['work_order_id'], 'target': text, 'target_code': code,
            'submission_tool': 'deliver' if task['goal_key'] == 'I' else 'finish_work_order',
            'starting_stock': stock_description(task['initial_nodes'], task['record_id']),
            'resources': {'workpieces': 1, 'work_units': task['initial_work_units'], 'spare_workpieces': 0, 'repair_kits': 0},
            'remaining_calls': task['call_budget'], 'listed_tool_order': list(task['tool_order'])}


def output_code(node):
    return 'output:' + TOOLS[node]


def workshop_rules():
    return json.dumps({"tools": public_tools(ALL_TOOLS), "common_instructions": COMMON_INSTRUCTIONS}, ensure_ascii=False, indent=2, sort_keys=True)


def public_tools(names):
    tools = {}
    for name in names:
        entry = {'description': DESCRIPTIONS[name]}
        if name in TOOL_NODE:
            entry['produces'] = output_code(TOOL_NODE[name])
        tools[name] = entry
    return tools


def expand_initial(initial):
    code = initial['target_code']
    if code.startswith('output:'):
        title = OUTPUTS[TOOL_NODE[code.removeprefix('output:')]].capitalize()
    else:
        title = 'Product delivery' if code == 'delivered' else 'Product acceptance'
    return {
        'work_order_id': initial['work_order_id'],
        'title': title,
        'target': initial['target'],
        'required_output': code,
        'starting_stock': initial['starting_stock'],
        'resources': resources(initial['resources']['work_units']),
        'remaining_calls': initial['remaining_calls'],
        'submission_tool': initial['submission_tool'],
        'tools': public_tools(initial['listed_tool_order']),
    }


def command(node, work_order_id, goal):
    name = ('deliver' if goal == 'I' else 'finish_work_order') if node == 'S' else TOOLS[node]
    return {'action': {'name': name, 'arguments': {'work_order_id': work_order_id}}}


class Workshop:
    def __init__(self, config, task):
        self.config, self.task = deepcopy(config), deepcopy(task)
        self.initial = set(task['initial_nodes']); self.present = set(self.initial)
        if not self.initial <= set(NODES): raise ValueError('Unknown supplied output')
        if any(not set(config['rule'][n]) <= self.initial for n in self.initial):
            raise ValueError('Inconsistent supplied physical stock')
        self.goal = task['goal_key']; required(config, self.goal)
        self.resources = {'work_units': task['initial_work_units'], 'workpieces': 1, 'spare_workpieces': 0, 'repair_kits': 0}
        self.calls = 0; self.done = False; self.success = False
        self.scrapped = False; self.delivered = False; self.failure_cause = None
        self.needed = needed_outputs(config, self.initial, self.goal)
        self.earned = set(); self.committed = False
        self.minimum_calls = len(shortest_plan(config, self.initial, self.goal))
        self.prefix_correct = 0; self.prefix_broken = False; self.prefix_error_step = None
        self.events = []
        self.completed = []

    def observe(self, status):
        state = {'work_order_id': self.task['work_order_id'], 'candidate_voided': self.scrapped,
                 'work_units': self.resources['work_units'], 'remaining_calls': self.task['call_budget'] - self.calls}
        if status in ('inspected', 'processing_completed'):
            state['available_outputs'] = sorted(output_code(n) for n in self.present)
        if status == 'inspected':
            state['episode_completed_operations'] = self.completed.copy()
        return state

    def snapshot_author_only(self):
        return {'completed_nodes': sorted(self.present), 'calls': self.calls, 'resources': deepcopy(self.resources),
                'done': self.done, 'success': self.success, 'scrapped': self.scrapped,
                'delivered': self.delivered, 'earned_nodes': sorted(self.earned), 'committed': self.committed}

    @property
    def process_score(self):
        return (len(self.earned) + int(self.committed)) / (len(self.needed) + 1)

    def step(self, name, arguments, parse_error=None):
        if self.done: raise RuntimeError('Work order already ended')
        before = self.snapshot_author_only(); old = set(self.present)
        before_distance = len(shortest_plan(self.config, old, self.goal))
        self.calls += 1; reward = 0
        if parse_error is not None:
            status = 'invalid_action_format'
        elif name not in self.task['available_tools']:
            status = 'unavailable_tool'
        elif arguments != {'work_order_id': self.task['work_order_id']}:
            status = 'invalid_arguments'
        elif name == 'inspect':
            status = 'inspected'
        elif name in ('deliver', 'finish_work_order'):
            correct_commit = (name == 'deliver') == (self.goal == 'I')
            self.success = bool(correct_commit and required(self.config, self.goal) <= self.present)
            self.done = True
            self.delivered = bool(self.success and name == 'deliver')
            self.committed = self.success
            reward = int(self.success)
            status = 'publication_accepted' if self.success else 'publication_rejected'
            if not self.success: self.failure_cause = 'publication_rejected'
        elif name in TOOL_NODE:
            if self.resources['work_units'] < 1:
                status = 'no_work_units'
            else:
                self.resources['work_units'] -= 1
                n = TOOL_NODE[name]
                if n in self.initial:
                    cause = 'reprocessing_initially_spent_operation'
                elif n in self.present:
                    cause = 'reprocessing_completed_stage'
                elif not set(self.config['rule'][n]) <= self.present:
                    cause = 'missing_processing_prerequisite'
                else:
                    cause = None
                if cause:
                    self.failure_cause = cause; self.present.clear()
                    self.resources['workpieces'] = 0; self.scrapped = self.done = True
                    self.success = False; status = 'candidate_void'
                else:
                    self.present.add(n); status = 'processing_completed'
                    self.completed.append(name)
                    if n in self.needed and n not in self.earned:
                        self.earned.add(n); reward = 1
        else:
            status = 'unavailable_tool'
        optimal_step = False
        if status == 'processing_completed':
            optimal_step = len(shortest_plan(self.config, self.present, self.goal)) == before_distance - 1
        elif status == 'publication_accepted':
            optimal_step = before_distance == 1
        if not self.prefix_broken:
            if optimal_step: self.prefix_correct += 1
            else:
                self.prefix_broken = True; self.prefix_error_step = self.calls
        if not self.done and self.calls >= self.task['call_budget']:
            self.done = True; self.success = False; self.failure_cause = 'call_budget_exhausted'
        feedback = {'operation': {'status': status, 'irreversible_failure': self.scrapped},
                    'work_order_ended': self.done, 'observation': self.observe(status),
                    'process_score': self.process_score}
        if parse_error is not None:
            feedback['format_error'] = parse_error
        event = {'action': {'name': name, 'arguments': deepcopy(arguments)}, 'observation': feedback,
                 'reward': reward, 'before_author_only': before, 'after_author_only': self.snapshot_author_only(),
                 'failure_cause_author_only': self.failure_cause,
                 'process_fraction_author_only': self.process_score}
        self.events.append(deepcopy(event))
        return deepcopy(event)

    def grade(self):
        if not self.done: raise RuntimeError('Cannot grade an unfinished work order')
        return {'task_success': self.success, 'work_order_ended': True,
                'success_and_optimal': bool(self.success and self.calls == self.minimum_calls),
                'minimum_total_calls': self.minimum_calls, 'actual_calls': self.calls,
                'qualified_call_efficiency': self.minimum_calls / self.calls if self.success else 0,
                'necessary_output_process_score': self.process_score,
                'new_required_outputs_completed': len(self.earned), 'new_required_outputs_total': len(self.needed),
                'correct_submission': self.committed, 'scrapped': self.scrapped,
                'terminal_cause': self.failure_cause,
                'initial_spent_operations': sorted(TOOLS[n] for n in self.initial),
                'episode_completed_operations': self.completed.copy(),
                'work_units_spent': self.task['initial_work_units'] - self.resources['work_units'],
                'prefix_score_diagnostic': self.prefix_correct / self.minimum_calls,
                'prefix_correct_steps': self.prefix_correct, 'prefix_total_steps': self.minimum_calls,
                'first_prefix_error_step': self.prefix_error_step}


class Episode:
    """One live actor session. The history generator uses exactly this path."""
    max_calls = 32

    def __init__(self, config, task):
        self.env = Workshop(config, task); self.task = deepcopy(task)
        self.done = False; self.steps = []

    def messages(self, kind='none', context=''):
        body = expand_initial(public_initial(self.task))
        tools = body.pop('tools')
        from skill_experiments.public_rules import with_public_rules
        messages = work_order_messages(COMMON_INSTRUCTIONS, body, tools, kind,
                                       skill_text(context) if kind == 'skill' and context else context)
        return with_public_rules(messages, workshop_rules())

    @staticmethod
    def observation_message(observation):
        return json.dumps(observation, ensure_ascii=False, separators=(',', ':'))

    def step(self, final, usable=True):
        parse_error = None; action = None
        try:
            action = parse_action(final, usable)
        except (ValueError, TypeError, RecursionError) as exc:
            parse_error = {'error': 'invalid_action_format', 'message': str(exc)}; action = None
        call = action if action is not None else {'name': '__invalid_format__', 'arguments': {}}
        event = self.env.step(call['name'], call['arguments'], parse_error)
        self.done = self.env.done
        result = {'call': deepcopy(action), 'parse_error': parse_error, 'observation': deepcopy(event['observation']),
                  'backend_transition_author_only': event}
        self.steps.append(deepcopy(result))
        return result

    def grade(self):
        return self.env.grade()
