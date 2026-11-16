"""Author-side parameterized 3x3 transitions shared by every puzzle instance."""
from __future__ import annotations

BUTTONS = 'ABCDEFGHI'
SCOPES = {
    'self': (), 'right': ((0, 1),), 'left': ((0, -1),),
    'up': ((-1, 0),), 'down': ((1, 0),),
    'up_right': ((-1, 0), (0, 1)), 'up_left': ((-1, 0), (0, -1)),
    'down_right': ((1, 0), (0, 1)), 'down_left': ((1, 0), (0, -1)),
    'horizontal': ((0, -1), (0, 1)), 'vertical': ((-1, 0), (1, 0)),
    'cross': ((-1, 0), (1, 0), (0, -1), (0, 1)),
}


def valid_state(value):
    return isinstance(value, str) and len(value) == 9 and set(value) <= {'0', '1'}


def targets(button, scope, boundary='clip'):
    """Integer cell indices; composite scopes name adjacent cells, not diagonals."""
    if type(button) is not int or not 0 <= button < 9:
        raise ValueError('button index must be an integer in 0..8')
    if scope not in SCOPES or boundary not in ('clip', 'wrap'):
        raise ValueError('unsupported stencil or boundary')
    r, c = divmod(button, 3)
    if boundary == 'wrap':
        return [3 * ((r + dr) % 3) + (c + dc) % 3 for dr, dc in SCOPES[scope]]
    return [3 * (r + dr) + c + dc for dr, dc in SCOPES[scope] if 0 <= r + dr < 3 and 0 <= c + dc < 3]


def validate_rule(rule):
    """Normalize (clicked update, stencil, four-bit truth table, boundary)."""
    if not isinstance(rule, (tuple, list)) or len(rule) != 4:
        raise ValueError('rule needs clicked update, stencil, table and boundary')
    mode, scope, table, boundary = rule
    if mode not in ('flip', 'keep', 'zero', 'one') or scope not in SCOPES:
        raise ValueError('unsupported clicked update or stencil')
    if type(table) is not int or not 0 <= table <= 15 or boundary not in ('clip', 'wrap'):
        raise ValueError('invalid neighbor table or boundary')
    return mode, scope, table, boundary


def advance_integer(state, button, rule):
    """Bit i represents button i, matching the twelve-instance design scripts."""
    if type(state) is not int or not 0 <= state < 512:
        raise ValueError('state must be an integer in 0..511')
    mode, scope, table, boundary = validate_rule(rule)
    neighbors = targets(button, scope, boundary)
    x = (state >> button) & 1
    y = {'flip': 1 - x, 'keep': x, 'zero': 0, 'one': 1}[mode]
    after = (state & ~(1 << button)) | (y << button)
    for neighbor in neighbors:
        n = (state >> neighbor) & 1
        value = (table >> (2 * x + n)) & 1
        after = (after & ~(1 << neighbor)) | (value << neighbor)
    return after


def advance(before, button, rule):
    """Public string order is A-I. All conditions read the pre-click board."""
    if not valid_state(before) or not isinstance(button, str) or len(button) != 1 or button not in BUTTONS:
        raise ValueError('expected nine binary characters and one button A-I')
    state = sum(int(value) << i for i, value in enumerate(before))
    after = advance_integer(state, BUTTONS.index(button), rule)
    return ''.join(str((after >> i) & 1) for i in range(9))
