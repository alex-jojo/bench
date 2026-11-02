"""Give the full email initially; make one model call and terminate on submission."""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
import os
import time
import urllib.error
from pathlib import Path
from bench import TOOLS, EmailEnvironment, read_json, write_json
from react_qwen import completion, completion_payload, parse_decision, split_native_thinking

ONE_STEP_TOOLS = [tool for tool in TOOLS if tool['name'] == 'submit_priority']


class OneStepEmailEnvironment(EmailEnvironment):
    def __init__(self, data, run_dir=None, metadata=None):
        if len(read_json(Path(data) / 'public/mailbox.json')['messages']) != 1:
            raise ValueError('One-step classification requires exactly one email')
        super().__init__(data, run_dir, max_calls=1, feedback='record_only', metadata=metadata)

    def observation(self):
        return {'task': '根据下面完整邮件提交一次P0/P1/P2/P3分类，提交后任务结束。',
                'email': copy.deepcopy(next(iter(self.messages.values()))),
                'email_count': 1, 'feedback_mode': self.feedback, 'terminal': self.closed}

    def _execute(self, name, args):
        if name != 'submit_priority':
            raise ValueError('The only available action is submit_priority')
        result = super()._execute(name, args)
        self.closed, self.end_reason = True, 'submitted'
        result['terminal'] = True
        return result


def render_one_step(out, initial, row):
    fence = chr(96) * 3
    lines = ['# 单邮件一步分类：实际轨迹', '',
        '初始输入直接包含完整邮件。随后只有一次模型输出和一次提交；正确标签另见后台报告。', '',
        '## 初始 Observation（任务输入，不计作模型 step）', '', fence + 'json',
        json.dumps(initial, ensure_ascii=False, indent=2), fence, '']
    if row:
        lines += ['## Step 1', '', '**Thought**', '', row.get('thought', '模型输出格式未通过，原文保存在trace.jsonl。'),
            '', '**Action**', '', fence + 'json', json.dumps(row.get('action'), ensure_ascii=False, indent=2),
            fence, '', '**Observation**', '', fence + 'json',
            json.dumps(row['observation'], ensure_ascii=False, indent=2), fence, '']
    (out / 'react_trace.md').write_text('\n'.join(lines), encoding='utf-8')


def build_prompt(args):
    context = (args.data / 'designer/policy.md').read_text(encoding='utf-8') if args.policy_mode == 'given' else ''
    demonstrations_path = getattr(args, 'demonstrations', None)
    skill_path = getattr(args, 'skill', None)
    if demonstrations_path and args.policy_mode != 'hidden':
        raise ValueError('Demonstrations and given-policy runs must be separate conditions')
    if skill_path and (args.policy_mode != 'hidden' or demonstrations_path):
        raise ValueError('Skill, demonstrations, and given-policy runs must be separate conditions')
    demonstrations = demonstrations_path.read_text(encoding='utf-8') if demonstrations_path else ''
    skill = skill_path.read_text(encoding='utf-8') if skill_path else ''
    if demonstrations_path and not demonstrations.strip():
        raise ValueError('Demonstrations must be nonempty')
    if skill_path and not skill.strip():
        raise ValueError('Skill must be nonempty')
    instruction_path = getattr(args, 'task_instruction', None)
    fact_instruction = (instruction_path.read_text(encoding='utf-8') if instruction_path else
        '截止时间相对于邮件收到时间计算，24小时包含等号。候选事实包括故障、客户影响、替代方案、截止时间、职位和措辞。')
    basis = 'skill' if skill else '历史分类示例' if demonstrations else '组织政策'
    system = ('你是一个邮件分类Agent。本任务的初始Observation已经包含完整邮件。'
        f'根据本次提供的{basis}，对这封邮件提交一次P0、P1、P2或P3分类，提交后任务立即结束。'
        '只输出一个JSON对象，含一句简短依据和一个提交动作：'
        '{"thought":"简短分类依据","action":{"name":"submit_priority","arguments":{"email_id":"邮件ID","priority":"类别","reason":"简短依据"}}}。'
        '本任务只允许一次模型输出。\n\n'
        + fact_instruction +
        '\n工具定义：\n' + json.dumps(ONE_STEP_TOOLS, ensure_ascii=False))
    system += '\n本次提供的组织政策：\n' + context if context else '\n本次没有提供组织政策。'
    if demonstrations:
        count = len([line for line in demonstrations.splitlines() if line.strip()])
        system += (f'\n下面是{count}条人工构造的已标注历史轨迹。'
                   'Action中的priority是对应示例的正确标签。请根据这些经验为当前邮件分类。'
                   '示例中的terminal只表示相应示例已结束，当前邮件仍需你提交。'
                   '\n历史轨迹（JSONL）：\n' + demonstrations)
    if skill:
        system += '\n本次提供的skill（由模型根据历史轨迹总结）：\n' + skill
    return system, context, fact_instruction, demonstrations


def run(args):
    system, context, fact_instruction, demonstrations = build_prompt(args)
    enable_thinking = bool(getattr(args, 'enable_thinking', False))
    temperature = getattr(args, 'temperature', 0)
    top_p = getattr(args, 'top_p', None)
    skill_path = getattr(args, 'skill', None)
    skill = skill_path.read_text(encoding='utf-8') if skill_path else ''
    metadata = {'source': 'actual_model_api', 'framework': 'single_iteration_ReAct',
        'episode_mode': 'one_step_full_email', 'context_reset': True, 'policy_mode': args.policy_mode,
        'skill_extraction_performed': False, 'skill_provided': False, 'requested_model': args.model,
        'base_url': args.base_url, 'enable_thinking': enable_thinking, 'temperature': temperature,
        'max_model_calls': 1, 'max_output_tokens': args.max_tokens, 'physical_gpu_index_for_model_service': 8,
        'context_sha256': hashlib.sha256(context.encode()).hexdigest(),
        'fact_instruction_sha256': hashlib.sha256(fact_instruction.encode()).hexdigest()}
    if top_p is not None:
        metadata['top_p'] = top_p
    if demonstrations:
        metadata.update(demonstrations_provided=True,
                        demonstrations_count=len([line for line in demonstrations.splitlines() if line.strip()]),
                        demonstrations_sha256=hashlib.sha256(demonstrations.encode()).hexdigest())
    if skill:
        metadata.update(skill_provided=True, skill_sha256=hashlib.sha256(skill.encode()).hexdigest(),
                        skill_extraction_performed=bool(getattr(args, 'skill_extraction_performed', False)))
    env = OneStepEmailEnvironment(args.data, args.out, metadata)
    initial = env.observation()
    write_json(args.out / 'initial_observation.json', initial)
    (args.out / 'initial_prompt.md').write_text(system, encoding='utf-8')
    (args.out / 'frozen_context.md').write_text(context, encoding='utf-8')
    if demonstrations:
        (args.out / 'frozen_demonstrations.jsonl').write_text(demonstrations, encoding='utf-8')
    if skill:
        (args.out / 'frozen_skill.md').write_text(skill, encoding='utf-8')
    messages = [{'role': 'system', 'content': system},
                {'role': 'user', 'content': '初始Observation：' + json.dumps(initial, ensure_ascii=False)}]
    write_json(args.out / 'request.json', completion_payload(args.model, messages, args.max_tokens,
               enable_thinking=enable_thinking, temperature=temperature, top_p=top_p))
    started, row, failure = time.perf_counter(), None, None
    api_key = os.environ.get(args.api_key_env, '')
    env.record('model_request', {'step': 1, 'message_count': 2})
    try:
        result = completion(args.base_url.rstrip('/') + '/chat/completions', args.model,
                            messages, args.max_tokens, api_key, args.timeout,
                            enable_thinking=enable_thinking, temperature=temperature, top_p=top_p)
        write_json(args.out / 'raw_response.json', result)
        content = result['choices'][0]['message']['content']
        env.record('assistant_message', {'step': 1, 'content': content, 'response_model': result.get('model'),
            'usage': result.get('usage', {}), 'finish_reason': result['choices'][0].get('finish_reason')})
        messages.append({'role': 'assistant', 'content': content})
        reasoning, decision_content = split_native_thinking(content) if enable_thinking else ('', content)
        if enable_thinking:
            (args.out / 'native_thinking.txt').write_text(reasoning, encoding='utf-8')
            (args.out / 'final_answer.txt').write_text(decision_content, encoding='utf-8')
            env.record('native_thinking_recorded', {'characters': len(reasoning),
                       'closing_marker_present': '</think>' in content})
        try:
            decision = parse_decision(decision_content)
            observation = env.call(decision['action']['name'], decision['action']['arguments'])
            row = {'step': 1, **decision, 'observation': observation, 'usage': result.get('usage', {})}
        except (ValueError, TypeError, KeyError) as exc:
            observation = {'error': str(exc), 'terminal': True}
            row = {'step': 1, 'action': None, 'observation': observation}
            env.record('invalid_model_action', {'step': 1, 'error': str(exc)})
            env.end('invalid_model_output')
        env.record('react_step', row)
        messages.append({'role': 'user', 'content': 'Observation：' + json.dumps(observation, ensure_ascii=False)})
    except urllib.error.HTTPError as exc:
        failure = f'HTTP {exc.code}: ' + exc.read(4000).decode('utf-8', errors='replace')
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        failure = str(exc)
    if failure:
        if api_key: failure = failure.replace(api_key, '[REDACTED]')
        env.record('runner_error', {'error': failure})
        env.end('runner_error')
    env.end('one_model_call_completed')
    elapsed = round(time.perf_counter() - started, 3)
    env.metadata.update(model_calls=1, elapsed_seconds=elapsed)
    report = env.save()
    write_json(args.out / 'conversation.json', messages)
    write_json(args.out / 'react_steps.json', {'steps': [row] if row else []})
    render_one_step(args.out, initial, row)
    summary = {'run_dir': str(args.out.resolve()), 'episode_mode': 'one_step_full_email',
        'condition': args.policy_mode, 'model_calls': 1, 'tool_calls': env.calls,
        'submitted': report['submitted'], 'correct': report['correct'], 'accuracy': report['accuracy'],
        'end_reason': report['end_reason'], 'format_errors': int(row is not None and row['action'] is None),
        'elapsed_seconds': elapsed, 'skill_extraction_performed': False}
    if failure: summary['runner_error'] = failure
    if enable_thinking:
        summary.update(enable_thinking=True, temperature=temperature, top_p=top_p)
    if demonstrations:
        summary.update(condition='demonstrations_no_policy', demonstrations_count=metadata['demonstrations_count'])
    if skill:
        summary.update(condition='skill_no_policy', skill_provided=True,
                       skill_extraction_performed=metadata['skill_extraction_performed'])
    write_json(args.out / 'run_summary.json', summary)
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--policy-mode', choices=('given', 'hidden'), default='given')
    parser.add_argument('--task-instruction', type=Path)
    parser.add_argument('--demonstrations', type=Path, help='JSONL historical trajectories; requires hidden policy mode')
    parser.add_argument('--skill', type=Path, help='Model-generated classification skill; requires hidden policy mode')
    parser.add_argument('--base-url', default='http://127.0.0.1:18008/v1')
    parser.add_argument('--model', default='Qwen3-4B')
    parser.add_argument('--max-tokens', type=int, default=512)
    parser.add_argument('--timeout', type=int, default=120)
    parser.add_argument('--api-key-env', default='MAILBENCH_API_KEY')
    parser.add_argument('--enable-thinking', action='store_true')
    parser.add_argument('--temperature', type=float, default=0)
    parser.add_argument('--top-p', type=float)
    result = run(parser.parse_args())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(int(result['end_reason'] == 'runner_error'))
