"""Write lossless learner view, author certificate and separated archives."""
import argparse
import copy
import hashlib
import json
import zipfile
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    path.write_bytes(text.encode("utf-8"))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--audit", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True, help="archive/report directory")
    a = p.parse_args()
    data = a.data
    report = json.loads(a.audit.read_text(encoding="utf-8"))
    assert report["passed"] and report["certificate"]["new_test_cases_full_pass"] == 12
    assert not (data / "private/EVIDENCE_CERTIFICATE.json").exists()
    traces = [json.loads(s) for s in (data / "public/training/trajectories.jsonl").read_text(encoding="utf-8").splitlines()]
    common = copy.deepcopy(traces[0]["initial"])
    rules = common.pop("task")["public_context"]
    compact = []
    for trace in traces:
        initial = copy.deepcopy(trace["initial"])
        task = initial.pop("task")
        assert initial == common and task.pop("public_context") == rules
        item = {k: copy.deepcopy(v) for k, v in trace.items() if k != "initial"}
        item["initial_task"] = task
        compact.append(item)
    pack = {"format": "lossless_shared_initial_v1", "common_initial": common, "common_task_context": rules, "trajectories": compact}
    restored = []
    for item in pack["trajectories"]:
        task = {**item["initial_task"], "public_context": pack["common_task_context"]}
        trace = {k: v for k, v in item.items() if k != "initial_task"}
        trace["initial"] = {**pack["common_initial"], "task": task}
        restored.append(trace)
    assert restored == traces
    learner_path = data / "public/training/LEARNER_PACK.json"
    write(learner_path, json.dumps(pack, ensure_ascii=False, separators=(",", ":")) + "\n")
    write(data / "public/training/README.md", "# Training input\n\nThis directory contains twenty synthetic episodes executed by author scripts in the deterministic tool environment. They contain no model-generated trajectories or invented reasoning.\n\nUse LEARNER_PACK.json. It stores the shared tools, rules and protocol once. Each episode retains its full initial task, actions, original observations, process scores and outcome. The pack reconstructs trajectories.jsonl losslessly. Choose one representation per request. TRAJECTORIES_20_FULL.md provides an expanded view for readers.\n\nTest questions, private worlds, answers, dependency graphs, candidate certificates and reference programs are outside the training input.\n")
    write(data / "public/test/README.md", "# Public test input\n\nquestions.jsonl contains twelve independent tasks and their initial records. initial/ holds the actual initial tool list for each task. QUESTIONS_12_FULL.md provides an expanded view.\n\nReuse verified target records. Other genuine records may belong to a different chain. Call only tools supplied for this task. Test feedback hides process points and answer correctness.\n\nKeep this directory outside training. At test time, use the frozen skill, current task and actual tool observations. This public bundle excludes internal answers and reference paths.\n")
    cert = {**report["certificate"], "status": "PROVEN_WITHIN_DECLARED_SCOPE",
        "scope": "two arbitrary warehouse/person source truth tables over warehouse/person equality; conditional X/W necessity and monotone extra AND prerequisites; public local selection and initial-record/tool-list contracts fixed",
        "excluded_from_claim": ["ID/date/name lookup", "unbounded new guard predicates", "arbitrary OR-history constraints", "all possible natural-language skills", "guaranteed model learning"],
        "training_raw_sha256": sha(data / "public/training/trajectories.jsonl"),
        "lossless_learner_pack_sha256": sha(learner_path), "lossless_round_trip": True,
        "raw_feedback_certificate": "IDENTIFIABILITY.json", "independent_backend_audit_sha256": sha(a.audit),
        "training_steps": report["training_steps"], "successful_noisy_demos": 15,
        "real_wrong_submissions": 4, "real_budget_exhaustions": 1,
        "model_calls": 0, "program_results_not_model_scores": True}
    write(data / "private/EVIDENCE_CERTIFICATE.json", cert)
    answers = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
    lines = ["# 作者答案与程序参考执行", "", "私有材料，不进入Training input。全部为程序/环境核验，没有模型成绩。", "",
        "| 测试 | 初始成果数 | 新增成果数 | 最少完整流程调用 | 答案 |", "|---|---:|---:|---:|---|"]
    for row in report["test_executions"]:
        g = answers[row["id"]]
        fields = {k: g[k] for k in ("order_id", "warehouse_id", "person_id", "email")}
        lines.append(f"| {row['id']} | {row['initial_points']} | {row['new_points']} | {row['calls']} | {json.dumps(fields, ensure_ascii=False)} |")
    lines += ["", "## 实际训练结果", "", "| 轨迹 | 调用 | 分数 | 答案正确 | 完整通过 | 终止 |", "|---|---:|---:|---|---|---|"]
    for r in report["actual_training_replays"]:
        lines.append(f"| {r['id']} | {r['calls']} | {r['points']}/7 | {r['task_success']} | {r['full_success']} | {r['termination_reason']} |")
    write(data / "private/ANSWERS_REVIEW.md", "\n".join(lines) + "\n")
    write(data / "README.md", "# BR01 v5：依赖流程训练20与测试12\n\n四个训练快照，二十条实际合成工具回放；十五条完整成功、四条错误提交、一条三十二次调用耗尽。十二道新记录测试，六个独立后台世界及其受控配对上下文。\n\n训练重点为真实引用依赖、参数绑定、冗余/虚假前置及结果复用。公共局部规则不提供动作顺序。训练与测试实体 ID 隔离。\n\n学习只读 public/training/LEARNER_PACK.json，或其原始等价视图。测试只给冻结 skill、当前任务和工具。private/ 和本 README 为作者材料，不应整目录交给学习器。\n\nprivate/EVIDENCE_CERTIFICATE.json 是限定候选范围的证据证书；私有 RECOVERED_WORKFLOW.json 只由公开训练恢复并先冻结，再通过十二题实际工具执行。该十二题全过是程序检查，不是模型结果。\n\n服务器显式使用：python -m business_trace_env.serve --data data/br01_dependency_v5 --training --case TR00 --feedback；测试将参数改为 --case WF01，不使用 --training/--feedback。\n\n初始有效成果计入已有完成，不算新增奖励；附加错误链不计目标成果。WF11/WF12 明确不提供可选工具。旧 v1–v4 数据保持不变。\n")
    archive_reports = {}
    selections = {
        "TRAINING_PUBLIC.zip": lambda r: str(r).startswith("public/training/") or str(r) in ("public/tools.json", "public/COMMON_RULES.md"),
        "TEST_PUBLIC.zip": lambda r: str(r).startswith("public/test/") or str(r) in ("public/tools.json", "public/COMMON_RULES.md"),
        "AUTHOR_FULL.zip": lambda r: True}
    files = sorted(p for p in data.rglob("*") if p.is_file())
    for name, include in selections.items():
        path = a.out / name
        chosen = [p for p in files if include(p.relative_to(data).as_posix())]
        with zipfile.ZipFile(path, "x", zipfile.ZIP_DEFLATED) as z:
            for f in chosen: z.write(f, f.relative_to(data).as_posix())
        with zipfile.ZipFile(path) as z: assert z.testzip() is None
        if name != "AUTHOR_FULL.zip": assert not any("private/" in str(p.relative_to(data)) for p in chosen)
        archive_reports[name] = {"sha256": sha(path), "bytes": path.stat().st_size, "files": len(chosen)}
    write(a.out / "ARCHIVES.json", archive_reports)
    write(a.out / "DATA_HASHES.json", {f.relative_to(data).as_posix(): sha(f) for f in files})
    print(json.dumps({"final_certificate": cert["status"], "lossless_pack_bytes": learner_path.stat().st_size,
                      "data_files": len(files), "archives": archive_reports, "model_calls": 0}))


if __name__ == "__main__": main()
