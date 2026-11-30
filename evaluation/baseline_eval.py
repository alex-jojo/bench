"""Evaluate a baseline artifact with the task family's shared execution protocol."""
import argparse
from contextlib import ExitStack, contextmanager
from functools import partial
import hashlib
import json
import os
from tempfile import mkdtemp
from pathlib import Path
from uuid import uuid4

from .request_ledger import request_counts, send_request
from .baseline_suites import CONTROLS, FAMILIES, METHODS, Suite
from experiments.constrained_actions import JSON_PROTOCOL, generate_json_action
from skill_experiments.model import DEFAULT_SOLVER_TEMPERATURE, ContextLimit, Settings, publish, save, split_response
from skill_experiments.pipeline import observation_message

PROTOCOL = "shared_baseline_evaluation_v1"
PER_CASE = ("bge_top5", "skillpyramid")


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def case_skills(method, cases, skill_file=None, case_dir=None):
    if method in CONTROLS:
        if skill_file or case_dir:
            raise ValueError(f"{method} takes no skill artifact")
        return dict.fromkeys(cases, "")
    if method in PER_CASE:
        if not case_dir or skill_file:
            raise ValueError(f"{method} requires --case-skills DIR containing <case>/TASK_SKILL.md")
        if not case_dir.is_dir():
            raise FileNotFoundError(case_dir)
        paths = {qid: case_dir / qid / "TASK_SKILL.md" for qid in cases}
    else:
        if not skill_file or case_dir:
            raise ValueError(f"{method} requires one --skill-file")
        paths = dict.fromkeys(cases, skill_file)
    skills = {}
    for qid, path in paths.items():
        if method in PER_CASE and not path.is_file():
            continue
        skill = path.read_bytes().decode("utf-8")
        if not skill.strip():
            raise ValueError(f"Empty skill: {path}")
        skills[qid] = skill
    return skills


def chat_turn(client, settings, messages, budget, seed, folder, *, isolate_vllm_cache=False):
    payload = dict(model=settings.model, messages=messages, temperature=settings.temperature,
                   top_p=settings.top_p, max_tokens=budget, seed=seed,
                   extra_body={"top_k": settings.top_k,
                               "chat_template_kwargs": {"enable_thinking": settings.enable_thinking}})
    if isolate_vllm_cache:
        payload["extra_body"]["cache_salt"] = uuid4().hex
    save(folder / "request.json", payload)
    from openai import BadRequestError
    try:
        raw = send_request(folder, "answer", budget, lambda: client.chat.completions.create(**payload), attempts=3).model_dump()
    except BadRequestError as error:
        if error.code != "context_length_exceeded":
            raise
        raise ContextLimit(str(error)) from error
    save(folder / "response.json", raw)
    if raw["model"] != settings.model:
        raise ValueError(f"Requested {settings.model}, received {raw['model']}")
    return decode(raw)


def decode(raw):
    _, final, closed = split_response(raw)
    choice = raw["choices"][0]
    message = choice["message"]
    if not closed and isinstance(message.get("reasoning"), str) and "<think>" not in (message["content"] or ""):
        final, closed = message["content"] or "", True
    finish = choice["finish_reason"]
    return final, closed and finish == "stop", finish, raw


def completion_result(raw):
    choice, = raw["choices"]
    return choice["text"], choice["finish_reason"] == "stop", choice["finish_reason"], raw


def two_stage_turn(client, settings, messages, budget, seed, folder, *, tokenizer, isolate_vllm_cache):
    from openai import BadRequestError
    ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                        enable_thinking=settings.enable_thinking)
    params = dict(model=settings.model, seed=seed, temperature=settings.temperature, top_p=settings.top_p,
                  top_k=settings.top_k, max_tokens=min(budget, settings.context_window - len(ids)),
                  stop_token_ids=[151645, 151643], n=1)

    def post(payload):
        try:
            stage = "reasoning" if payload.get("return_token_ids") else "answer"
            return send_request(folder, stage, payload["max_tokens"],
                                lambda: client.post("/completions", cast_to=object, body=payload), attempts=3)
        except BadRequestError as error:
            if error.code != "context_length_exceeded":
                raise
            raise ContextLimit(str(error)) from error

    output = generate_json_action(post, tokenizer, ids, messages, params, {"turn_budget": budget}, folder,
                                  str(client.base_url), isolate_vllm_cache=isolate_vllm_cache)
    return completion_result(output.raw)


def run_case(suite, case, method, skill, folder, settings, client, *, generate=None):
    from experiments.four_systems.experiment import stable_seed
    session = suite.session(case)
    messages = suite.opening(case, method, skill, session)
    initial = list(messages)
    steps = []
    budget = settings.test_tokens
    while True:
        number = len(steps) + 1
        final, usable, finish, raw = (generate or chat_turn)(client, settings, messages, budget,
            stable_seed(f"{suite.instance}/{case}/{number}"), folder / f"turn-{number:02}")
        step = {"step": number, "final": final, "finish_reason": finish, "model": raw["model"],
                "usage": raw.get("usage")}
        if session is None:
            grade = suite.single_grade(case, final if usable else "")
            steps.append(step)
            break
        if suite.prefix == "CU01S":
            receipt = session.step(final if usable else "")
            transition = {"observation": receipt, "parse_error": receipt.get("invalid_action")}
        elif suite.prefix == "CU":
            receipt = session.step(final, usable=usable)
            transition = {"observation": receipt, "parse_error": receipt.get("parse_error")}
        else:
            transition = session.step(final, usable=usable)
            receipt = transition["observation"]
        steps.append({**step, **transition})
        if session.done:
            grade = session.grade() if callable(session.grade) else session.grade
            break
        feedback = (json.dumps(receipt) if suite.prefix == "CU01S" else observation_message(session, receipt))
        messages.extend([{"role": "assistant", "content": final if usable else ""},
                         {"role": "user", "content": feedback}])
    success = next(grade[k] for k in ("task_success", "success", "exact") if k in grade)
    result = {"id": case, "tested": True, "success": success, "grade": grade, "model_calls": len(steps),
              "format_errors": sum(step.get("parse_error") is not None for step in steps)}
    save(folder / "episode.json", {"initial_messages": initial, "steps": steps, "result": result})
    return result


def run_interactive_case(suite, qid, method, skill, folder, runner, feedback, *, turn_prompt="default", **play_options):
    env = suite.interactive
    question = suite.questions[qid]
    context = env.rules() if method == "given_rules" else skill
    grade = env.play(method, question, context, runner, show_step_rewards=feedback == "step",
                     turn_prompt=turn_prompt, **play_options)
    if type(grade["exact"]) is not bool:
        raise ValueError(f"Missing grading key for {suite.instance}/{qid}")
    log = json.loads((env.base / method / "cases" / qid / "episode.json").read_bytes())
    row = {"id": qid, "tested": True, "success": grade["exact"], "grade": grade,
           "model_calls": len(log), "format_errors": sum(not turn["usable"] for turn in log)}
    opening = env.case_opening(question, method, context, show_step_rewards=feedback == "step", turn_prompt=turn_prompt)
    save(folder / "episode.json", {"initial_messages": opening, "steps": log, "result": row})
    return row


@contextmanager
def evaluation_output(destination):
    with publish(destination) as stage:
        try:
            yield stage
        except BaseException:
            # Keep failed HTTP attempts available for accounting and diagnosis.
            failed = Path(mkdtemp(prefix=destination.name + ".failed-", dir=destination.parent))
            stage.rename(failed / "run")
            save(failed / "request_counts.json", request_counts(failed / "run"))
            raise


def evaluate(suite, method, skills, destination, *, model, base_url, tokenizer=None, metadata=None,
             cases=None, feedback="hidden", isolate_vllm_cache=False, test_tokens=None,
             context_window=Settings.context_window, refinement_dir=None, require_actual=True):
    if method not in METHODS:
        raise ValueError(f"Unknown held-out comparison method: {method}")
    if len(suite.questions) != 12:
        raise ValueError(f"Expected twelve distinct held-out cases for {suite.instance}")
    cases = list(suite.questions if cases is None else cases)
    if not cases or len(set(cases)) != len(cases) or not set(cases) <= suite.questions.keys():
        raise ValueError("Expected distinct published case IDs")
    if feedback != "hidden" and suite.protocol != "interactive":
        raise ValueError("Step feedback applies only to interactive multi-select")
    if isolate_vllm_cache and suite.protocol == "interactive":
        raise ValueError("vLLM cache isolation is supported for non-interactive evaluation")
    if destination.exists():
        raise FileExistsError(f"Choose a fresh output directory: {destination}")
    if method == "skillrefiner":
        from skill_experiments.skillrefiner import verified_refinement
        if refinement_dir is None:
            # The staged state worker writes method/frozen and scores method/test/<case>.
            if destination.parent.name != "test" or cases != [destination.name]:
                raise ValueError("SkillRefiner evaluation requires the selected frozen refinement directory")
            refinement_dir = destination.parent.parent / "frozen"
        folder = Path(refinement_dir)
        verified = verified_refinement(folder, suite.refinement_adapter(folder), suite.instance,
                                       skills.values(), require_actual=require_actual)
        metadata = {**(metadata or {}), **verified}
    missing = [q for q in cases if q not in skills]
    settings = Settings(model=model, temperature=DEFAULT_SOLVER_TEMPERATURE,
                        test_tokens=Settings.test_tokens if test_tokens is None else test_tokens,
                        context_window=context_window)
    generate = partial(chat_turn, isolate_vllm_cache=True) if isolate_vllm_cache else chat_turn
    answer_protocol = None
    with evaluation_output(destination) as stage, ExitStack() as stack:
        if suite.protocol == "interactive":
            from experiments.four_systems.experiment import ACTION_PROTOCOLS, Model
            answer_protocol = ACTION_PROTOCOLS[suite.prefix]
            env = suite.interactive
            env.base = stage / "native"
            runner = Model(suite.instance, stage, base_url=base_url, tokenizer_path=tokenizer,
                           model_name=model, temperature=settings.temperature, numbered_calls=True,
                           test_tokens=settings.test_tokens, context_window=settings.context_window)
        else:
            from openai import OpenAI
            client = stack.enter_context(OpenAI(base_url=base_url, api_key=os.getenv("OPENAI_COMPATIBLE_API_KEY", "dummy"),
                                                timeout=settings.timeout, max_retries=0))
            if suite.family in ("boolean", "state_prediction", "multi_select"):
                from transformers import AutoTokenizer
                path = tokenizer or Path(__file__).resolve().parents[1] / "storage/models/Qwen3-4B"
                encoder = AutoTokenizer.from_pretrained(str(path), local_files_only=True)
                generate = partial(two_stage_turn, tokenizer=encoder, isolate_vllm_cache=isolate_vllm_cache)
                answer_protocol = JSON_PROTOCOL
        rows = []
        for qid in cases:
            if qid not in skills:
                save(stage / "cases" / qid / "unscored.json", {"id": qid, "reason": "missing_case_skill"})
                continue
            skill = skills[qid]
            folder = stage / "cases" / qid
            try:
                if suite.protocol == "interactive":
                    row = run_interactive_case(suite, qid, method, skill, folder, runner, feedback)
                else:
                    row = run_case(suite, qid, method, skill, folder, settings, client, generate=generate)
            except ContextLimit as error:
                missing.append(qid)
                save(folder / "unscored.json", {"id": qid, "reason": "context_limit", "detail": str(error)})
                continue
            rows.append(row)
        correct = sum(r["success"] for r in rows)
        metrics = {**(metadata or {}), "evaluation_protocol": PROTOCOL, "family": suite.family,
                   "instance": suite.instance, "protocol": suite.protocol, "method": method, "model": model,
                   "endpoint": base_url, "feedback": feedback, "case_ids": cases,
                   "settings": {k: getattr(settings, k) for k in ("test_tokens", "context_window", "temperature", "top_p", "top_k", "enable_thinking")},
                   "planned": len(cases), "total": len(rows),
                   "correct": correct, "accuracy": correct / len(rows) if rows else None,
                   "status": "partial" if missing else "complete", "missing_cases": missing,
                   "skill_sha256_by_case": {q: sha(skills[q]) for q in cases if skills.get(q)},
                   "cases": rows, "test_model_calls": sum(r["model_calls"] for r in rows),
                   "format_errors": sum(r["format_errors"] for r in rows)}
        if isolate_vllm_cache:
            metrics["cache_isolation"] = "vllm_per_request"
        if answer_protocol:
            metrics["answer_protocol"] = answer_protocol
        if suite.protocol == "interactive" and (turn_prompt := env.turn_prompt(method)):
            metrics["turn_prompt"] = turn_prompt
        for field in ("report_partial_score", "process_rate", "success_and_optimal",
                      "necessary_output_process_score", "qualified_call_efficiency"):
            if rows and all(field in r["grade"] for r in rows):
                values = [r["grade"][field] for r in rows if r["grade"][field] is not None]
                if len(values) != len(rows):
                    metrics[field + "_scored_cases"] = len(values)
                if not values:
                    continue
                total = sum(values)
                metrics["mean_" + field] = total / len(values)
                if field == "success_and_optimal":
                    metrics[field] = total
        if rows and "process_rate" in rows[0]["grade"]:
            metrics["full_process_cases"] = sum(row["grade"]["process_rate"] == 1 for row in rows)
        if rows and "report_score_version" in rows[0]["grade"]:
            metrics["report_score_version"] = rows[0]["grade"]["report_score_version"]
        request_files = "calls/*/*request.json" if suite.protocol == "interactive" else "cases/*/turn-*/*request.json"
        metrics["recorded_test_requests"] = sum(1 for _ in stage.glob(request_files))
        metrics.update(request_counts(stage))
        save(stage / "metrics.json", metrics)
    return metrics


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=FAMILIES)
    parser.add_argument("instance")
    parser.add_argument("method", choices=METHODS)
    parser.add_argument("--protocol", choices=("interactive", "selection"))
    parser.add_argument("--case")
    parser.add_argument("--histories", type=Path, help="Published floor-plan TRAINING20.jsonl for direct20")
    parser.add_argument("--skill-file", type=Path)
    parser.add_argument("--case-skills", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--base-url", default=os.getenv("OPENAI_COMPATIBLE_BASE_URL"), help="Model API root ending in /v1")
    parser.add_argument("--model", default=os.getenv("OPENAI_COMPATIBLE_MODEL", "Qwen3-4B"))
    parser.add_argument("--isolate-vllm-cache", action="store_true",
                        help="Send a unique cache_salt on each non-interactive vLLM request")
    parser.add_argument("--tokenizer", type=Path, help="Local model tokenizer for two-stage decoding")
    parser.add_argument("--test-tokens", type=int, help=f"Output-token limit per test turn (default: {Settings.test_tokens})")
    parser.add_argument("--feedback", choices=("hidden", "step"), default="hidden")
    args = parser.parse_args(argv)
    if not args.base_url or args.out.exists():
        parser.error("Supply a model endpoint and a fresh output directory")
    suite = Suite(args.family, args.instance, protocol=args.protocol)
    if args.histories:
        if (args.method, suite.prefix) != ("direct20", "FP"):
            parser.error("--histories applies to Floor Plan direct20")
        suite.inputs.history_path = args.histories.resolve()
    cases = [args.case] if args.case else list(suite.questions)
    if any(case not in suite.questions for case in cases):
        parser.error("Unknown held-out case")
    skills = case_skills(args.method, cases, args.skill_file, args.case_skills)
    refinement_dir = None
    if args.method == "skillrefiner":
        refinement_dir = args.skill_file.parent
        if (refinement_dir / "refinement/FROZEN.json").is_file():
            refinement_dir = refinement_dir / "refinement"
    result = evaluate(suite, args.method, skills, args.out, model=args.model, base_url=args.base_url,
                      cases=cases, refinement_dir=refinement_dir, feedback=args.feedback, tokenizer=args.tokenizer,
                      test_tokens=args.test_tokens,
                      isolate_vllm_cache=args.isolate_vllm_cache)
    print(f"{result['correct']}/{result['total']} correct; {result['total']}/{result['planned']} scored")
    return int(result["status"] != "complete")


if __name__ == "__main__":
    raise SystemExit(main())
