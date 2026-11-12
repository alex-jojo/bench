"""One email per fresh ReAct episode; submitting a label ends the episode."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import time
import urllib.error
from pathlib import Path
from bench import ROOT, TOOLS, EmailEnvironment, read_json, write_json
from react_qwen import completion, parse_decision, render_trace

SINGLE_TOOLS = [tool for tool in TOOLS if tool['name'] in ('read_email', 'submit_priority')]


class SingleEmailEnvironment(EmailEnvironment):
    def __init__(self, data, run_dir=None, max_calls=6, metadata=None):
        rows = read_json(Path(data) / 'public/mailbox.json')['messages']
        if len(rows) != 1:
            raise ValueError('Single-email episodes require exactly one email')
        self.has_read = False
        super().__init__(data, run_dir, max_calls=max_calls, feedback='record_only', metadata=metadata)

    def observation(self):
        return {'task': '读取给定邮件，提交P0/P1/P2/P3分类；提交后本任务自动结束。',
                'email_id': next(iter(self.messages)), 'email_count': 1,
                'remaining_calls': self.max_calls - self.calls,
                'feedback_mode': self.feedback, 'terminal': self.closed}

    def _execute(self, name, args):
        if name not in ('read_email', 'submit_priority'):
            raise ValueError('Available tools are read_email and submit_priority')
        if name == 'submit_priority' and not self.has_read:
            raise ValueError('Read the email before submitting its classification')
        result = super()._execute(name, args)
        if name == 'read_email':
            self.has_read = True
        else:
            self.closed, self.end_reason = True, 'submitted'
            result['terminal'] = True
        return result


def run(args):
    if args.policy_mode == 'given' and args.skill:
        raise ValueError('Given-policy and learned-skill conditions must be separate')
    context = ''
    if args.policy_mode == 'given':
        context = (args.data / 'designer/policy.md').read_text(encoding='utf-8')
    elif args.skill:
        context = args.skill.read_text(encoding='utf-8-sig').strip()
        if not context:
            raise ValueError('Skill is empty')
    instruction = (args.data / 'public/instruction.md').read_text(encoding='utf-8')
    system = ('你是一个ReAct邮件分类Agent。本次任务只有一封邮件。'
        '每轮输出一句简短判断和一个工具动作，严格输出一个JSON对象：'
        '{"thought":"一句简短判断","action":{"name":"工具名","arguments":{}}}。'
        '初始Observation会给出邮件ID。读取邮件后提交分类，提交后任务自动结束。'
        '根据实际Observation继续决策，只能使用提供的工具。\n\n' + instruction +
        '\n工具定义：\n' + json.dumps(SINGLE_TOOLS, ensure_ascii=False))
    if context:
        system += '\n本次提供的政策或已归纳skill：\n' + context
    else:
        system += '\n本次没有提供组织政策、skill或历史经验。'
    metadata = {'source': 'actual_model_api', 'framework': 'minimal_explicit_ReAct',
        'episode_mode': 'single_email', 'context_reset': True, 'policy_mode': args.policy_mode,
        'skill_provided': bool(args.skill), 'requested_model': args.model, 'base_url': args.base_url,
        'enable_thinking': False, 'temperature': 0, 'max_output_tokens': args.max_tokens,
        'physical_gpu_index_for_model_service': int(os.environ.get('BENCH_GPU_INDEX', '8')),
        'context_sha256': hashlib.sha256(context.encode()).hexdigest()}
    env = SingleEmailEnvironment(args.data, args.out, args.max_calls, metadata)
    (args.out / 'initial_prompt.md').write_text(system, encoding='utf-8')
    (args.out / 'frozen_context.md').write_text(context, encoding='utf-8')
    messages = [{'role': 'system', 'content': system},
                {'role': 'user', 'content': '初始Observation：' + json.dumps(env.observation(), ensure_ascii=False)}]
    steps, failure, model_calls = [], None, 0
    started = time.perf_counter()
    api_key = os.environ.get(args.api_key_env, '')
    try:
        for index in range(1, args.max_steps + 1):
            model_calls += 1
            env.record('model_request', {'step': index, 'message_count': len(messages)})
            result = completion(args.base_url.rstrip('/') + '/chat/completions', args.model,
                                messages, args.max_tokens, api_key, args.timeout)
            content = result['choices'][0]['message']['content']
            env.record('assistant_message', {'step': index, 'content': content,
                'response_model': result.get('model'), 'usage': result.get('usage', {}),
                'finish_reason': result['choices'][0].get('finish_reason')})
            messages.append({'role': 'assistant', 'content': content})
            try:
                decision = parse_decision(content)
                observation = env.call(decision['action']['name'], decision['action']['arguments'])
                row = {'step': index, **decision, 'observation': observation, 'usage': result.get('usage', {})}
            except (ValueError, KeyError, TypeError) as exc:
                observation = {'error': str(exc), 'format': '{"thought":"简短判断","action":{"name":"工具名","arguments":{}}}'}
                row = {'step': index, 'action': None, 'observation': observation}
                env.record('invalid_model_action', {'step': index, 'error': str(exc)})
            steps.append(row)
            env.record('react_step', row)
            messages.append({'role': 'user', 'content': 'Observation：' + json.dumps(observation, ensure_ascii=False)})
            write_json(args.out / 'react_steps.json', {'steps': steps})
            if env.closed:
                break
        env.end('model_step_budget_exhausted')
    except urllib.error.HTTPError as exc:
        failure = f'HTTP {exc.code}: ' + exc.read(4000).decode('utf-8', errors='replace')
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        failure = str(exc)
    if failure:
        if api_key:
            failure = failure.replace(api_key, '[REDACTED]')
        env.record('runner_error', {'error': failure})
        env.end('runner_error')
    elapsed = round(time.perf_counter() - started, 3)
    metadata.update(model_calls=model_calls, actual_react_steps=len(steps), elapsed_seconds=elapsed)
    env.metadata = metadata
    report = env.save()
    write_json(args.out / 'conversation.json', messages)
    render_trace(args.out, steps)
    summary = {'run_dir': str(args.out.resolve()), 'condition': args.policy_mode,
        'skill_provided': bool(args.skill), 'episode_mode': 'single_email', 'context_reset': True,
        'model_calls': model_calls, 'tool_calls': env.calls, 'submitted': report['submitted'],
        'total': 1, 'accuracy': report['accuracy'], 'end_reason': report['end_reason'],
        'elapsed_seconds': elapsed, 'format_errors': sum(s['action'] is None for s in steps)}
    if failure:
        summary['runner_error'] = failure
    write_json(args.out / 'run_summary.json', summary)
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--policy-mode', choices=('given', 'hidden'), default='given')
    parser.add_argument('--skill', type=Path)
    parser.add_argument('--base-url', default='http://127.0.0.1:18008/v1')
    parser.add_argument('--model', default='Qwen3-4B')
    parser.add_argument('--max-calls', type=int, default=6)
    parser.add_argument('--max-steps', type=int, default=8)
    parser.add_argument('--max-tokens', type=int, default=512)
    parser.add_argument('--timeout', type=int, default=120)
    parser.add_argument('--api-key-env', default='MAILBENCH_API_KEY')
    result = run(parser.parse_args())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(result['end_reason'] == 'runner_error')


if __name__ == '__main__':
    raise SystemExit(main())
