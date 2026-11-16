"""Select twelve existing MX test emails per instance using Boolean coverage."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import tempfile
from collections import Counter
from pathlib import Path

from .english_mail import RULE_FAMILY, english, english_jsonl, english_training
from .io_utils import read_json, write_json
from .policy import LABELS, classify


SOURCE_VERSION = "simple_bool_v4_mixed20_unique_newtest30_v1"
VERSION = "simple_bool_v4_mixed20_coretest12_v1"
FACTORS = "abcdef"
BODY_FACTS = {
    "a": ("Our technical team has confirmed that the internal processing service is running normally.",
          "Our technical team has confirmed that the internal processing service has failed and has not yet recovered."),
    "b": ("The customer has confirmed that their work is proceeding normally and is unaffected.",
          "The customer has confirmed that their work is blocked and cannot proceed for now."),
    "c": ("We have verified that a workaround is available for this request.",
          "There is currently no workaround available for this request."),
    "d": ("We have not agreed on a delivery date or completion deadline for this request.",
          "Both parties have agreed that delivery must be completed by 09:00 on November 10."),
    "f": ("Please follow up on the usual schedule and acknowledge receipt.",
          "This is urgent. Please act immediately and reply as soon as possible."),
}


def features(row):
    mail = english(row["initial_observation"]["email"])
    if row["id"] != mail["id"]:
        raise ValueError("question and email IDs differ")
    lines = mail["body"].splitlines()
    state = {"e": {"Project Specialist": 0, "Chief Operating Officer": 1}[mail["from"]["role"]]}
    for factor, (off, on) in BODY_FACTS.items():
        if lines.count(off) + lines.count(on) != 1:
            raise ValueError(f"{row['id']} has ambiguous source wording for {factor}")
        state[factor] = int(on in lines)
    return state


def read_policy(path):
    text = path.read_text(encoding="utf-8")
    rules = []
    for number, expression, label in re.findall(
        r"^([123])\. If ([a-f](?: (?:AND|OR) [a-f])*), submit (P[0-3]); otherwise continue\.$",
        text, re.MULTILINE,
    ):
        if int(number) != len(rules) + 1:
            raise ValueError(f"invalid rule order in {path}")
        terms = [term.replace(" AND ", "") for term in expression.split(" OR ")]
        rules.append({"label": label, "any_of": terms})
    default = re.findall(r"^4\. If none of the conditions matches, submit (P[0-3])\.$",
                         text, re.MULTILINE)
    factors = "".join(term for rule in rules for term in rule["any_of"])
    if (len(rules) != 3 or len(default) != 1 or sorted(factors) != list(FACTORS)
            or {rule["label"] for rule in rules} | set(default) != set(LABELS)):
        raise ValueError(f"unexpected policy in {path}")
    return {"rules": rules, "default": default[0]}


def coverage(state, policy, label):
    rules = policy["rules"]
    hits = [any(all(state[factor] for factor in term) for term in rule["any_of"]) for rule in rules]
    first = next((i for i, hit in enumerate(hits) if hit), len(rules))
    signals = {("rule_results", "".join(str(int(hit)) for hit in hits))}
    for i, rule in enumerate(rules[:first + 1]):
        local = sorted("".join(rule["any_of"]))
        signals.add(("evaluated_rule", str(i + 1), "".join(str(state[factor]) for factor in local)))
    for i in range(first + 1, len(rules)):
        if hits[i]:
            signals.add(("precedence", str(first + 1), str(i + 1)))
    for factor in FACTORS:
        changed = classify({**state, factor: 1 - state[factor]}, policy)
        if changed != label:
            signals.add(("single_factor_boundary", factor, label, changed))
    return signals


def select(labels, signals):
    # The optimizer is only needed to rebuild the frozen split.
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp

    universe = sorted(set().union(*signals))
    groups = [
        {"rule_results"},
        {"single_factor_boundary"},
        {"evaluated_rule", "precedence"},
    ]
    size = len(labels)
    weight = 12 * size + 1
    # Once Boolean coverage ties, prefer more classes at or above three cases.
    balance_start = size + len(universe)
    objective = list(range(1, size + 1)) + [0] * len(universe) + [-weight] * len(LABELS)
    weight *= len(LABELS) + 1
    for group in groups:
        columns = [size + i for i, item in enumerate(universe) if item[0] in group]
        for column in columns:
            objective[column] = -weight
        weight *= len(columns) + 1

    # Each selected signal needs at least one selected email that covers it.
    matrix = np.zeros((len(LABELS) + len(universe) + 1, len(objective)))
    for i, label in enumerate(LABELS):
        matrix[i, :size] = [item == label for item in labels]
        matrix[i, balance_start + i] = -1
    for i, signal in enumerate(universe):
        row = len(LABELS) + i
        matrix[row, :size] = [int(signal in items) for items in signals]
        matrix[row, size + i] = -1
    matrix[-1, :size] = 1
    result = milp(
        objective, integrality=np.ones(len(objective)), bounds=Bounds(0, 1),
        constraints=LinearConstraint(matrix, [2] * len(LABELS) + [0] * len(universe) + [12],
                                     [np.inf] * (len(LABELS) + len(universe)) + [12]),
        options={"mip_rel_gap": 0},
    )
    if not result.success:
        raise ValueError(f"could not select the core split: {result.message}")
    return [i for i, selected in enumerate(result.x[:size]) if selected > 0.5]


def build_instance(source, target):
    test = source / "test30"
    raw_questions = (test / "public/questions.jsonl").read_bytes().splitlines(keepends=True)
    questions = [json.loads(line) for line in raw_questions]
    ids = [question["id"] for question in questions]
    key = read_json(test / "author/answer_key.json")
    answers = {row["id"]: row for row in key["answers"]}
    if len(ids) != 30 or len(set(ids)) != 30 or len(key["answers"]) != 30 or set(ids) != answers.keys():
        raise ValueError(f"inconsistent source test questions and answers in {source.name}")
    policy = read_policy(source / "author/policy.md")
    states = [features(question) for question in questions]
    assignments = [tuple(state[factor] for factor in FACTORS) for state in states]
    training_rows = (source / "training20/trajectories.jsonl").read_bytes().splitlines()
    training_assignments = {tuple(features(row)[factor] for factor in FACTORS)
                            for row in map(json.loads, training_rows)}
    if (len(training_rows) != 20 or len(training_assignments) != 20
            or len(set(assignments)) != 30 or set(assignments) & training_assignments):
        raise ValueError(f"training/test Boolean assignments are not unique and disjoint in {source.name}")
    labels = [answers[ident]["correct_label"] for ident in ids]
    if [classify(state, policy) for state in states] != labels:
        raise ValueError(f"source answers disagree with the Boolean policy in {source.name}")
    signals = [coverage(state, policy, label) for state, label in zip(states, labels)]
    picked = select(labels, signals)
    counts = Counter(labels[i] for i in picked)
    if len(picked) != 12 or any(counts[label] < 2 for label in LABELS):
        raise ValueError(f"selection violates the size or class limits in {source.name}")
    selected_ids = [ids[i] for i in picked]
    available = set().union(*signals)
    retained = set().union(*(signals[i] for i in picked))

    shutil.copytree(source / "author", target / "author")
    write_json(target / "author/policy.json", policy)
    training_path = source / "training20/trajectories.jsonl"
    translated, contract = english_training(training_path)
    shutil.copytree(source / "training20", target / "training20")
    (target / "training20/trajectories.jsonl").write_bytes(translated)
    write_json(target / "training20/LABEL_CONTRACT.json", contract)
    compact_test = target / "test12"
    public = compact_test / "public/questions.jsonl"
    public.parent.mkdir(parents=True)
    public.write_bytes(english_jsonl(questions[i] for i in picked))
    write_json(compact_test / "author/answer_key.json", {**key, "answers": [answers[i] for i in selected_ids]})
    return {
        "selected_ids": selected_ids,
        "class_counts": {label: counts[label] for label in LABELS},
        "available_coverage": dict(sorted(Counter(item[0] for item in available).items())),
        "retained_coverage": dict(sorted(Counter(item[0] for item in retained).items())),
        "omitted_coverage": sorted(available - retained),
        "cases": [{"id": ids[i], "bits": "".join(map(str, assignments[i])),
                   "label": labels[i], "coverage": sorted(signals[i])} for i in picked],
    }


def build(source, out):
    suite = read_json(source / "SUITE.json")
    instances = [f"MX{i:02d}" for i in range(1, 13)]
    if suite["version"] != SOURCE_VERSION or suite["instances"] != instances:
        raise ValueError("expected the frozen MX01–MX12 30-question suite")
    if out.exists() or out.is_symlink():
        raise FileExistsError(out)
    with tempfile.TemporaryDirectory(dir=out.parent, prefix=".mail_core12_") as temp:
        staged = Path(temp) / "suite"
        audit = {}
        for name in instances:
            audit[name] = build_instance(source / "instances" / name, staged / "instances" / name)
        (staged / "RULE_FAMILY_CONSTRAINT.md").write_bytes(RULE_FAMILY.encode("utf-8"))
        write_json(staged / "SUITE.json", {
            **suite, "language": "en", "version": VERSION, "test_version": "core_disjoint12",
            "source_version": SOURCE_VERSION, "test_count_per_instance": 12, "test_count": 144,
        })
        write_json(staged / "author/CORE_SELECTION.json", {
            "source": str(source.resolve()), "source_test_count": 360, "test_count": 144,
            "minimum_cases_per_class": 2,
            "coverage_priority": [
                ["evaluated_rule", "precedence"], ["single_factor_boundary"], ["rule_results"],
            ],
            "instances": audit,
        })
        if out.exists() or out.is_symlink():
            raise FileExistsError(out)
        staged.rename(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    build(args.source, args.out)
    print(f"MX01–MX12: 12 tests each, 144 total ({args.out})")


if __name__ == "__main__":
    main()
