"""Native railway rules and released case inputs."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

import hashlib
from .build_histories import KEYS, read_rules
from .counterfactual import PAIRS, aligned_rules, answers, questions
from .prompts import map_context, prediction_messages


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
