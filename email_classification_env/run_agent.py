"""Run an actual chat-completions model using a small JSON-action ReAct loop."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from bench import ROOT, TOOLS, EmailEnvironment, write_json

def parse_action(content):
    if not isinstance(content, str):
        raise ValueError("model message content must be text")
    text = re.sub(r"<think>[\s\S]*?</think>", "", content).strip()
    if text.startswith("~~~"):
        text = re.sub(r"^~~~(?:json)?\s*|\s*~~~$", "", text).strip()
    if text.startswith(chr(96) * 3):
        text = re.sub(r"^" + chr(96) * 3 + r"(?:json)?\s*|\s*" + chr(96) * 3 + r"$", "", text).strip()
    value = json.loads(text)
    if not isinstance(value, dict) or set(value) != {"tool", "arguments"}:
        raise ValueError("one action must contain exactly tool and arguments")
    if not isinstance(value["tool"], str) or not isinstance(value["arguments"], dict):
        raise ValueError("invalid tool or arguments")
    return value

def chat_request(url, model, messages, api_key="", max_tokens=1536, timeout=120):
    body = {"model": model, "messages": messages, "temperature": 0, "max_tokens": max_tokens, "stream": False}
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = "Bearer " + api_key
    request = urllib.request.Request(url, data=json.dumps(body, ensure_ascii=False).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        result = json.loads(response.read().decode("utf-8"))
    return result

def run(args):
    if args.policy_mode == "given" and args.skill:
        raise ValueError("use hidden mode when evaluating a supplied skill")
    if args.max_rounds < 1 or args.max_tokens < 1:
        raise ValueError("round and token limits must be positive")
    data = args.data.resolve()
    instruction = (data / "public/instruction.md").read_text(encoding="utf-8")
    context = ""
    if args.policy_mode == "given":
        context = (data / "designer/policy.md").read_text(encoding="utf-8")
    elif args.skill:
        context = args.skill.read_text(encoding="utf-8-sig").strip()
        if not context:
            raise ValueError("skill is empty")
    system = (
        "你是邮件分类Agent。通过下面四个工具完成任务。每轮只输出一个JSON对象："
        '{"tool":"工具名","arguments":{...}}。不要输出Markdown或多个动作。'
        "可在submit_priority的reason字段写简短依据。工具返回只描述已发生的交互。"
        "不得假定自己可以读取服务器文件或修改工具实现。\n\n"
        + instruction + "\n\n工具定义：\n" + json.dumps(TOOLS, ensure_ascii=False)
    )
    if context:
        system += "\n\n本次提供的政策或skill：\n" + context
    else:
        system += "\n\n本次没有提供组织政策或历史经验。这是无skill基线，请按当前可得信息尝试。"
    endpoint = args.base_url.rstrip("/") + "/chat/completions"
    if not endpoint.startswith(("http://", "https://")):
        raise ValueError("base URL must use http or https")
    env = EmailEnvironment(data, args.out, args.max_calls, args.limit, args.feedback, {
        "source": "actual_model_api", "requested_model": args.model, "base_url": args.base_url,
        "policy_mode": args.policy_mode, "skill_provided": bool(args.skill),
        "context_sha256": hashlib.sha256(context.encode("utf-8")).hexdigest(),
        "framework": "JSON-action observe-act loop", "temperature": 0,
    })
    (args.out / "initial_prompt.md").write_text(system, encoding="utf-8")
    (args.out / "frozen_context.md").write_text(context, encoding="utf-8")
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": json.dumps(env.observation(), ensure_ascii=False)}]
    api_key = os.environ.get(args.api_key_env, "")
    requests_made = 0
    try:
        for round_index in range(1, args.max_rounds + 1):
            env.record("model_request", {"round": round_index, "message_count": len(messages)})
            requests_made += 1
            result = chat_request(endpoint, args.model, messages, api_key, args.max_tokens, args.timeout)
            content = result["choices"][0]["message"].get("content")
            if not isinstance(content, str):
                raise ValueError("API did not return text content; this adapter expects JSON-action text")
            env.record("assistant_message", {"round": round_index, "content": content,
                "response_model": result.get("model"), "usage": result.get("usage", {})})
            messages.append({"role": "assistant", "content": content})
            try:
                action = parse_action(content)
                observation = env.call(action["tool"], action["arguments"])
            except (ValueError, TypeError, KeyError) as exc:
                observation = {"error": str(exc), "hint": '只输出一个 {"tool":"...","arguments":{...}} 对象。'}
                env.record("invalid_model_action", {"round": round_index, "error": str(exc)})
            messages.append({"role": "user", "content": "环境返回：" + json.dumps(observation, ensure_ascii=False)})
            if env.closed:
                break
        env.end("model_round_budget_exhausted")
    except (urllib.error.URLError, OSError, ValueError, KeyError, IndexError, TypeError, KeyboardInterrupt) as exc:
        error = str(exc).replace(api_key, "[REDACTED]") if api_key else str(exc)
        env.record("runner_error", {"type": type(exc).__name__, "message": error})
        env.end("runner_error")
        env.metadata["api_requests_attempted"] = requests_made
        env.save()
        write_json(args.out / "conversation.json", messages)
        raise RuntimeError("model run did not finish: " + error) from exc
    env.metadata["api_requests_attempted"] = requests_made
    report = env.save()
    write_json(args.out / "conversation.json", messages)
    return {"run_dir": str(args.out.resolve()), "model_requests": requests_made, "tool_calls": env.calls,
            "submitted": report["submitted"], "total": report["total"], "accuracy": report["accuracy"],
            "end_reason": report["end_reason"], "policy_mode": args.policy_mode}

def main(argv=None):
    parser = argparse.ArgumentParser(description="真实模型API试跑；需先启动兼容chat/completions的服务。")
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000/v1")
    parser.add_argument("--model", default="Qwen3-4B")
    parser.add_argument("--policy-mode", choices=("given", "hidden"), default="given")
    parser.add_argument("--skill", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--feedback", choices=("record_only", "label_after_submit"), default="record_only")
    parser.add_argument("--max-calls", type=int, default=80)
    parser.add_argument("--max-rounds", type=int, default=100)
    parser.add_argument("--max-tokens", type=int, default=1536)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--api-key-env", default="MAILBENCH_API_KEY")
    args = parser.parse_args(argv)
    try:
        print(json.dumps(run(args), ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, RuntimeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
