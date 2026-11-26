"""Build the TK02–TK12 rule tables, single-step questions and answer keys."""
import json
import random
from collections import Counter

from .engine import advance
from .public import CASES, DATA, INSTANCES, PAIRS, comparison, load_public


def make_rules(rng):
    rules = {}
    for valve in PAIRS:
        sizes = [1, 2, 3]
        rng.shuffle(sizes)
        rules[valve] = {}
        for case, size in zip(CASES, sizes):
            tanks = rng.sample(range(4), size)
            signs = rng.choices((-1, 1), k=size)
            if size == 3:
                signs[1] = -signs[0]
            delta = [0] * 4
            for tank, sign in zip(tanks, signs):
                delta[tank] = sign
            rules[valve][case] = delta
    return rules


def make_questions(instance, rules, rng, seen):
    remaining = Counter((v, c) for v in PAIRS for c in CASES)
    # TK01 doubles V1/LOW, V2/HIGH and V3/EQUAL. Rotate this diagonal
    # so that each of the nine branches gets 16 questions across the suite.
    number = int(instance[2:])
    for index, valve in enumerate(PAIRS):
        remaining[valve, CASES[(number + index + 1) % 3]] += 1

    questions = []
    for target in ["floor", "above_ten"] + ["ordinary"] * 10:
        for _ in range(20000):
            low, high = (1, 9) if target == "ordinary" else (0, 10)
            before = [rng.randint(low, high) for _ in range(4)]
            valve = rng.choice(tuple(PAIRS))
            branch = valve, comparison(before, valve)
            if not remaining[branch] or tuple(before) in seen:
                continue
            raw = [x + d for x, d in zip(before, rules[valve][branch[1]])]
            if (min(raw) < 0) != (target == "floor") or (max(raw) > 10) != (target == "above_ten"):
                continue
            after = advance(rules, before, valve)
            if tuple(after) in seen or before == after:
                continue
            questions.append({"instance_id": instance, "before": before, "action": valve})
            seen.update((tuple(before), tuple(after)))
            remaining[branch] -= 1
            break
        else:
            raise ValueError(f"Could not fill {instance} ({target}) from remaining branches {remaining}")
    rng.shuffle(questions)
    questions = [dict(id=f"T{i:02}", **q) for i, q in enumerate(questions, 1)]
    answers = {q["id"]: advance(rules, q["before"], q["action"]) for q in questions}
    return questions, answers


def build_suite():
    # Reserve both endpoints of every existing TK01 observation and question.
    seen = {tuple(q["before"]) for q in load_public("questions.json")}
    original_key = json.loads((DATA / "private" / "answers.json").read_text(encoding="utf-8"))
    seen.update(tuple(state) for state in original_key.values())
    # The original twelve histories define the frozen test split.
    for history in load_public("histories.json")[:12]:
        seen.update((tuple(history["initial"]), tuple(history["goal"])))
        for step in history["steps"]:
            seen.update((tuple(step["before"]), tuple(step["after"])))

    files = {}
    for instance in INSTANCES[1:]:
        rng = random.Random(20261123 + int(instance[2:]))
        rules = make_rules(rng)
        questions, answers = make_questions(instance, rules, rng, seen)
        files[f"{instance}/private/rules.json"] = rules
        files[f"{instance}/public/questions.json"] = questions
        files[f"{instance}/private/answers.json"] = answers
    return files


if __name__ == "__main__":
    for name, content in build_suite().items():
        path = DATA.parent / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((json.dumps(content, indent=2) + "\n").encode("utf-8"))
