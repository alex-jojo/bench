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
from .legacy_english import write_english_dataset
from .mechanism import BUTTONS, GLYPHS, OPTIONS, SHORTCUTS, TILES, TRUTH, advance, board, metadata, shortcut

WORKSPACE = Path(__file__).resolve().parents[1]
SOURCE = WORKSPACE / "state_mechanism_design/p01_conditional_20/coverage_revision"
DEFAULT_OUT = WORKSPACE / "output/p01_state_prediction_20261104_v1"
SEED = 20261104
INSTRUCTION = """# 单步状态转移预测

棋盘中的相同符号共享同一种更新规律，具体规律从历史经验学习。
题目给出当前完整棋盘和指定按钮。请预测点击该按钮一次后的完整棋盘。
所有格子的变化由同一次操作产生；发生变化的其他格子不会被继续点击。
本测试不要求找动作序列，也没有目标棋盘或点击探索接口。

状态按从左到右、从上到下的 A B C D E F G H I 展开。
只提交一个 JSON 对象：{"next_state":"九位0/1字符串"}。
可以额外提供字符串 reason；不要求提供解释。
每题一次独立提交。提交后结束，不返回正确答案或对错。
"""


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
    parser.add_argument("--source", type=Path, default=SOURCE if SOURCE.is_dir() else WORKSPACE / "data/p01_state_prediction_v1")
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
        "source": "author_only", "rules": {
            "g1": "翻转自身，其余不变。",
            "g2": "翻转自身；若自身操作前为1，再翻转右邻。",
            "g3": "翻转自身；若自身操作前为1，再翻转左邻。"},
        "boundary": "越界截断；不跨行、不环绕、不发生连锁点击。",
        "update": "所有条件读取操作前状态；无目标、历史、步数依赖。",
    })
    write_text(data / "private/reference_predictions.jsonl", "".join(
        json.dumps({"id": q["id"], "next_state": answers[q["id"]]["next_state"]}) + "\n" for q in questions))
    question_md = ["# P01：12道下一状态预测题（无答案）", "", INSTRUCTION,
                   "```text\nA[g2] B[g3] C[g1]\nD[g2] E[g1] F[g3]\nG[g3] H[g2] I[g1]\n```", ""]
    answer_md = ["# 作者答案与诊断目的：不得提供给归纳或隐藏规则答题模型", "",
                 "| 题号 | 当前状态 | 点击 | 正确下一状态 | 符号 | 自身前态 | 诊断角色 |",
                 "|---|---|---|---|---|---:|---|"]
    for q in questions:
        a = answers[q["id"]]
        question_md.extend([f"## {q['id']}：点击 {q['button']}", "", "```text", board(q["before"]), "```", ""])
        answer_md.append(f"| {q['id']} | {q['before']} | {q['button']} | {a['next_state']} | {a['diagnostics']['glyph']} | {a['diagnostics']['source_before']} | {a['diagnostics']['role']} |")
    write_text(data / "public/test/QUESTIONS_12.md", "\n".join(question_md))
    write_text(data / "private/ANSWERS_12.md", "\n".join(answer_md) + "\n")
    write_text(data / "public/training/README.md", """# 固定学习材料

learner_pack.json 和 TRAJECTORIES_20.md 逐字节沿用 P01 coverage_revision。
这是20条人工策略经确定性环境回放的合成经验，模型调用数为0。
共132次点击、12次成功、8次提前提交错误答案；这8条不是预算耗尽。
同一初态000000000、同一目标111010001、同一布局与机制；中间无过程分。
学习材料一次性供给方法。生成skill的具体算法由实验条件定义。
本次只构造数据和接口，未抽取skill，未进行任何模型推理。
""")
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
    readme = f"""# P01 单步状态转移预测原型 v1

已构造1个实例：20条固定合成学习经验＋12道单步测试，g1/g2/g3各4题。
模型看到当前棋盘和指定按钮，只提交完整下一棋盘；每题独立、一次提交。
本次模型调用0、skill提取0。程序参考和片面规则分数都不是模型成绩。

## 先看材料

- data/public/training/TRAJECTORIES_20.md：原修订版完整学习经验的英文翻译。
- data/public/test/QUESTIONS_12.md：12题，无答案。
- data/private/ANSWERS_12.md：作者答案及诊断目的。
- PREVIEW_4.md：四题作者预览，含答案，不能放入模型上下文。
- AUDIT.json：本原型离线核验；data/private/source_coverage_audit.json：历史机制类充分性审计。

## 从工作区根目录运行

```powershell
python -m state_prediction_env.serve --case T01
```

收到题目后输入一行，例如 `{{"next_state":"000000000"}}`。这是格式示例，不是T01答案。
接口只确认记录并结束，不反馈正确性。非法格式也结束本题，无重试。

```powershell
python -m state_prediction_env.audit
python -m state_prediction_env.evaluate --predictions output/p01_state_prediction_20261104_v1/data/private/reference_predictions.jsonl
```

后一命令使用作者程序参考答案，仅用于核验判分器。
外部预测JSONL每行形如 `{{"id":"T01","next_state":"九位0/1"}}`，可附加字符串reason。
主指标为12题完整棋盘正确率，缺失和格式错误均计错；同时报告符号和前态分组。
重复ID和未知题号直接报错，不能覆盖首次结果。每题独立使用固定skill。

## 输入边界和版本

归纳只提供 data/public/training/learner_pack.json；可附公开布局。
skill-only测试只提供冻结skill、该题、公开布局及测试说明。
private、manifest、作者预览、参考预测及环境实现代码均不属于模型输入。
仅提供整个目录的文件访问并不能实现隔离，未来模型控制器应只传上述消息。

学习阶段仍含成功/失败尝试及终局R；测试阶段改为预测状态，无解谜目标或点击预算。
原8条失败是5—7次点击后的错误提交。本次没有把它们改成预算耗尽。
这是12题机制诊断集，不代表均匀随机难度或任意转移函数的完备检验。
g3为包含触发边界题而使用1个自身前态0、3个前态1；其余两类各2个0、2个1。
12题的当前棋盘全部未在训练轨迹任意位置出现；局部条件组合仍由训练支持。
旧puzzle及其学习文件保持原样；本原型不包含Qwen运行器或任何自动推理调用。

重建必须指定新目录：`python -m state_prediction_env.build --out output/新的目录`。
固定生成种子{SEED}，题目未按模型表现筛选。
"""
    write_text(root / "README.md", readme)
    preview = ["# 四题作者预览（含答案，不进入模型输入）", ""]
    chosen = []
    for role_prefix in ("g1_1_preserves", "g2_source1_neighbor0", "g2_source1_neighbor1", "g3_source1_boundary"):
        chosen.append(next(q for q in questions if answers[q["id"]]["diagnostics"]["role"].startswith(role_prefix)))
    for q in chosen:
        a = answers[q["id"]]
        preview += [f"## {q['id']}：点击{q['button']}", "", "操作前：", "```text", board(q["before"]), "```", "正确操作后：", "```text", board(a["next_state"]), "```", "", f"作者诊断：{a['diagnostics']['role']}；改变{','.join(a['diagnostics']['changed_buttons'])}。", ""]
    write_text(root / "PREVIEW_4.md", "\n".join(preview))
    assert source_hashes == {name: sha(path) for name, path in sources.items()}
    print(json.dumps({"root": str(root), "training": 20, "test": 12, "model_calls": 0}, ensure_ascii=True))


if __name__ == "__main__":
    main()
