"""One public interface for frozen single-instance and multi-instance puzzles."""
import argparse
import json
import sys

from .dataset import PuzzleDataset, instance_names
from .session import PredictionSession
from .puzzle_prompts import initial_for


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', required=True)
    parser.add_argument('--instance')
    parser.add_argument('--case', default='T01')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('instances')
    for name in ("show", "serve"):
        sub.add_parser(name).add_argument("--condition", choices=("direct", "given_rules"), default="direct")
    grade = sub.add_parser('score')
    grade.add_argument('--predictions', required=True)
    grade.add_argument('--out')
    args = parser.parse_args(argv)
    try:
        if args.command == 'instances':
            print(json.dumps({'instances': instance_names(args.data)}, ensure_ascii=False))
        elif args.command == 'show':
            session = PredictionSession.load(args.data, args.case, instance=args.instance)
            print(json.dumps(initial_for(session, args.data, args.condition, instance=args.instance), ensure_ascii=False))
        else:
            root = PuzzleDataset(args.data, instance=args.instance).root
            if args.command == 'serve':
                from .serve import main as serve
                serve(['--data', str(root), '--case', args.case, '--condition', args.condition])
            else:
                from .evaluate import main as evaluate
                values = ['--data', str(root), '--predictions', args.predictions]
                if args.out:
                    values += ['--out', args.out]
                evaluate(values)
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    raise SystemExit(main())
