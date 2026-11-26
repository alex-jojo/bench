"""Run held-out cases through the original multi-turn environment and export JSONL."""
import json

from experiments.four_systems.experiment import ACTION_PROTOCOLS, Env, Model
from skill_experiments.model import save
from . import instance_dir


def run(args):
    env = Env(args.instance)
    cases = [q for q in env.tests if args.case is None or q['id'] == args.case]
    if not cases:
        raise ValueError(f'Unknown test case: {args.case}')
    if not args.instance.startswith('PR') and not (instance_dir(args.instance) / 'private/answers.json').is_file():
        raise ValueError('Exporting labeled test trajectories requires the grading data for this instance.')
    context = ''
    if args.condition == 'given_rules':
        context = env.rules()
    elif args.condition == 'skill':
        context = args.skill_file.read_text(encoding='utf-8')
        if not context.strip():
            raise ValueError('Expected a nonempty skill file.')

    out = args.out.resolve()
    if out.exists():
        raise FileExistsError(f'Choose a new run directory: {out}')
    model = Model(args.instance, out, port=args.port)
    out.mkdir(parents=True, exist_ok=False)
    env.base = out
    metadata = {'protocol': 'interactive_trajectory_v1', 'instance': args.instance, 'condition': args.condition,
                'model': model.settings.model, 'feedback': args.feedback, 'cases': [q['id'] for q in cases]}
    if args.instance[:2] in ACTION_PROTOCOLS:
        metadata['action_protocol'] = ACTION_PROTOCOLS[args.instance[:2]]
    save(out / 'run.json', metadata)
    if context:
        save(out / args.condition / 'context.md', context)
    records = []
    for case in cases:
        env.play(args.condition, case, context, model, show_step_rewards=args.feedback == 'step')
        path = out / args.condition / 'cases' / case['id'] / 'trajectory.json'
        records.append(json.loads(path.read_bytes()))
        save(out / 'trajectories.jsonl', ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in records))
    print(out / 'trajectories.jsonl')
