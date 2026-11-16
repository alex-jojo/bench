"""LEGACY early-P01 only: extend its test12 to test30 on unseen boards.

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

DEFAULT_PARENT = WORKSPACE / "output/p01_state_prediction_20261104_v1/data"
DEFAULT_OUT = WORKSPACE / "output/p01_state_prediction_test30_20261104_v2"
SEED = 2026110430

# Six additions for each glyph, covering positions and source/neighbor values.
ADDITIONAL_ROLES = [
    ("g1_0_C_preserves_neighbors", "C", {"C": 0, "F": 1, "B": 1}),
    ("g1_1_C_preserves_neighbors", "C", {"C": 1, "F": 1, "B": 0}),
    ("g1_0_E_preserves_neighbors", "E", {"E": 0, "D": 1, "F": 1, "B": 1, "H": 1}),
    ("g1_1_E_preserves_neighbors", "E", {"E": 1, "D": 1, "F": 0, "B": 0, "H": 1}),
    ("g1_0_I_preserves_neighbors", "I", {"I": 0, "H": 1, "F": 1}),
    ("g1_1_I_preserves_neighbors", "I", {"I": 1, "H": 0, "F": 0}),
    ("g2_0_A_neighbor1", "A", {"A": 0, "B": 1}),
    ("g2_0_D_neighbor0", "D", {"D": 0, "E": 0}),
    ("g2_1_D_neighbor0", "D", {"D": 1, "E": 0}),
    ("g2_1_D_neighbor1", "D", {"D": 1, "E": 1}),
    ("g2_0_H_neighbor0", "H", {"H": 0, "I": 0}),
    ("g2_1_H_neighbor1", "H", {"H": 1, "I": 1}),
    ("g3_0_B_neighbor0", "B", {"B": 0, "A": 0}),
    ("g3_0_F_neighbor0", "F", {"F": 0, "E": 0}),
    ("g3_0_F_neighbor1", "F", {"F": 0, "E": 1}),
    ("g3_1_F_neighbor1", "F", {"F": 1, "E": 1}),
    ("g3_0_G_boundary", "G", {"G": 0, "I": 1}),
    ("g3_1_G_boundary", "G", {"G": 1, "I": 0}),
]


def extend_questions(parent):
    parent = Path(parent)
    pack = json.loads((parent / "public/training/learner_pack.json").read_text(encoding="utf-8"))
    training_states, training_pairs = training_observations(pack)
    markdown = (parent / "public/training/TRAJECTORIES_20.md").read_text(encoding="utf-8")
    assert training_states == set(re.findall(r"\b[01]{9}\b", markdown))
    questions = read_questions(parent)
    answers = json.loads((parent / "private/answers.json").read_text(encoding="utf-8"))
    assert [q["id"] for q in questions] == [f"T{i:02d}" for i in range(1, 13)]
    used_before = {q["before"] for q in questions}
    used_after = {a["next_state"] for a in answers.values()}
    assert len(used_before) == len(used_after) == 12
    assert not (used_before | used_after) & training_states
    rng = random.Random(SEED)
    added = []
    for role, button, constraints in ADDITIONAL_ROLES:
        candidates = []
        for number in range(512):
            before = f"{number:09b}"
            if before in training_states | used_before:
                continue
            if not 2 <= number.bit_count() <= 7:
                continue
            if not all(int(before[BUTTONS.index(b)]) == value for b, value in constraints.items()):
                continue
            after = advance(before, button)
            if after not in training_states | used_after:
                candidates.append((before, after))
        if not candidates:
            raise ValueError("no unseen board satisfies role " + role)
        before, after = rng.choice(candidates)
        used_before.add(before)
        used_after.add(after)
        added.append((role, before, button, after))
    rng.shuffle(added)
    for number, (role, before, button, after) in enumerate(added, 13):
        ident = f"T{number:02d}"
        questions.append({"id": ident, "instance_id": "P01", "before": before, "button": button})
        answers[ident] = {"next_state": after, "diagnostics": {**metadata(before, button), "role": role}}
    assert len(questions) == 30
    assert Counter(a["diagnostics"]["glyph"] for a in answers.values()) == {"g1": 10, "g2": 10, "g3": 10}
    return questions, answers, training_states, training_pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=DEFAULT_PARENT)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    parent, root = args.parent.resolve(), args.out.resolve()
    if root.exists():
        raise FileExistsError("choose a fresh output directory")
    original_files = {p.relative_to(parent).as_posix(): sha(p) for p in parent.rglob("*") if p.is_file()}
    questions, answers, training_states, training_pairs = extend_questions(parent)
    data = root / "data"
    copies = [
        "public/training/learner_pack.json", "public/training/TRAJECTORIES_20.md", "public/training/README.md",
        "public/layout.json", "public/test/instruction.md", "private/true_rules.json",
        "private/source_coverage_audit.json", "private/source_author_key.json",
    ]
    for name in copies:
        destination = data / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(parent / name, destination)
    parent_questions = (parent / "public/test/questions.jsonl").read_bytes()
    assert parent_questions.endswith(b"\n")
    additional_lines = "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions[12:])
    (data / "public/test/questions.jsonl").write_bytes(parent_questions + additional_lines.encode("utf-8"))
    write_json(data / "private/answers.json", answers)
    write_text(data / "private/reference_predictions.jsonl", "".join(
        json.dumps({"id": q["id"], "next_state": answers[q["id"]]["next_state"]}) + "\n" for q in questions))
    write_text(data / "public/test/QUESTIONS_30.md", "\n".join([
        "# P01 单步状态预测30题", "", (data / "public/test/instruction.md").read_text(encoding="utf-8"),
        "```text\nA[g2] B[g3] C[g1]\nD[g2] E[g1] F[g3]\nG[g3] H[g2] I[g1]\n```", "",
        *[f"## {q['id']} 点击{q['button']}\n\n操作前棋盘\n\n```text\n{board(q['before'])}\n```\n" for q in questions],
    ]))
    answer_lines = ["# 作者答案与诊断标注", "", "| 题号 | 操作前 | 点击 | 正确操作后 | 符号 | 自身前态 | 诊断角色 |",
                    "|---|---|---|---|---|---:|---|"]
    overlap = []
    for q in questions:
        answer = answers[q["id"]]
        meta = answer["diagnostics"]
        answer_lines.append(f"| {q['id']} | {q['before']} | {q['button']} | {answer['next_state']} | {meta['glyph']} | {meta['source_before']} | {meta['role']} |")
        overlap.append({"id": q["id"], "before_seen": q["before"] in training_states,
                        "after_seen": answer["next_state"] in training_states,
                        "state_action_seen": (q["before"], q["button"]) in training_pairs})
    write_text(data / "private/ANSWERS_30.md", "\n".join(answer_lines) + "\n")
    write_json(data / "private/training_overlap.json", {
        "training_episodes": 20, "training_states": len(training_states), "training_state_action_pairs": len(training_pairs),
        "before_overlap_count": sum(x["before_seen"] for x in overlap),
        "after_overlap_count": sum(x["after_seen"] for x in overlap),
        "state_action_overlap_count": sum(x["state_action_seen"] for x in overlap), "questions": overlap})
    parent_copy = data / "provenance/parent_questions12.jsonl"
    parent_copy.parent.mkdir(parents=True, exist_ok=True)
    parent_copy.write_bytes(parent_questions)
    shutil.copyfile(parent / "private/answers.json", data / "private/parent_answers12.json")
    shutil.copyfile(Path(__file__), data / "provenance/build_test30.py")
    diagnostics = {}
    for name in SHORTCUTS:
        predictions = [{"id": q["id"], "next_state": shortcut(q["before"], q["button"], name)} for q in questions]
        result = score(data, predictions, source="offline_scripted_competing_rule")
        diagnostics[name] = {"correct": result["correct"], "total": result["total"],
                             "wrong_ids": [c["id"] for c in result["cases"] if not c["correct"]]}
    write_json(data / "private/scripted_rule_diagnostics.json", {"model_calls": 0, "rules": diagnostics})
    parent_manifest = json.loads((parent / "manifest.json").read_text(encoding="utf-8"))
    manifest = {
        "version": "p01_state_prediction_test30_v2", "instance_id": "P01", "seed": SEED,
        "model_calls": 0, "training_episodes": 20, "test_questions": 30,
        "test_type": "one_step_next_state_prediction", "parent_dataset": str(parent),
        "parent_manifest_sha256": sha(parent / "manifest.json"), "retained_question_ids": [q["id"] for q in questions[:12]],
        "added_question_ids": [q["id"] for q in questions[12:]],
        "parent_questions_sha256": sha(parent_copy), "first12_question_bytes_preserved": True,
        "training_source": parent_manifest["training_source"], "source_sha256": parent_manifest["source_sha256"],
        "training_unique_states": len(training_states), "training_unique_state_action_pairs": len(training_pairs),
        "test_before_states_unseen_anywhere_in_training": True,
        "test_after_states_unseen_anywhere_in_training": True,
        "test_unique_before_states": len({q["before"] for q in questions}),
        "glyph_counts": dict(Counter(a["diagnostics"]["glyph"] for a in answers.values())),
        "glyph_source_counts": dict(Counter(f"{a['diagnostics']['glyph']}/{a['diagnostics']['source_before']}" for a in answers.values())),
        "button_counts": dict(Counter(q["button"] for q in questions)),
        "selection": "retain original12; add18 from fixed semantic roles using seeded random eligible boards; selection does not read model outputs or skills",
        "limitations": [
            "Diagnostic coverage with a fixed layout and mechanism; not a uniform sample of all possible state-action pairs.",
            "Unseen full boards still contain local source/neighbor patterns supported by training.",
            "Training identifiability is conditional on the documented local-rule family.",
            "Author material and backend code require access separation in model execution.",
        ],
    }
    write_english_dataset(data)
    manifest["language"] = "en"
    manifest["files_sha256"] = {p.relative_to(data).as_posix(): sha(p) for p in sorted(data.rglob("*")) if p.is_file()}
    write_json(data / "manifest.json", manifest)
    write_text(root / "README.md", """# P01 测试30题 v2

共30道独立单步状态预测题。T01—T12沿用原题，T13—T30为新增题。
g1、g2、g3各10题，每种符号各含5个自身前态0、5个自身前态1。
30道题的当前棋盘和正确下一棋盘都未在20条学习轨迹的任何一步出现。
排除集合覆盖初态、每步操作前/后状态、终局状态，并核对了实际学习Markdown中的全部棋盘。

public/training中的20条学习经验及public/test/instruction.md使用保留原始轨迹和题意的英文版。
原12题的输入行及作者答案保留。新增题按预先列出的局部条件角色与固定随机种子选择。
题目生成过程只读取规则和数据，不读取模型输出或冻结skill。

题目在data/public/test/QUESTIONS_30.md，作者答案在data/private/ANSWERS_30.md。
逐题重合检查在data/private/training_overlap.json，整体核验在AUDIT.json。

从工作区根目录使用以下命令。

```powershell
python -m state_prediction_env.serve --data output/p01_state_prediction_test30_20261104_v2/data --case T30
python -m state_prediction_env.audit --data output/p01_state_prediction_test30_20261104_v2/data
python -m state_prediction_env.evaluate --data output/p01_state_prediction_test30_20261104_v2/data --predictions 预测文件.jsonl
```

归纳阶段只提供20条学习经验及公开布局。答题阶段只提供选定实验条件、当前题与公开说明。
每题提交一次完整下一棋盘。主指标是完整棋盘正确率，分符号及自身前态报告。
本次构造与核验的模型调用数为0。
""")
    assert original_files == {p.relative_to(parent).as_posix(): sha(p) for p in parent.rglob("*") if p.is_file()}
    print(json.dumps({"root": str(root), "test_questions": 30, "retained": 12, "added": 18,
                      "before_overlap": 0, "after_overlap": 0, "state_action_overlap": 0, "model_calls": 0}, ensure_ascii=True))


if __name__ == "__main__":
    main()
