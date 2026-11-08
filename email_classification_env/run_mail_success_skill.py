"""Run the minimally adapted mail profile with original upstream patch prompts."""
import argparse
import json
from pathlib import Path

from mail_trace2skill_upstream import extract_instance, verify_upstream, DEFAULT_GENERATION


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['extract'])
    parser.add_argument('--traces', type=Path, required=True)
    parser.add_argument('--verified-labels', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--upstream', type=Path, default=Path(__file__).resolve().parents[1] / 'Trace2Skill')
    parser.add_argument('--base-url', default='http://127.0.0.1:18002/v1')
    parser.add_argument('--max-tokens', type=int, default=8192)
    parser.add_argument('--check-only', action='store_true')
    args = parser.parse_args()
    verify_upstream(args.upstream)
    if args.check_only:
        print(json.dumps({'upstream_verified': True, 'method': 'upstream_prompts_mail_minimal_v1',
                          'model_calls': 0, 'note': 'No extraction or model request performed'}))
        return
    generation = dict(DEFAULT_GENERATION, max_tokens=args.max_tokens)
    result = extract_instance(args.out, args.traces, args.verified_labels, args.upstream,
                              base_url=args.base_url, generation=generation)
    print(json.dumps({'skill_context': str(result)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
