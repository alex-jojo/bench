"""Run paired direct and given-rules predictions on a local Qwen3 endpoint."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from .build_histories import KEYS, read_rules
from .counterfactual import PAIRS, aligned_rules, answers, questions
from .prompts import map_context, prediction_messages
from .scoring import parse_map, rescore


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def instance_rules(instance, pairs, table=None):
    if table is None:
        table = read_rules()[instance]
    _, table = aligned_rules(instance, table)
    rules = {}
    for key, (pair, *edits) in zip(KEYS, table):
        assert pairs[key] == pair
        rules[key] = {relation: ("add " if edit[0] == "+" else "remove ") + edit[1:]
                      for relation, edit in zip(("direct", "indirect", "disconnected"), edits)}
    return rules


def build_cases():
    jobs = []
    for instance, table in read_rules().items():
        rules = instance_rules(instance, PAIRS, table)
        gold = answers(instance)
        for stimulus, q in questions(instance).items():
            for condition in ("direct", "given_rules"):
                seed_key = stimulus if condition == "direct" else f"{instance}/{stimulus}"
                seed = int.from_bytes(hashlib.sha256(seed_key.encode()).digest()[:4], "big") % (2**31-1)
                user = {}
                if condition == "given_rules":
                    user["rules"] = rules
                user.update(before=q["before"], action=q["action"])
                messages = prediction_messages(user, environment=map_context(PAIRS))
                jobs.append((condition, instance, stimulus, messages, seed, gold[stimulus]))
    return jobs


def requests_and_answers():
    for condition, instance, case, messages, seed, expected in build_cases():
        request = dict(model="Qwen3-4B", messages=messages, seed=seed, temperature=0.6,
                       top_p=0.95, top_k=20, max_tokens=4096,
                       chat_template_kwargs={"enable_thinking": True})
        yield dict(instance=instance, id=case, condition=condition, request=request), expected


def export(out):
    out.mkdir(parents=True, exist_ok=True)
    with (out / "requests.jsonl").open("w", encoding="utf-8") as stream:
        seen_direct = set()
        for job, _ in requests_and_answers():
            if job["condition"] == "direct":
                if job["id"] in seen_direct:
                    continue
                seen_direct.add(job["id"])
                job = {**job, "instance": "shared"}
            print(json.dumps(job), file=stream)


def score(out):
    summary = {}
    results = []
    for job, expected in requests_and_answers():
        condition, instance, case = job["condition"], job["instance"], job["id"]
        source = "shared" if condition == "direct" else instance
        raw = read(out / "responses" / condition / source / (case + ".json"))
        assert raw["model"] == job["request"]["model"]
        choice, = raw["choices"]
        content = choice["message"].get("content")
        if content and ("<think>" in content or "</think>" in content):
            from skill_experiments.model import split_response
            _, content, _ = split_response(raw)
        predicted = parse_map(content)
        correct = predicted == sorted(expected)
        counts = summary.setdefault(condition, {}).setdefault(instance, Counter())
        counts.update(total=1, correct=int(correct), invalid=int(predicted is None))
        results.append(dict(condition=condition, instance=instance, id=case, stimulus=case, expected=expected,
                            content=content, predicted=predicted, correct=correct,
                            finish_reason=choice["finish_reason"]))
    assert len(results) == len({(v["condition"], v["instance"], v["id"]) for v in results}) == 288
    (out / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    (out / "scored.jsonl").write_text("".join(json.dumps(row) + "\n" for row in results))
    rescore(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("export", "score"))
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    (export if args.action == "export" else score)(args.out)
