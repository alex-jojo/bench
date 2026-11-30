"""Version-matched workshop rules for held-out evaluation."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

from pathlib import Path
import json
from .runtime.workshop import TOOLS, goal_description, output_code


def read(path): return json.loads(Path(path).read_bytes())


def correct_rules(adapter, iid):
    config = read(adapter.data / 'private' / iid / 'MECHANISM.json')
    return json.dumps({
        'scope': 'General rules for the current instance, not a per-question plan.',
        'processing': {TOOLS[n]: {'requires_all': [output_code(p) for p in parents], 'produces': [output_code(n)]} for n, parents in config['rule'].items()},
        'product_acceptance': {goal_description(g)[1]: {'requires_all': [output_code(n) for n in nodes]} for g, nodes in config['goals'].items()},
        'local_output_acceptance': 'An explicitly named local processing output must be present.',
        'planning': 'Reuse supplied outputs. Execute only the still-needed ancestor operations for the stated goal. Any independent legal order is allowed. Submit using the specified final tool.'},
        ensure_ascii=False, separators=(',', ':'))
