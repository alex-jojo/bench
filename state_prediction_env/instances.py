"""Author-side instance configuration; no model or experiment dependencies."""
from __future__ import annotations
from copy import deepcopy
import json
from pathlib import Path

from .core import BUTTONS, SCOPES, advance, valid_state, validate_rule
from .dataset import PuzzleDataset

CONFIGS = Path(__file__).with_name('configs')


class PuzzleInstance:
    def __init__(self, config):
        config = deepcopy(config)
        if (config.get('rows'), config.get('columns')) != (3, 3):
            raise ValueError('current puzzle interface requires a 3x3 board')
        layout = config.get('glyph_layout_A_to_I')
        if not isinstance(layout, list) or len(layout) != 9 or not all(isinstance(x, str) for x in layout):
            raise ValueError('expected nine glyphs in A-I order')
        if set(layout) != set(config['rules']):
            raise ValueError('layout and rule glyphs differ')
        rules = {}
        for glyph, value in config['rules'].items():
            table = value['neighbor_table_00_01_10_11']
            if not isinstance(table, list) or len(table) != 4 or any(type(x) is not int or x not in (0, 1) for x in table):
                raise ValueError('neighbor table must contain four integer bits')
            rules[glyph] = validate_rule((value['clicked_update'], value['stencil'],
                sum(x << i for i, x in enumerate(table)), value['boundary']))
        self.config, self.layout, self.rules = config, tuple(layout), rules
        # Both datasets publicly call the first puzzle P01; retain an explicit
        # author-side configuration identity without changing public messages.
        self.configuration_id = ('legacy_P01' if config.get('version') ==
                                 'legacy_p01_state_prediction_v1' else config['id'])

    @classmethod
    def load(cls, instance, config_dir=CONFIGS):
        """P01 is the twelve-instance P01; legacy_P01 names the early prototype."""
        folder = Path(config_dir)
        available = {p.stem: p for p in folder.glob('*.json')}
        if instance not in available:
            raise ValueError('unknown puzzle configuration')
        return cls(json.loads(available[instance].read_text(encoding='utf-8')))

    @classmethod
    def from_data(cls, data, *, instance=None):
        dataset = PuzzleDataset(data, instance=instance)
        if (dataset.root / 'private/author_config.json').is_file():
            config = dataset.author_config()
        else:
            # The legacy rules file is prose; accept only the frozen known schema.
            legacy = json.loads((CONFIGS / 'legacy_P01.json').read_text(encoding='utf-8'))
            rules = json.loads((dataset.root / 'private/true_rules.json').read_text(encoding='utf-8'))
            expected = {'g1': '翻转自身，其余不变。', 'g2': '翻转自身；若自身操作前为1，再翻转右邻。',
                        'g3': '翻转自身；若自身操作前为1，再翻转左邻。'}
            from .mechanism import LEGACY_ENGLISH_RULES
            if rules['rules'] not in (expected, LEGACY_ENGLISH_RULES):
                raise ValueError('legacy prose rules are not the frozen P01 rules')
            config = legacy
        model = cls(config)
        layout = dataset.layout()
        if (layout['instance_id'] != config['id']
                or layout.get('rows') != 3 or layout.get('columns') != 3
                or layout.get('state_order') != BUTTONS
                or [tile['button'] for tile in layout['tiles']] != list(BUTTONS)
                or [tile['glyph'] for tile in layout['tiles']] != list(model.layout)):
            raise ValueError('public layout differs from author configuration')
        return model

    def predict(self, before, button):
        if not valid_state(before) or not isinstance(button, str) or len(button) != 1 or button not in BUTTONS:
            raise ValueError('expected nine binary characters and one button A-I')
        return advance(before, button, self.rules[self.layout[BUTTONS.index(button)]])

    def complete_rules(self):
        """Same English rule text as the twelve-instance experiment adapter."""
        descriptions = {'self': 'no other cells', 'right': 'the right neighbor', 'left': 'the left neighbor',
                        'down': 'the lower neighbor', 'down_right': 'the right and lower neighbors',
                        'up_left': 'the left and upper neighbors'}
        lines = ['The complete transition rules for this instance are provided.',
                 'Flip means 0 becomes 1 and 1 becomes 0. Read all values from the board before the click.']
        for glyph in ['g1', 'g2', 'g3']:
            mode, scope, number, boundary = self.rules[glyph]
            if mode != 'flip' or boundary != 'clip':
                raise ValueError('unsupported frozen puzzle rules')
            table = [(number >> i) & 1 for i in range(4)]
            target = descriptions[scope]
            if scope == 'self':
                action = 'Flip the clicked cell and leave every other cell unchanged.'
            elif table == [0, 1, 1, 0]:
                action = f'Flip the clicked cell. If its value before the click was 1, also flip {target}.'
            elif table == [1, 0, 1, 0]:
                action = f'Flip the clicked cell and {target} on every click.'
            elif table in ([0, 0, 0, 0], [1, 1, 1, 1]):
                action = f'Flip the clicked cell and set {target} to {table[0]}.'
            elif table == [0, 0, 1, 1]:
                action = f"Flip the clicked cell and set {target} to the clicked cell's value BEFORE the click."
            elif table == [1, 1, 0, 0]:
                action = f"Flip the clicked cell and set {target} to the opposite of the clicked cell's value BEFORE the click."
            else:
                raise ValueError('unsupported frozen neighbor truth table')
            lines.append(glyph + ': ' + action)
        lines += ['All changes occur simultaneously. Ignore neighbors outside the board; do not wrap or trigger chained clicks.',
                  'Right and lower neighbors mean two adjacent cells, not the diagonal cell. Unmentioned cells stay unchanged.',
                  'The rules do not depend on goals, history or remaining clicks.']
        return '\n'.join(lines) + '\n'
