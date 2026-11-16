"""Build/replay the approved synthetic PR01 train20/test12; never calls a model."""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path
import shutil
import sys
from zipfile import ZIP_DEFLATED, ZipFile

from .build_test12 import SPECS as TEST_SPECS, dump, file_hashes
from .catalog import CHECKS, FAILURE_CODES, tool_schema
from .core import PROFILE_FIELDS, Session
from .fixtures import make_case
from .serve import decode

DATASET = "PR01_train20_test12_20261106_v1"
BUDGET = 12
SOURCE = "synthetic_script_environment_replay"
FIELDS = tuple(PROFILE_FIELDS)
FAMILY_CONTRACT = (
    "适用政策对所有申请固定一致。每项核验是否适用，只由上述五个公开业务属性决定，"
    "至多依赖其中两个属性；不依赖申请编号、材料编号、供应商名称、动作顺序或其他核验的结果。"
    "这个限制不说明具体适用条件；请从训练经历的逐步反馈归纳条件，再应用到新申请。"
)

# (task, overseas, platform, data: none/anonymous/personal, onsite, premium,
#  author-only required set, material faults, fictional supplier)
TRAIN_SPECS = [
    ("T1", 0, 0, 0, 0, 1, "AB", "A", "云岑仪器供应"),
    ("T2", 0, 1, 0, 0, 0, "AB", "D", "锦禾办公设备"),
    ("T3", 1, 0, 0, 0, 1, "ABC", "C", "沧屿精密器材"),
    ("T4", 1, 1, 0, 0, 1, "ABD", "D", "闻洲零件供应"),
    ("T5", 0, 0, 1, 0, 1, "AB", "EX", "星汀统计服务"),
    ("T6", 0, 0, 2, 0, 0, "ABE", "E", "青序数据服务"),
    ("T7", 0, 0, 0, 1, 1, "ABF", "F", "松澜设施维护"),
    ("T8", 1, 1, 2, 1, 1, "ABDEF", "B", "远沐信息工程"),
    ("T9", 1, 1, 1, 1, 0, "ABDF", "CE", "澄岳运行支持"),
    ("T10", 0, 1, 2, 1, 1, "ABEF", "DY", "禾岚技术服务"),
]

# S submits only actually observed checks with positive first-call feedback.
# Failed submissions therefore omit necessary checks, without inventing evidence.
PLANS = [
    ("R01", "T1", "ACDBS", "success", 2),
    ("R02", "T1", "BEFXYAS", "success", 2),
    ("R03", "T2", "BCDAS", "success", 2),
    ("R04", "T2", "EFXYAS", "incomplete_submission", 1),
    ("R05", "T3", "ABCS", "success", 3),
    ("R06", "T3", "DEFXYABXYXYX", "budget_exhaustion", 2),
    ("R07", "T4", "ABDCS", "success", 3),
    ("R08", "T4", "AEFXYS", "incomplete_submission", 1),
    ("R09", "T5", "ABCDS", "success", 2),
    ("R10", "T5", "EFXYAS", "incomplete_submission", 1),
    ("R11", "T6", "ABECS", "success", 3),
    ("R12", "T6", "DFXYABS", "incomplete_submission", 2),
    ("R13", "T7", "ABFCS", "success", 3),
    ("R14", "T7", "DEXYABXYXYXY", "budget_exhaustion", 2),
    ("R15", "T8", "ABDEFCS", "success", 5),
    ("R16", "T8", "FEDBAXYS", "success", 5),
    ("R17", "T9", "ABDFCS", "success", 4),
    ("R18", "T9", "EXYABS", "incomplete_submission", 2),
    ("R19", "T10", "ABEFCS", "success", 4),
    ("R20", "T10", "DXYABES", "incomplete_submission", 3),
]
TEST_NAMES = ["栖川数码供应", "云榆设施维护", "临汀数据服务", "清岚运行支持",
              "沐洲设备供应", "锦序现场支持", "星岳软件服务", "青屿系统集成",
              "澄禾器材供应", "松岑工程服务", "远汀信息服务", "闻澜技术支持"]


def profile_from_tuple(values):
    r, p, d, s, v = values
    return dict(zip(FIELDS, ("overseas" if r else "domestic", "platform" if p else "direct",
                            ("none", "anonymous", "personal")[d], bool(s), "premium" if v else "standard")))


def independent_required(profile):
    """Audit definition, independent of core.required_checks and trajectory scores."""
    r, p, d, s, _ = (profile[k] for k in FIELDS)
    mask = {"A": True, "B": True, "C": (r, p) == ("overseas", "direct"),
            "D": (r, p) == ("overseas", "platform"), "E": d == "personal", "F": s,
            "X": False, "Y": False}
    return {c for c, value in mask.items() if value}


def construct_case(ident, profile, faults, supplier):
    case = make_case(profile=profile, faults=faults, key=DATASET + "/" + ident)
    supplier += "有限公司（合成）"
    case["application"]["supplier_name"] = supplier
    facts = case["materials"][case["application"]["material_handles"]["A"]]["facts"]
    facts["applicant_name"] = supplier
    facts["credential_name"] = "另一申请主体（合成）" if "A" in faults else supplier
    return case


def initial(session, *, include_tools=False):
    message = session.initial()
    message["request"] += FAMILY_CONTRACT
    if not include_tools:
        message.pop("tools")
    return message


def report_from_observations(observations):
    entries = [{k: obs[k] for k in ("check_id", "finding", "evidence_id")} for obs in observations]
    return {"checks": entries, "decision": "approve" if all(e["finding"] == "consistent" for e in entries)
            else "request_changes"}


def execute_plan(case, plan):
    ident, task, letters, outcome, expected_points = plan
    session = Session(case, training=True, budget=BUDGET)
    episode = {"id": ident, "task_id": task, "source": SOURCE, "initial": initial(session), "steps": []}
    positive_observations = []
    for letter in letters:
        app = case["application"]["application_id"]
        action = ({"tool": "submit_report", "arguments": {"application_id": app,
                   "report": report_from_observations(positive_observations)}} if letter == "S" else
                  {"tool": "inspect", "arguments": {"application_id": app, "check_id": letter}})
        event = session.step(action["tool"], action["arguments"])
        if letter != "S" and event["reward"] == 1:
            positive_observations.append(event["observation"])
        episode["steps"].append({"action": action, "observation": event})
    evaluation = session.evaluation()
    assert evaluation["task_success"] == (outcome == "success")
    assert evaluation["points"] == expected_points
    assert evaluation["termination_reason"] == ("tool_call_budget_exhausted" if outcome == "budget_exhaustion" else "submitted")
    episode["outcome"] = {k: evaluation[k] for k in ("task_success", "points", "max_points", "calls", "termination_reason")}
    episode["outcome"]["progress"] = evaluation["points"] / evaluation["max_points"]
    return episode, evaluation


def reference(case):
    session = Session(case, budget=BUDGET)
    observations = []
    for c in sorted(independent_required(case["application"]["profile"])):
        observations.append(session.step("inspect", {"application_id": case["application"]["application_id"],
                                                     "check_id": c})["observation"])
    report = report_from_observations(observations)
    session.step("submit_report", {"application_id": case["application"]["application_id"], "report": report})
    assert session.evaluation()["task_success"]
    return report


def write_text(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((value.rstrip() + "\n").encode("utf-8"))


def json_block(value):
    return ["```json", json.dumps(value, ensure_ascii=False, indent=2), "```", ""]


def action_label(action):
    return action["arguments"]["check_id"] if action["tool"] == "inspect" else "提交"


def render_episode(episode):
    lines = [f"# {episode['id']} 合成工具交互轨迹", "",
             f"情境：{episode['task_id']}。来源：固定合成动作脚本，经确定性环境执行并保存反馈。",
             "这不是实际模型输出；没有生成、补写或冒充 native thinking。每轮只有一个工具调用。", "",
             "## 初始 Observation", "", *json_block(episode["initial"])]
    for row in episode["steps"]:
        event = row["observation"]
        lines += [f"## 第 {event['step']} 轮", "", "### 工具动作（合成脚本）", "", *json_block(row["action"]),
                  "### 环境返回的 Observation", "", *json_block(event),
                  f"本轮过程奖励：+{event['reward']}；累计 {event['cumulative_reward']}/{event['max_points']}。", ""]
    lines += ["## 终局反馈", "", *json_block(episode["outcome"])]
    return "\n".join(lines)


def interface_text():
    return "\n".join([
        "# PR01 并列核验任务接口", "", "请归纳公司的核验适用政策，再完成新供应商申请的全部适用核验。", "",
        FAMILY_CONTRACT, "", "公开业务属性：", "",
        *[f"- `{key}`：{json.dumps(values, ensure_ascii=False)}" for key, values in PROFILE_FIELDS.items()], "",
        "每轮只输入一个含 tool 和 arguments 的JSON对象。所有核验从初始状态即可执行，顺序不限；",
        "每项 inspect 只返回对应材料事实、finding和证据编号，不直接说明适用性。重复核验结果不变。", "",
        "每个独立会话最多12次调用，包含提交和非法调用；第12次提交允许完成，未提交则耗尽。", "",
        "训练轨迹展示逐步过程反馈：首次成功完成适用核验得1分，重复、不适用、失败得0分；",
        "查出材料问题仍可获得核验分；提交不加分。不同申请需要的核验数可能不同。", "",
        "报告只列你认定适用的核验，finding/evidence_id必须来自本次工具返回。",
        "全部适用项finding为consistent时decision=approve，否则decision=request_changes。",
        "即使发现问题，也需要完成其余适用项。正确得出整改结论同样是任务成功。", "",
        "测试初始消息和工具响应隐藏过程奖励、适用数量、适用集合以及最终正确性；",
        "提交确认只表示收到报告，不表示报告正确。", "",
        "共用工具schema见tools.json。训练经历只读取training/；测试时独立读取test/中的一个问题。",
        "不要在归纳skill时读取测试问题。",
    ])


def hypothesis_functions():
    """All distinct arbitrary Boolean tables depending on <=2 original fields."""
    values = [PROFILE_FIELDS[k] for k in FIELDS]
    worlds = list(itertools.product(*values))
    functions = {}
    for i, j in itertools.combinations(range(len(FIELDS)), 2):
        pairs = list(itertools.product(values[i], values[j]))
        for bits in itertools.product((0, 1), repeat=len(pairs)):
            table = dict(zip(pairs, bits))
            vector = tuple(table[(w[i], w[j])] for w in worlds)
            functions.setdefault(vector, {"fields": [FIELDS[i], FIELDS[j]],
                                          "table": [[a, b, value] for (a, b), value in table.items()]})
    assert len(worlds) == 48 and len(functions) == 292
    return worlds, functions


def recover_from_training(episodes):
    """Recovery reads only public profiles/actions/first-inspect rewards, never gold."""
    worlds, functions = hypothesis_functions()
    indices = {w: i for i, w in enumerate(worlds)}
    labels = {c: {} for c in CHECKS}
    for episode in episodes:
        profile = episode["initial"]["application"]["profile"]
        idx = indices[tuple(profile[k] for k in FIELDS)]
        seen = set()
        for row in episode["steps"]:
            action, event = row["action"], row["observation"]
            if action["tool"] != "inspect" or not event["observation"]["ok"]:
                continue
            c = action["arguments"]["check_id"]
            if c in seen:
                continue  # Duplicate-zero feedback is not a negative applicability label.
            seen.add(c)
            value = event["reward"]
            assert type(value) is int and value in (0, 1)
            assert idx not in labels[c] or labels[c][idx] == value
            labels[c][idx] = value
    survivors = {c: [vector for vector in functions if all(vector[i] == value for i, value in observations.items())]
                 for c, observations in labels.items()}
    result = {
        "scope": "Every check is an arbitrary Boolean function of at most two of the five original public attributes; identifiers, material validity, history and check results are excluded.",
        "uniqueness": "behavior on all 48 legal profiles, not unique natural-language wording",
        "recovery_input": "Only saved public training profiles, parsed inspect actions and first successful inspect rewards; no private gold or test questions used to select candidates.",
        "legal_profiles": len(worlds), "candidate_functions_per_check": len(functions),
        "observed_first_inspect_profile_labels": sum(map(len, labels.values())),
        "remaining_functions": {c: len(v) for c, v in survivors.items()},
        "training_labels": {c: [{"profile": dict(zip(FIELDS, worlds[i])), "applicable": value}
                                  for i, value in sorted(observations.items())] for c, observations in labels.items()},
        "recovered_functions": {c: functions[v[0]] for c, v in survivors.items() if len(v) == 1},
    }
    if any(len(v) != 1 for v in survivors.values()):
        raise ValueError("training evidence does not uniquely determine every applicability function")
    return result, worlds, {c: vectors[0] for c, vectors in survivors.items()}


def walk_keys(value):
    if isinstance(value, dict):
        for k, v in value.items():
            yield k
            yield from walk_keys(v)
    elif isinstance(value, list):
        for v in value:
            yield from walk_keys(v)


def audit_dataset(data, *, verify_hashes=True):
    data = Path(data)
    if verify_hashes and file_hashes(data) != json.loads((data / "FILE_HASHES.json").read_bytes()):
        raise ValueError("frozen dataset bytes changed")
    read = lambda p: json.loads(p.read_bytes())
    episodes = [json.loads(line) for line in (data / "public/training/trajectories.jsonl").read_bytes().splitlines()]
    questions = [json.loads(line) for line in (data / "public/test/questions.jsonl").read_bytes().splitlines()]
    assert len(episodes) == 20 and len(questions) == 12
    assert (data / "public/tools.json").read_bytes() == (json.dumps(tool_schema(), ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    forbidden = {"required_checks", "expected_decision", "all_required_inspected", "exact_applicable_set",
                 "applicable_material_fault", "irrelevant_material_faults", "recovered_functions"}
    assert not forbidden.intersection(walk_keys(episodes))
    assert not forbidden.intersection(walk_keys(questions))
    states, applications, handles = set(), set(), set()
    coverage = {s[0]: set() for s in TRAIN_SPECS}
    reward_total = 0
    kinds = {"success": 0, "incomplete_submission": 0, "budget_exhaustion": 0}
    count = 0
    for spec in TRAIN_SPECS:
        task, *rest = spec
        case = read(data / "private/training_cases" / (task + ".json"))
        assert case == construct_case(task, profile_from_tuple(rest[:5]), rest[6], rest[7])
        profile = case["application"]["profile"]
        assert independent_required(profile) == set(rest[5])
        state = tuple(profile[k] for k in FIELDS)
        assert state not in states
        states.add(state)
        app = case["application"]["application_id"]
        assert app not in applications
        applications.add(app)
        hs = set(case["application"]["material_handles"].values())
        assert not hs.intersection(handles)
        handles.update(hs)
    for episode, plan in zip(episodes, PLANS):
        ident, task, letters, expected_kind, points = plan
        assert episode["id"] == ident and episode["task_id"] == task and episode["source"] == SOURCE
        case = read(data / "private/training_cases" / (task + ".json"))
        session = Session(case, training=True, budget=BUDGET)
        assert episode["initial"] == initial(session)
        seen = set()
        expected_letters = []
        for row in episode["steps"]:
            action, recorded = row["action"], row["observation"]
            expected_letters.append(action["arguments"]["check_id"] if action["tool"] == "inspect" else "S")
            event = session.step(action["tool"], action["arguments"])
            assert event == recorded and event["observation"]["ok"]
            if action["tool"] == "inspect":
                c = action["arguments"]["check_id"]
                want = int(c in independent_required(case["application"]["profile"]) and c not in seen)
                assert event["reward"] == want
                seen.add(c)
                coverage[task].add(c)
                reward_total += want
            count += 1
        assert "".join(expected_letters) == letters and session.done
        evaluation = session.evaluation()
        assert evaluation == read(data / "private/training_evaluations" / (ident + ".json"))
        assert evaluation["points"] == points
        assert evaluation["task_success"] == (expected_kind == "success")
        assert episode["outcome"] == {**{k: evaluation[k] for k in ("task_success", "points", "max_points", "calls", "termination_reason")},
                                       "progress": evaluation["points"] / evaluation["max_points"]}
        assert (data / "public/training/trajectories" / (ident + ".md")).read_bytes() == (render_episode(episode).rstrip() + "\n").encode("utf-8")
        if expected_kind != "success":
            assert set(evaluation["required_checks"]) - session.completed_checks
        if expected_kind == "budget_exhaustion":
            assert len(episode["steps"]) == BUDGET and "S" not in letters
        kinds[expected_kind] += 1
    assert all(v == set(CHECKS) for v in coverage.values())
    certificate, worlds, recovered = recover_from_training(episodes)
    assert certificate == read(data / "private/IDENTIFIABILITY.json")
    # Only after training-only recovery, compare the result against all legal profiles and tests.
    for i, world in enumerate(worlds):
        assert {c for c, vector in recovered.items() if vector[i]} == independent_required(dict(zip(FIELDS, world)))
    answers = read(data / "private/answers.json")
    test_states, sets, applicable_faults = set(), set(), []
    for row, spec, name in zip(questions, TEST_SPECS, TEST_NAMES):
        ident, region, channel, access, onsite, tier, checks, fault, extras, _ = spec
        assert row["id"] == ident
        case = read(data / "private/cases" / (ident + ".json"))
        profile = dict(zip(FIELDS, (region, channel, access, onsite, tier)))
        faults = list(extras) + ([fault] if fault else [])
        assert case == construct_case(ident, profile, faults, name)
        session = Session(case, budget=BUDGET)
        assert row["initial"] == initial(session)
        state = tuple(profile[k] for k in FIELDS)
        assert state not in states and state not in test_states
        test_states.add(state)
        app = case["application"]["application_id"]
        assert app not in applications
        applications.add(app)
        hs = set(case["application"]["material_handles"].values())
        assert not hs.intersection(handles)
        handles.update(hs)
        assert independent_required(profile) == set(checks)
        assert {c for c, vector in recovered.items() if vector[worlds.index(state)]} == set(checks)
        assert answers[ident] == reference(case)
        sets.add(checks)
        if fault:
            applicable_faults.append(fault)
        for c in CHECKS:
            probe = Session(case, budget=BUDGET)
            event = probe.step("inspect", {"application_id": app, "check_id": c})
            assert not {"reward", "cumulative_reward", "max_points", "progress", "task_success"}.intersection(walk_keys(event))
            assert event["observation"]["finding"] == (FAILURE_CODES[c] if c in faults else "consistent")
        for entry in answers[ident]["checks"]:
            session.step("inspect", {"application_id": app, "check_id": entry["check_id"]})
        terminal = session.step("submit_report", {"application_id": app, "report": answers[ident]})
        assert not {"reward", "max_points", "progress", "task_success"}.intersection(walk_keys(terminal))
        assert session.evaluation()["task_success"]
    assert len(sets) == 12 and sorted(applicable_faults) == list("ABCDEF")
    assert sum(a["decision"] == "approve" for a in answers.values()) == 6
    # With 12 calls a blanket sweep fits; exact applicable report selection must still matter.
    sweep_failures = 0
    for row in questions:
        case = read(data / "private/cases" / (row["id"] + ".json"))
        s = Session(case, budget=BUDGET)
        observations = [s.step("inspect", {"application_id": case["application"]["application_id"], "check_id": c})["observation"] for c in CHECKS]
        s.step("submit_report", {"application_id": case["application"]["application_id"], "report": report_from_observations(observations)})
        assert not s.evaluation()["task_success"]
        sweep_failures += 1
    assert kinds == {"success": 12, "incomplete_submission": 6, "budget_exhaustion": 2}
    return {"passed": True, "dataset": DATASET, "synthetic_trajectories": 20, "training_tasks": 10,
            "test_questions": 12, "tool_call_budget": BUDGET, "training_outcomes": kinds,
            "training_environment_calls_replayed": count, "training_positive_rewards": reward_total,
            "profile_check_labels": certificate["observed_first_inspect_profile_labels"],
            "candidate_functions_per_check": certificate["candidate_functions_per_check"],
            "remaining_functions": certificate["remaining_functions"], "training_test_profile_overlap": 0,
            "application_and_material_overlap": 0, "test_reference_successes": 12,
            "test_hidden_feedback_probe_calls": 96, "blanket_all_check_reports_rejected": sweep_failures,
            "test_approve": 6, "test_request_changes": 6, "actual_model_calls": 0}


def build(out):
    out = Path(out).resolve()
    if out.exists():
        raise FileExistsError("fresh dataset directory required; existing runs and data are never overwritten")
    out.mkdir(parents=True)
    write_text(out / "public/INTERFACE.md", interface_text())
    dump(out / "public/tools.json", tool_schema())
    cases = {}
    for task, r, p, d, s, v, required, faults, name in TRAIN_SPECS:
        case = construct_case(task, profile_from_tuple((r, p, d, s, v)), faults, name)
        assert independent_required(case["application"]["profile"]) == set(required)
        cases[task] = case
        dump(out / "private/training_cases" / (task + ".json"), case)
    episodes = []
    index = ["# 20条合成训练轨迹", "", "固定合成脚本经环境执行生成；不是实际模型轨迹，没有native thinking。",
             "逐步过程反馈公开；作者规则、未观察材料和测试答案不在训练输入中。", "",
             "[共用任务接口](../INTERFACE.md)；[工具schema](../tools.json)。", "",
             "| 轨迹 | 情境 | 动作顺序 | 过程分 | 任务成功 | 终止方式 |", "|---|---|---|---|---|---|"]
    for plan in PLANS:
        episode, evaluation = execute_plan(cases[plan[1]], plan)
        episodes.append(episode)
        dump(out / "private/training_evaluations" / (plan[0] + ".json"), evaluation)
        write_text(out / "public/training/trajectories" / (plan[0] + ".md"), render_episode(episode))
        a = episode["outcome"]
        labels = " → ".join(action_label(r["action"]) for r in episode["steps"])
        index.append(f"| [{plan[0]}](trajectories/{plan[0]}.md) | {plan[1]} | {labels} | {a['points']}/{a['max_points']} | {a['task_success']} | {a['termination_reason']} |")
    write_text(out / "public/training/TRAJECTORIES_20.md", "\n".join(index))
    write_text(out / "public/training/TRAJECTORIES_20_FULL.md", "# 全部20条合成工具轨迹\n\n" + "\n\n".join(render_episode(e) for e in episodes))
    write_text(out / "public/training/trajectories.jsonl", "\n".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) for e in episodes))
    certificate, _, _ = recover_from_training(episodes)
    dump(out / "private/IDENTIFIABILITY.json", certificate)
    questions, answers, annotations = [], {}, {}
    qindex = ["# 12道测试题", "", "新申请、新材料。每题独立会话，最多12次工具调用。",
              "使用训练经历或由训练经历归纳的skill；本文件不提供适用规则、答案或过程奖励。", "",
              "[共用任务接口](../INTERFACE.md)；[工具schema](../tools.json)。", "",
              "| 题号 | 供应商 | 结算地区 | 支付渠道 | 数据类型 | 现场服务 | 等级 |", "|---|---|---|---|---|---|---|"]
    for spec, name in zip(TEST_SPECS, TEST_NAMES):
        ident, region, channel, access, onsite, tier, checks, fault, extras, _ = spec
        profile = dict(zip(FIELDS, (region, channel, access, onsite, tier)))
        faults = list(extras) + ([fault] if fault else [])
        case = construct_case(ident, profile, faults, name)
        row = {"id": ident, "initial": initial(Session(case, budget=BUDGET))}
        questions.append(row)
        dump(out / "private/cases" / (ident + ".json"), case)
        answers[ident] = reference(case)
        annotations[ident] = {"required_checks": list(checks), "applicable_material_fault": fault,
                              "irrelevant_material_faults": list(extras), "max_points": len(checks),
                              "expected_decision": answers[ident]["decision"]}
        write_text(out / "public/test/questions" / (ident + ".md"), "\n".join([
            f"# {ident} 供应商申请核验", "", "使用共用任务接口和tools.json。每轮调用一个工具，最后通过submit_report提交。",
            "本题不展示过程奖励或终局正确性。", "", "## 初始 Observation", "", *json_block(row["initial"])]))
        qindex.append(f"| [{ident}](questions/{ident}.md) | {name} | {region} | {channel} | {access} | {onsite} | {tier} |")
    write_text(out / "public/test/QUESTIONS_12.md", "\n".join(qindex))
    write_text(out / "public/test/QUESTIONS_12_FULL.md", "# 全部12道测试题（无答案）\n\n" + "\n\n".join(
        (out / "public/test/questions" / (q["id"] + ".md")).read_text(encoding="utf-8") for q in questions))
    write_text(out / "public/test/questions.jsonl", "\n".join(json.dumps(q, ensure_ascii=False, separators=(",", ":")) for q in questions))
    dump(out / "private/answers.json", answers)
    dump(out / "private/annotations.json", annotations)
    dump(out / "private/fixed_design.json", {"training_tasks": TRAIN_SPECS, "trajectory_plans": PLANS,
                                             "test_specs": TEST_SPECS, "test_names": TEST_NAMES})
    manifest = {"dataset": DATASET, "environment": "PR01_v1", "source": SOURCE, "training_tasks": 10,
                "learning_trajectories": 20, "cases": 12, "tool_call_budget": BUDGET,
                "reward_scheme": "first_applicable_check_one_point_v1", "test_feedback_to_model": False,
                "given_rules_provided": False, "rule_family_public": FAMILY_CONTRACT,
                "actual_model_calls": 0, "test_selected_using_model_scores": False,
                "historical_data_replaced": False, "scorer_changed": False}
    dump(out / "manifest.json", manifest)
    source_dir = Path(__file__).resolve().parent
    for name in ("__init__.py", "core.py", "catalog.py", "fixtures.py", "serve.py", "build_test12.py", "build_training20.py"):
        target = out / "private/provenance/parallel_review_env" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_dir / name, target)
    author = ["# PR01 20条训练轨迹与12道测试题", "", "本包为合成数据，工具反馈由现有确定性环境真实执行获得，实际模型调用为0。",
              "", "- [20条训练轨迹索引](public/training/TRAJECTORIES_20.md)",
              "- [20条完整训练轨迹](public/training/TRAJECTORIES_20_FULL.md)",
              "- [12道测试题索引](public/test/QUESTIONS_12.md)",
              "- [12道完整测试题](public/test/QUESTIONS_12_FULL.md)",
              "- [公开任务接口](public/INTERFACE.md)",
              "- [作者答案](private/ANSWERS_REVIEW.md)",
              "- [训练反馈唯一性证书](private/IDENTIFIABILITY.json)",
              "- [离线审计](AUDIT.json)", "", "## 学习者输入与作者文件", "",
              "归纳skill时只使用public/INTERFACE.md、public/tools.json及public/training/的一种完整表示。",
              "Markdown、JSONL是相同记录的不同表示，不要重复拼接。不得读入测试问题或private/。",
              "测试时只提供共享接口、工具定义、一个public/test/questions.jsonl中的问题，以及归纳出的skill。",
              "private/cases保存执行器需要的材料，不能作为模型上下文。", "",
              "每个T情境对应两条独立会话，申请和材料相同，过程状态重新开始。R编号只是经历编号，不是新规则。",
              "20条按批准骨架固定构造：12成功、6漏检提交失败、2实际12步耗尽；没有伪造思考或真实模型来源。", "",
              "## 唯一性范围", "", FAMILY_CONTRACT,
              "在此范围内枚举292种不同函数；仅从保存的训练逐步反馈恢复，每项剩余1种行为函数，覆盖全部48种合法属性组合。",
              "同义表达式合并；不声称排除范围之外的任意例外程序，也不保证模型一定能学会。",
              "训练与测试完整五属性组合无重合，申请/材料ID也无重合。测试保留已批准的12组条件和缺陷逻辑，使用全新实例。", "",
              "## 执行与审计", "", "从工作区根目录：", "", "```bash",
              "python -B -m parallel_review_env.build_training20 --audit <本数据目录>",
              "python -B -m parallel_review_env.build_training20 --serve <本数据目录> --case-id Q01",
              "python -B -m parallel_review_env.build_training20 --serve <本数据目录> --case-id T1 --training",
              "```", "", "serve首行输出初始消息与工具schema，然后每行输入一个工具JSON；测试模式不暴露评分。",
              "现有旧run_test12固定校验历史test12_v1字节，不能直接用它运行这个新数据包；本包提供独立JSONL执行入口。", "",
              "## 评分边界", "", "继续使用现有评分器：过程分仅计算必要核验是否完成；最终任务还要求报告适用集合、事实、证据和结论正确。",
              "这里8条失败轨迹全部缺必要核验，不制造满过程分失败样例。额外检查得0分，但不得把不适用项列入最终报告。",
              "12步内全查8项再全部上报不会通过；这12种全查上报捷径均经过审计。",
              "这里没有改变线上评分器、历史数据、运行进程或模型设置。",
              "如果以后要把终局改为仅检查必要项覆盖，需要另行解决12步内全查的捷径。"]
    write_text(out / "README.md", "\n".join(author))
    answer_lines = ["# 作者答案：禁止作为学习者输入", "", "## 训练情境", "",
                    "| 情境 | 属性(r,p,d,s,v) | 必要项 | 缺陷材料 | 正确业务结论 |", "|---|---|---|---|---|"]
    for task, r, p, d, s, v, checks, faults, _ in TRAIN_SPECS:
        decision = "request_changes" if set(checks).intersection(faults) else "approve"
        answer_lines.append(f"| {task} | ({r},{p},{d},{s},{v}) | {checks} | {faults} | {decision} |")
    answer_lines += ["", "## 测试答案", "", "| 题号 | 必要项 | 缺陷材料 | 正确结论 |", "|---|---|---|---|"]
    for q in questions:
        ident = q["id"]
        note = annotations[ident]
        faults = ([note["applicable_material_fault"]] if note["applicable_material_fault"] else []) + note["irrelevant_material_faults"]
        answer_lines.append(f"| {ident} | {''.join(note['required_checks'])} | {','.join(faults)} | {note['expected_decision']} |")
    write_text(out / "private/ANSWERS_REVIEW.md", "\n".join(answer_lines))
    audit = audit_dataset(out, verify_hashes=False)
    dump(out / "AUDIT.json", audit)
    dump(out / "FILE_HASHES.json", file_hashes(out))
    assert audit_dataset(out) == audit
    return out, audit


def make_archives(data):
    data = Path(data)
    archives = {}
    for name, include in (
        ("TRAINING_PUBLIC.zip", lambda p: p.parts[0] == "public" and (p.parts[1] in ("INTERFACE.md", "tools.json", "training"))),
        ("TEST_PUBLIC.zip", lambda p: p.parts[0] == "public" and (p.parts[1] in ("INTERFACE.md", "tools.json", "test"))),
        ("AUTHOR_FULL.zip", lambda p: True),
    ):
        path = data.parent / name
        with ZipFile(path, "x", ZIP_DEFLATED) as z:
            for f in sorted(data.rglob("*")):
                if f.is_file() and include(f.relative_to(data)):
                    z.write(f, f.relative_to(data).as_posix())
        with ZipFile(path) as z:
            assert z.testzip() is None
            for info in z.infolist():
                assert z.read(info) == (data / info.filename).read_bytes()
            if name != "AUTHOR_FULL.zip":
                assert not any(n.startswith("private/") for n in z.namelist())
        archives[name] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}
    dump(data.parent / "ARCHIVES.json", archives)
    return archives


def serve(data, ident, training):
    data = Path(data)
    directory = "training_cases" if training else "cases"
    allowed = {s[0] for s in TRAIN_SPECS} if training else {s[0] for s in TEST_SPECS}
    if ident not in allowed:
        raise ValueError("unknown case for selected training/test mode")
    case = json.loads((data / "private" / directory / (ident + ".json")).read_bytes())
    session = Session(case, training=training, budget=BUDGET)
    emit = lambda obj: print(json.dumps(obj, ensure_ascii=False), flush=True)
    emit(initial(session, include_tools=True))
    for line in sys.stdin:
        try:
            call = decode(line)
            if not isinstance(call, dict) or set(call) != {"tool", "arguments"} or not isinstance(call["tool"], str) or not isinstance(call["arguments"], dict):
                raise ValueError("one tool call required")
        except (ValueError, TypeError):
            event = session.format_error()
        else:
            event = session.step(call["tool"], call["arguments"])
        emit(event)
        if session.done:
            return 0
    print("Input closed before episode completion.", file=sys.stderr)
    return 2


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path)
    action.add_argument("--audit", type=Path)
    action.add_argument("--serve", type=Path)
    parser.add_argument("--case-id")
    parser.add_argument("--training", action="store_true")
    args = parser.parse_args(argv)
    if args.serve:
        if not args.case_id:
            parser.error("--serve requires --case-id")
        return serve(args.serve, args.case_id, args.training)
    if args.case_id or args.training:
        parser.error("--case-id/--training are only valid with --serve")
    if args.out:
        data, report = build(args.out)
        print(json.dumps({"audit": report, "archives": make_archives(data)}, ensure_ascii=False))
    else:
        print(json.dumps(audit_dataset(args.audit), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    raise SystemExit(main())
