"""Run paired direct and given-rules predictions on a local Qwen3 endpoint."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from .build_histories import KEYS, ROOT, read_rules
from .prompts import map_context, prediction_messages
from .scoring import parse_map, rescore


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def instance_rules(instance, pairs, table=None):
    if table is None:
        table = read_rules()[instance]
    rules = {}
    for key, (pair, *edits) in zip(KEYS, table):
        assert pairs[key] == pair
        rules[key] = {relation: ("add " if edit[0] == "+" else "remove ") + edit[1:]
                      for relation, edit in zip(("direct", "indirect", "disconnected"), edits)}
    return rules


def build_cases():
    jobs = []
    for instance, table in read_rules().items():
        folder = ROOT / "data" / instance
        pairs = read(folder / "public/inspection_pairs.json")
        rules = instance_rules(instance, pairs, table)
        answers = read(folder / "private/answers.json")
        for q in read(folder / "public/questions.json"):
            seed = int.from_bytes(hashlib.sha256(f"{instance}/{q['id']}".encode()).digest()[:4], "big") % (2**31-1)
            for condition in ("direct", "given_rules"):
                user = {}
                if condition == "given_rules":
                    user["rules"] = rules
                user.update(before=q["before"], action=q["action"])
                messages = prediction_messages(user, environment=map_context(pairs))
                jobs.append((condition, instance, q["id"], messages, seed, answers[q["id"]]))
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
        for job, _ in requests_and_answers():
            print(json.dumps(job), file=stream)


def score(out):
    summary = {}
    results = []
    for job, expected in requests_and_answers():
        condition, instance, case = job["condition"], job["instance"], job["id"]
        raw = read(out / "responses" / condition / instance / (case + ".json"))
        assert raw["model"] == job["request"]["model"]
        choice, = raw["choices"]
        content = choice["message"].get("content")
        predicted = parse_map(content)
        correct = predicted == sorted(expected)
        counts = summary.setdefault(condition, {}).setdefault(instance, Counter())
        counts.update(total=1, correct=int(correct), invalid=int(predicted is None))
        results.append(dict(condition=condition, instance=instance, id=case, expected=expected,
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
