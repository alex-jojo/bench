"""Explicit, minimal ReAct agent: short thought -> one action -> observation."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
if __package__:
    from .bench import ROOT, TOOLS, EmailEnvironment, write_json
else:
    from bench import ROOT, TOOLS, EmailEnvironment, write_json

def parse_decision(content):
    if not isinstance(content, str):
        raise ValueError("model output must be text")
    text = re.sub(r"<think>[\s\S]*?</think>", "", content).strip()
    fence = chr(96) * 3
    if text.startswith(fence):
        text = re.sub(r"^" + fence + r"(?:json)?\s*|\s*" + fence + r"$", "", text).strip()
    obj = json.loads(text)
    if not isinstance(obj, dict) or set(obj) != {"thought", "action"}:
        raise ValueError("output needs exactly thought and action")
    if not isinstance(obj["thought"], str) or not 1 <= len(obj["thought"]) <= 600:
        raise ValueError("thought must be a short nonempty decision summary")
    action = obj["action"]
    if not isinstance(action, dict) or set(action) != {"name", "arguments"}:
        raise ValueError("action needs name and arguments")
    if not isinstance(action["name"], str) or not isinstance(action["arguments"], dict):
        raise ValueError("invalid action name or arguments")
    return obj

def completion_payload(model, messages, max_tokens, *, enable_thinking=False, temperature=0, top_p=None):
    payload = {"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens,
               "stream": False, "chat_template_kwargs": {"enable_thinking": enable_thinking}}
    if top_p is not None:
        payload['top_p'] = top_p
    return payload


def split_native_thinking(content):
    """Keep native reasoning separate and parse actions only from the final answer."""
    if not isinstance(content, str):
        raise ValueError('model output must be text')
    if content.lstrip().startswith(('{', '```')) or '</think>' not in content:
        return '', content
    prefix, answer = content.rsplit('</think>', 1)
    reasoning = prefix.split('<think>', 1)[-1]
    return reasoning, answer.strip()


def completion(url, model, messages, max_tokens, api_key, timeout, *,
               enable_thinking=False, temperature=0, top_p=None):
    payload = completion_payload(model, messages, max_tokens, enable_thinking=enable_thinking,
                                 temperature=temperature, top_p=top_p)
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = "Bearer " + api_key
    request = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                                     headers=headers, method="POST")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))

def render_trace(run_dir, steps):
    fence = chr(96) * 3
    lines = ["# Qwen3-4B ReAct 实际轨迹", "",
             "Thought来自模型的简短决策说明；Action来自模型输出；Observation来自环境实际执行。", ""]
    for row in steps:
        lines += [f"## Step {row['step']}", "", "**Thought**", "", row.get("thought", "格式错误，未解析出有效决策。"),
                  "", "**Action**", "", fence + "json", json.dumps(row.get("action"), ensure_ascii=False, indent=2),
                  fence, "", "**Observation**", "", fence + "json",
                  json.dumps(row["observation"], ensure_ascii=False, indent=2), fence, ""]
    (run_dir / "react_trace.md").write_text("\n".join(lines), encoding="utf-8")

def run(args, complete=completion):
    if args.policy_mode == "given" and args.skill:
        raise ValueError("given-policy and supplied-skill conditions must be separate")
    if args.max_steps < 1 or args.max_tokens < 1:
        raise ValueError("budgets must be positive")
    context = ""
    if args.policy_mode == "given":
        context = (args.data / "designer/policy.md").read_text(encoding="utf-8")
    elif args.skill:
        context = args.skill.read_text(encoding="utf-8-sig").strip()
        if not context:
            raise ValueError("skill is empty")
    instruction = (args.data / "public/instruction.md").read_text(encoding="utf-8")
    system = (
        "你是一个ReAct邮件分类Agent。每轮先给出一句简短的下一步判断，然后只选择一个工具动作。"
        "只输出一个JSON对象，不输出Markdown或多个动作。格式如下："
        '{"thought":"一句简短判断","action":{"name":"工具名","arguments":{}}}。'
        "通过工具返回的Observation继续决策。先读取邮件事实再提交分类；提交后继续处理其他邮件，全部处理后finish。"
        "只能使用下面列出的工具，不能读取服务器文件、修改工具实现或自编工具结果。\n\n"
        + instruction + "\n工具定义：\n" + json.dumps(TOOLS, ensure_ascii=False)
    )
    if context:
        system += "\n本次明确提供的政策或skill：\n" + context
    else:
        system += "\n本次没有提供组织政策、skill或历史经验，作为无skill基线尝试。"
    metadata = {
        "source": "actual_model_api", "framework": "minimal_explicit_ReAct",
        "requested_model": args.model, "base_url": args.base_url, "policy_mode": args.policy_mode,
        "skill_provided": bool(args.skill), "enable_thinking": False, "temperature": 0,
        "max_output_tokens": args.max_tokens, "max_agent_steps": args.max_steps,
        "physical_gpu_index_for_model_service": int(os.environ.get("BENCH_GPU_INDEX", "8")),
        "context_sha256": hashlib.sha256(context.encode("utf-8")).hexdigest(),
    }
    env = EmailEnvironment(args.data, args.out, args.max_calls, args.limit, args.feedback, metadata)
    (args.out / "initial_prompt.md").write_text(system, encoding="utf-8")
    (args.out / "frozen_context.md").write_text(context, encoding="utf-8")
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": "初始Observation：" + json.dumps(env.observation(), ensure_ascii=False)}]
    steps = []
    api_key = os.environ.get(args.api_key_env, "")
    model_calls = 0
    started = time.perf_counter()
    failure = None
    try:
        for index in range(1, args.max_steps + 1):
            model_calls += 1
            env.record("model_request", {"step": index, "message_count": len(messages)})
            result = complete(args.base_url.rstrip("/") + "/chat/completions", args.model, messages,
                              args.max_tokens, api_key, args.timeout)
            content = result["choices"][0]["message"].get("content")
            if not isinstance(content, str):
                raise ValueError("model endpoint must return text content")
            env.record("assistant_message", {"step": index, "content": content,
                "response_model": result.get("model"), "usage": result.get("usage", {}),
                "finish_reason": result["choices"][0].get("finish_reason")})
            messages.append({"role": "assistant", "content": content})
            try:
                decision = parse_decision(content)
                action = decision["action"]
                observation = env.call(action["name"], action["arguments"])
                row = {"step": index, "thought": decision["thought"], "action": action,
                       "observation": observation, "usage": result.get("usage", {})}
            except (ValueError, KeyError, TypeError) as exc:
                observation = {"error": str(exc),
                    "format": '{"thought":"简短判断","action":{"name":"工具名","arguments":{}}}'}
                row = {"step": index, "action": None, "observation": observation}
                env.record("invalid_model_action", {"step": index, "error": str(exc)})
            steps.append(row)
            env.record("react_step", row)
            messages.append({"role": "user", "content": "Observation：" + json.dumps(observation, ensure_ascii=False)})
            write_json(args.out / "react_steps.json", {"steps": steps})
            if env.closed:
                break
        env.end("model_step_budget_exhausted")
    except (OSError, urllib.error.URLError, ValueError, KeyError, IndexError, TypeError, KeyboardInterrupt) as exc:
        failure = str(exc).replace(api_key, "[REDACTED]") if api_key else str(exc)
        env.record("runner_error", {"type": type(exc).__name__, "error": failure})
        env.end("runner_error")
    metadata.update(model_calls=model_calls, actual_react_steps=len(steps),
                    elapsed_seconds=round(time.perf_counter() - started, 3))
    env.metadata = metadata
    report = env.save()
    write_json(args.out / "conversation.json", messages)
    render_trace(args.out, steps)
    summary = {"run_dir": str(args.out.resolve()), "condition": args.policy_mode,
               "framework": "minimal_explicit_ReAct", "model_calls": model_calls,
               "tool_calls": env.calls, "submitted": report["submitted"], "total": report["total"],
               "accuracy": report["accuracy"], "end_reason": report["end_reason"],
               "elapsed_seconds": metadata["elapsed_seconds"],
               "format_errors": sum(s["action"] is None for s in steps)}
    write_json(args.out / "run_summary.json", summary)
    if failure:
        raise RuntimeError(failure)
    return summary

def main():
    parser = argparse.ArgumentParser(description="Qwen3-4B + 显式ReAct；实际调用模型与环境。")
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--base-url", default="http://127.0.0.1:18008/v1")
    parser.add_argument("--model", default="Qwen3-4B")
    parser.add_argument("--policy-mode", choices=("given", "hidden"), default="given")
    parser.add_argument("--skill", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--feedback", choices=("record_only", "label_after_submit"), default="record_only")
    parser.add_argument("--max-calls", type=int, default=80)
    parser.add_argument("--max-steps", type=int, default=100)
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--api-key-env", default="MAILBENCH_API_KEY")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args), ensure_ascii=False, indent=2))
        return 0
    except (OSError, RuntimeError, ValueError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
