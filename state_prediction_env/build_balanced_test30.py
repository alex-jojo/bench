"""LEGACY early-P01 only: build 30 questions stratified by changed cells.

This does not construct or revise the P01-P12 repaired-v4 suite.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import shutil
from collections import Counter
from pathlib import Path

from .build import WORKSPACE, sha, training_observations, write_json, write_text
from .evaluate import score
from .legacy_english import write_english_dataset
from .mechanism import BUTTONS, SHORTCUTS, advance, board, metadata, shortcut
from .session import read_questions

VERSION = "p01_state_prediction_test30_balanced_v3"
PARENT = WORKSPACE / "output/p01_state_prediction_test30_20261104_v2/data"
OUT = WORKSPACE / "output/p01_state_prediction_test30_balanced_v3"
SEED = 2026110530

# (button, source before, linked neighbor before). None omits the last constraint.
ROLES = {
    "self_only": [
        ("C", 0, None), ("E", 0, None), ("E", 1, None), ("I", 1, None),
        ("A", 0, 0), ("D", 0, 1), ("H", 0, 0),
        ("B", 0, 0), ("F", 0, 1), ("G", 1, None),
    ],
    "right_link": [
        ("A", 1, 0), ("A", 1, 0), ("A", 1, 1), ("A", 1, 1),
        ("D", 1, 0), ("D", 1, 0), ("D", 1, 1),
        ("H", 1, 0), ("H", 1, 1), ("H", 1, 1),
    ],
    "left_link": [
        ("B", 1, 0), ("B", 1, 0), ("B", 1, 1), ("B", 1, 1), ("B", 1, 1),
        ("F", 1, 0), ("F", 1, 0), ("F", 1, 0), ("F", 1, 1), ("F", 1, 1),
    ],
}


def select(used):
    rng = random.Random(SEED)
    selected = []
    for transition, roles in ROLES.items():
        for button, source, neighbor in roles:
            candidates = []
            for number in range(512):
                if not 2 <= number.bit_count() <= 7:
                    continue
                before = f"{number:09b}"
                if before in used:
                    continue
                meta = metadata(before, button)
                if meta["source_before"] != source or (neighbor is not None and meta["neighbor_before"] != neighbor):
                    continue
                after = advance(before, button)
                if after not in used:
                    candidates.append((before, after, meta))
            before, after, meta = rng.choice(candidates)
            selected.append((button, before, after, {**meta, "transition": transition}))
            used.update((before, after))
    rng.shuffle(selected)
    return selected


def build(parent, root):
    data = root / "data"
    parent_manifest = json.loads((parent / "manifest.json").read_bytes())
    pack = json.loads((parent / "public/training/learner_pack.json").read_bytes())
    states, pairs = training_observations(pack)
    markdown = (parent / "public/training/TRAJECTORIES_20.md").read_text(encoding="utf-8")
    assert states == set(re.findall(r"\b[01]{9}\b", markdown))
    previous_answers = json.loads((parent / "private/answers.json").read_bytes())
    previous_boards = {q["before"] for q in read_questions(parent)} | {a["next_state"] for a in previous_answers.values()}
    selected = select(states | previous_boards)
    root.mkdir(parents=True, exist_ok=False)
    copies = [
        "public/training/learner_pack.json", "public/training/TRAJECTORIES_20.md", "public/training/README.md",
        "public/layout.json", "public/test/instruction.md", "private/true_rules.json",
        "private/source_coverage_audit.json", "private/source_author_key.json",
    ]
    for name in copies:
        target = data / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(parent / name, target)
    questions, answers = [], {}
    for index, (button, before, after, meta) in enumerate(selected, 1):
        ident = f"T{index:02d}"
        questions.append({"id": ident, "instance_id": "P01", "before": before, "button": button})
        answers[ident] = {"next_state": after, "diagnostics": meta}
    write_text(data / "public/test/questions.jsonl", "".join(json.dumps(q) + "\n" for q in questions))
    write_json(data / "private/answers.json", answers)
    write_text(data / "private/reference_predictions.jsonl", "".join(
        json.dumps({"id": ident, "next_state": value["next_state"]}) + "\n" for ident, value in answers.items()))
    write_text(data / "public/test/QUESTIONS_30.md", "\n".join([
        "# P01: thirty one-step prediction questions", "", (data / "public/test/instruction.md").read_text(encoding="utf-8"),
        "```text\nA[g2] B[g3] C[g1]\nD[g2] E[g1] F[g3]\nG[g3] H[g2] I[g1]\n```", "",
        *[f"## {q['id']} Click {q['button']}\n\n```text\n{board(q['before'])}\n```\n" for q in questions],
    ]))
    lines = ["# Author answers and transition classes", "", "| Case | Before | Click | After | Transition class |",
             "|---|---|---|---|---|"]
    for q in questions:
        answer = answers[q["id"]]
        lines.append(f"| {q['id']} | {q['before']} | {q['button']} | {answer['next_state']} | {answer['diagnostics']['transition']} |")
    write_text(data / "private/ANSWERS_30.md", "\n".join(lines) + "\n")
    write_json(data / "private/previous_test_boards.json", sorted(previous_boards))
    before_states = {q["before"] for q in questions}
    after_states = {a["next_state"] for a in answers.values()}
    assert len(before_states | after_states) == 60 and not ((before_states | after_states) & (states | previous_boards))
    assert not ({(q["before"], q["button"]) for q in questions} & pairs)
    meta = [a["diagnostics"] for a in answers.values()]
    manifest = {
        "version": VERSION, "instance_id": "P01", "seed": SEED,
        "model_calls": 0, "training_episodes": 20, "test_questions": 30,
        "test_type": "one_step_next_state_prediction", "test_balance": "realized_transition",
        "training_source": parent_manifest["training_source"], "source_sha256": parent_manifest["source_sha256"],
        "parent_questions_sha256": sha(parent / "public/test/questions.jsonl"),
        "test_after_states_unseen_anywhere_in_training": True,
        "transition_counts": dict(Counter(m["transition"] for m in meta)),
        "glyph_counts": dict(Counter(m["glyph"] for m in meta)),
        "glyph_source_counts": dict(Counter(f"{m['glyph']}/{m['source_before']}" for m in meta)),
        "button_counts": dict(Counter(q["button"] for q in questions)),
        "limitations": ["Fixed layout and designed transition strata; score is for this diagnostic mix.",
                        "Test boards are new while local transition patterns are supported by training."],
    }
    diagnostics = {}
    for name in SHORTCUTS:
        predictions = [{"id": q["id"], "next_state": shortcut(q["before"], q["button"], name)} for q in questions]
        result = score(data, predictions, source="offline_scripted_competing_rule")
        diagnostics[name] = {"correct": result["correct"], "total": result["total"],
                             "wrong_ids": [c["id"] for c in result["cases"] if not c["correct"]]}
    write_json(data / "private/scripted_rule_diagnostics.json", {"model_calls": 0, "rules": diagnostics})
    write_english_dataset(data)
    manifest["language"] = "en"
    manifest["files_sha256"] = {p.relative_to(data).as_posix(): sha(p) for p in sorted(data.rglob("*")) if p.is_file()}
    write_json(data / "manifest.json", manifest)
    write_text(root / "README.md", """# Early P01 transition-balanced test (v3)

There are ten each of self-only, right-link and left-link transitions. The self-only cases use four g1, three g2 and three g3 clicks, including inactive triggers and boundaries. Each linked group has five neighbors initially zero and five initially one. All nine buttons occur.

The sixty before/after boards are distinct from one another, from training and from the earlier thirty tests. The original layout, rules and twenty histories are retained. See data/public/test/QUESTIONS_30.md, data/private/ANSWERS_30.md and AUDIT.json.
""")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=PARENT)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    print(build(args.parent.resolve(), args.out.resolve()))


if __name__ == "__main__":
    main()
