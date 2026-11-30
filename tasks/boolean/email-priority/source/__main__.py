"""JSONL environment interface; never starts or calls a model."""
import argparse
import json
import sys
from pathlib import Path

from .catalog import ONE_STEP_TOOLS
from .dataset import MailDataset, instance_names
from .io_utils import read_json, write_json
from .scoring import score
from .session import OneStepEmailEnvironment


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=Path(__file__).resolve().parents[4] / 'storage/balanced_mail_order_en_v1/mail')
    parser.add_argument('--instance', help='Required when --data is an instance suite')
    parser.add_argument('--case', help='One email ID, for example Q01')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('instances', help='List available instance IDs')
    sub.add_parser('show', help='Read public email inputs')
    prompt = sub.add_parser('messages', help='Print the system and user messages for one evaluation case')
    prompt.add_argument('--condition', choices=('direct', 'given_rules', 'direct20'), default='direct')
    serve = sub.add_parser('serve', help='Start one independent, one-submission episode')
    serve.add_argument('--out', type=Path, help='New directory for this episode')
    grade = sub.add_parser('score', help='Author-side scoring of saved predictions')
    grade.add_argument('--predictions', type=Path, required=True)
    grade.add_argument('--out', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'instances':
            result = {'instances': instance_names(args.data)}
        elif args.command == 'show':
            result = {'messages': MailDataset(args.data, instance=args.instance).messages(args.case)}
        elif args.command == 'messages':
            from skill_experiments.adapters import MailAdapter
            adapter = MailAdapter(args.data)
            if args.instance not in adapter.instances():
                parser.error('messages requires a valid --instance')
            question = next((q for q in adapter.questions(args.instance) if q['id'] == args.case), None)
            if question is None:
                parser.error('messages requires an assigned --case for this instance')
            kind, reference = 'none', ''
            if args.condition == 'given_rules':
                kind, reference = 'rules', adapter.complete_rules(args.instance)
            elif args.condition == 'direct20':
                kind, reference = 'experiences', adapter.experiences(args.instance)
            result = adapter.session(args.instance, question).messages(kind, reference)
        elif args.command == 'score':
            dataset = MailDataset(args.data, instance=args.instance)
            ids = {row['id'] for row in dataset.messages(args.case)}
            expected = {k: v for k, v in dataset.expected().items() if k in ids}
            result = score(read_json(args.predictions), expected)
            if args.out:
                if args.out.exists():
                    raise ValueError('choose a new output file')
                write_json(args.out, result)
        else:
            env = OneStepEmailEnvironment(args.data, args.out, instance=args.instance, case=args.case,
                metadata={'source': 'external_jsonl_client', 'model_identity': 'not_attested'})
            print(json.dumps({'observation': env.observation(), 'tools': ONE_STEP_TOOLS}, ensure_ascii=False), flush=True)
            try:
                for line in sys.stdin:
                    try:
                        req = json.loads(line)
                        if not isinstance(req, dict) or set(req) != {'tool', 'arguments'}:
                            raise ValueError('request needs tool and arguments')
                    except (ValueError, TypeError) as exc:
                        env.call('__invalid_request__', {})
                        result = {'error': str(exc), 'terminal': True}
                        env.record('invalid_jsonl_request', {'input': line.rstrip(), 'error': str(exc)})
                    else:
                        result = env.call(req['tool'], req['arguments'])
                    print(json.dumps(result, ensure_ascii=False), flush=True)
                    if env.closed:
                        break
            finally:
                env.end('input_closed')
            return 0 if env.predictions else 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    raise SystemExit(main())
