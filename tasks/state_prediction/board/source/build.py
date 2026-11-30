"""Build the LEGACY early-P01 prototype only; no model or network calls.

This does not build or update the P01-P12 repaired-v4 suite. Use the frozen
data/puzzle12_repaired_v4 dataset with the shared state_prediction_env interface.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import shutil
from collections import Counter
from pathlib import Path

from . import VERSION
from .legacy_english import INSTRUCTION, TRAINING_README, write_english_dataset
from .mechanism import LEGACY_ENGLISH_RULES, BUTTONS, GLYPHS, OPTIONS, SHORTCUTS, TILES, TRUTH, advance, board, metadata, shortcut

WORKSPACE = Path(__file__).resolve().parents[4]
SOURCE = WORKSPACE / "state_mechanism_design/p01_conditional_20/coverage_revision"
DEFAULT_OUT = WORKSPACE / "output/p01_state_prediction_20261104_v1"
SEED = 20261104


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def training_observations(pack):
    states, pairs = set(), set()
    for trace in pack["trajectories"]:
        states.add(trace["initial_observation"]["colors"])
        for step in trace["steps"]:
            states.update((step["before"]["colors"], step["after"]["colors"]))
            pairs.add((step["before"]["colors"], step["action"]["button"]))
    return states, pairs


def select_questions(pack):
    """Twelve predeclared diagnostic roles, selected without any model outcomes."""
    seen_states, _ = training_observations(pack)
    # g3 needs three interior gate cases and a triggered clipping case; its 0/1
    # split is intentionally 1/3. Four questions cannot cover all those plus
    # every interior source-neighbor combination. Record this limitation.
    roles = [
        ("g1_0_preserves_down", "E", {"E": 0, "H": 1}),
        ("g1_1_preserves_right_and_down", "E", {"E": 1, "F": 1, "H": 1}),
        ("g1_0_top_right", "C", {"C": 0, "F": 0, "B": 1}),
        ("g1_1_bottom_right", "I", {"I": 1, "F": 1, "H": 1}),
        ("g2_source0_neighbor0", "A", {"A": 0, "B": 0}),
        ("g2_source0_neighbor1", "D", {"D": 0, "E": 1}),
        ("g2_source1_neighbor0", "H", {"H": 1, "I": 0}),
        ("g2_source1_neighbor1", "A", {"A": 1, "B": 1}),
        ("g3_source0_neighbor1", "B", {"B": 0, "A": 1}),
        ("g3_source1_neighbor0", "F", {"F": 1, "E": 0}),
        ("g3_source1_neighbor1", "B", {"B": 1, "A": 1}),
        ("g3_source1_boundary", "G", {"G": 1, "I": 1, "F": 1}),
    ]
    rng = random.Random(SEED)
    selected, used = [], set()
    eliminated = {g: set() for g in TRUTH}
    for role, button, constraints in roles:
        candidates = [f"{s:09b}" for s in range(512)
                      if f"{s:09b}" not in seen_states | used
                      and 2 <= s.bit_count() <= 7
                      and all(int(f"{s:09b}"[BUTTONS.index(b)]) == v for b, v in constraints.items())]
        rng.shuffle(candidates)
        if not candidates:
            raise ValueError("cannot satisfy diagnostic role: " + role)
        glyph = GLYPHS[BUTTONS.index(button)]

        def incompatible(state):
            gold = advance(state, button)
            return {i for i, option in enumerate(OPTIONS) if advance(state, button, option) != gold}

        chosen = max(candidates, key=lambda state: len(incompatible(state) - eliminated[glyph]))
        eliminated[glyph] |= incompatible(chosen)
        used.add(chosen)
        selected.append({"before": chosen, "button": button, "role": role})
    rng.shuffle(selected)
    questions, answers = [], {}
    for i, row in enumerate(selected, 1):
        ident = f"T{i:02d}"
        questions.append({"id": ident, "instance_id": "P01", "before": row["before"], "button": row["button"]})
        answers[ident] = {"next_state": advance(row["before"], row["button"]),
                          "diagnostics": {**metadata(row["before"], row["button"]), "role": row["role"]}}
    return questions, answers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE if SOURCE.is_dir() else WORKSPACE / "storage/datasets/p01_state_prediction_v1")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    root, source = args.out.resolve(), args.source.resolve()
    if root.exists():
        raise FileExistsError("choose a fresh --out; frozen prototype already exists: " + str(root))
    names = ("learner_pack.json", "trajectories_20.md", "expanded_rule_validation.json", "author_key.json")
    if (source / "public/training/learner_pack.json").is_file():
        paths = ("public/training/learner_pack.json", "public/training/TRAJECTORIES_20.md",
                 "private/source_coverage_audit.json", "private/source_author_key.json")
    else:
        paths = names
    sources = {name: source / path for name, path in zip(names, paths)}
    source_hashes = {name: sha(path) for name, path in sources.items()}
    pack = json.loads(sources["learner_pack.json"].read_bytes())
    questions, answers = select_questions(pack)
    root.mkdir(parents=True)
    data = root / "data"
    for folder in ("public/training", "public/test", "private", "provenance"):
        (data / folder).mkdir(parents=True)
    # Preserve the exact prior synthetic actor input, including its 12 successes
    # and 8 voluntary wrong submissions. No new trajectories or reasoning added.
    shutil.copyfile(sources["learner_pack.json"], data / "public/training/learner_pack.json")
    shutil.copyfile(sources["trajectories_20.md"], data / "public/training/TRAJECTORIES_20.md")
    shutil.copyfile(sources["expanded_rule_validation.json"], data / "private/source_coverage_audit.json")
    shutil.copyfile(sources["author_key.json"], data / "private/source_author_key.json")
    write_json(data / "public/layout.json", {"instance_id": "P01", "rows": 3, "columns": 3,
                                            "state_order": BUTTONS, "tiles": TILES})
    write_text(data / "public/test/instruction.md", INSTRUCTION)
    write_text(data / "public/test/questions.jsonl", "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions))
    write_json(data / "private/answers.json", answers)
    write_json(data / "private/true_rules.json", {
        "source": "author_only", "rules": LEGACY_ENGLISH_RULES,
        "boundary": "Ignore neighbors outside the board. Do not cross rows, wrap, or trigger chained clicks.",
        "update": "All conditions read the board before the click. Updates are independent of the goal, history, and click count.",
    })
    write_text(data / "private/reference_predictions.jsonl", "".join(
        json.dumps({"id": q["id"], "next_state": answers[q["id"]]["next_state"]}) + "\n" for q in questions))
    question_md = ["# P01: twelve one-step prediction questions", "", INSTRUCTION,
                   "```text\nA[g2] B[g3] C[g1]\nD[g2] E[g1] F[g3]\nG[g3] H[g2] I[g1]\n```", ""]
    answer_md = ["# Author answers and diagnostic roles", "",
                 "| Case | Current state | Click | Correct next state | Glyph | Prior cell state | Diagnostic role |",
                 "|---|---|---|---|---|---:|---|"]
    for q in questions:
        a = answers[q["id"]]
        question_md.extend([f"## {q['id']}: Click {q['button']}", "", "```text", board(q["before"]), "```", ""])
        answer_md.append(f"| {q['id']} | {q['before']} | {q['button']} | {a['next_state']} | {a['diagnostics']['glyph']} | {a['diagnostics']['source_before']} | {a['diagnostics']['role']} |")
    write_text(data / "public/test/QUESTIONS_12.md", "\n".join(question_md))
    write_text(data / "private/ANSWERS_12.md", "\n".join(answer_md) + "\n")
    write_text(data / "public/training/README.md", TRAINING_README)
    from .evaluate import score
    scripted = {}
    for name in SHORTCUTS:
        rows = [{"id": q["id"], "next_state": shortcut(q["before"], q["button"], name)} for q in questions]
        result = score(data, rows, source="offline_scripted_competing_rule")
        scripted[name] = {"correct": result["correct"], "total": result["total"],
                          "wrong_ids": [r["id"] for r in result["cases"] if not r["correct"]]}
    write_json(data / "private/scripted_rule_diagnostics.json", {"model_calls": 0, "rules": scripted})
    states, pairs = training_observations(pack)
    manifest = {
        "version": VERSION, "instance_id": "P01", "seed": SEED, "model_calls": 0,
        "training_episodes": 20, "test_questions": 12, "test_type": "one_step_next_state_prediction",
        "training_source": str(source), "source_sha256": source_hashes,
        "training_unique_states": len(states), "training_unique_state_action_pairs": len(pairs),
        "test_before_states_unseen_anywhere_in_training": True,
        "test_unique_before_states": len({q["before"] for q in questions}),
        "glyph_counts": dict(Counter(a["diagnostics"]["glyph"] for a in answers.values())),
        "glyph_source_counts": dict(Counter(f"{a['diagnostics']['glyph']}/{a['diagnostics']['source_before']}" for a in answers.values())),
        "selection": "12 predeclared diagnostic roles; maximize new finite-rule disagreements within each role; no model outcomes used",
        "limitations": [
            "Diagnostic set, not a uniform sample of the 4608 state-action space.",
            "Four questions per glyph; g3 has one source-0 and three source-1 cases to include triggered clipping.",
            "g3 interior source0/neighbor0 is not separately tested by these 12 questions.",
            "Test12 is not claimed to uniquely identify every candidate mechanism.",
            "Prior training identifiability is conditional on the documented 91^3 local-rule family.",
            "The environment API hides gold; author files and backend code still require access separation in a future model runner.",
        ],
    }
    # These hashes freeze all data files, excluding the manifest containing them.
    write_english_dataset(data)
    manifest["language"] = "en"
    manifest["files_sha256"] = {p.relative_to(data).as_posix(): sha(p) for p in sorted(data.rglob("*")) if p.is_file()}
    write_json(data / "manifest.json", manifest)
    readme = f"""# Early P01 one-step prediction benchmark

One instance contains twenty fixed training replays and twelve held-out boards, four per glyph. Each question supplies the entire current board and one button. Submit the complete next board once. The builder and reference scorer make zero model calls.

## Data and scoring

Use the public learner pack and layout for induction. For evaluation, provide the frozen skill, one public question, the layout and public instructions. The author materials include the reference answers, diagnostic roles, four-case preview, coverage audit and manifest.

The twenty learning attempts share a goal. Eight fail by incorrect submission after five to seven clicks. Held-out cases have no goal or exploration. The twelve initial test boards are unseen in training. G3 uses one zero and three one prior states to cover a triggered boundary. The other two glyphs each have two of each.

Run from the repository root. Supply a fresh directory to rebuild with seed {SEED}.

```sh
python -m state_prediction_env.build --out output/new-p01
python -m state_prediction_env.serve --data output/new-p01/data --case T01
python -m state_prediction_env.evaluate --data output/new-p01/data --predictions predictions.jsonl
```

Each prediction has an id and a nine-bit next_state. Missing or invalid predictions count as wrong. Duplicate and unknown IDs raise errors. The report includes whole-board accuracy and glyph and prior-state counts.
"""
    write_text(root / "README.md", readme)
    preview = ["# Four-case author preview with answers", ""]
    chosen = []
    for role_prefix in ("g1_1_preserves", "g2_source1_neighbor0", "g2_source1_neighbor1", "g3_source1_boundary"):
        chosen.append(next(q for q in questions if answers[q["id"]]["diagnostics"]["role"].startswith(role_prefix)))
    for q in chosen:
        a = answers[q["id"]]
        preview += [f"## {q['id']}: Click {q['button']}", "", "Initial board", "```text", board(q["before"]), "```", "Correct next board", "```text", board(a["next_state"]), "```", "", f"Diagnostic role: {a['diagnostics']['role']}; changed cells: {','.join(a['diagnostics']['changed_buttons'])}.", ""]
    write_text(root / "PREVIEW_4.md", "\n".join(preview))
    assert source_hashes == {name: sha(path) for name, path in sources.items()}
    print(json.dumps({"root": str(root), "training": 20, "test": 12, "model_calls": 0}, ensure_ascii=True))


if __name__ == "__main__":
    main()
