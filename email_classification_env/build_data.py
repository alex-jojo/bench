"""Generate pilot email INPUTS, not learning trajectories or agent decisions."""
from __future__ import annotations
import argparse
import csv
import itertools
import re
from collections import Counter
from pathlib import Path
if __package__:
    from .bench import ROOT, LABELS, classify, read_json, write_json
else:
    from bench import ROOT, LABELS, classify, read_json, write_json

BITS = [
    "111111", "000100", "100000", "001000", "111110",
    "110110", "001011", "111000", "011011", "101100",
    "110000", "010101", "111101", "111100", "100011",
    "010000", "010010", "000001", "000010", "000011",
]
POLICY = {
    "instance": "M01", "variables": {
        "a": "发生系统故障", "b": "影响客户业务", "c": "没有可用替代方案",
        "d": "存在明确截止时间且不超过24小时", "e": "发件人是高管", "f": "使用紧急措辞"},
    "rules": [
        {"label": "P0", "any_of": [["a", "b", "c"]]},
        {"label": "P1", "any_of": [["a", "b"], ["d"]]},
        {"label": "P2", "any_of": [["a"], ["b"]]},
    ],
    "default": "P3", "matching": "first_match",
}
CLAUSES = {
    "a": ("当前系统运行正常，没有发生故障。", "当前相关系统发生了故障。"),
    "b": ("目前没有客户业务受到影响。", "目前客户的业务办理已受到影响。"),
    "c": ("现有替代方案已经验证可用。", "目前没有可用的替代方案。"),
}
ROLES = {"chief": ["首席运营官", "技术副总裁", "商务副总裁"],
         "staff": ["值班工程师", "行政专员", "客户协调员", "IT支持工程师"]}
TOPICS = [
    "支付服务", "培训材料", "内部报表", "归档页签", "订单提交",
    "交付协调", "内部文档", "客户导出", "授权资料", "内部核对",
    "业务主通道", "客户交接", "票据处理", "对账事项", "内部打印",
    "客户资料", "数据核验", "内部封面", "展示材料", "模板确认",
]
HOURS = [6, 24, 25, 25, 5, 2, 25, 25, 25, 2, 25, 5, 2, 24, 47, 47, 25, 25, 47, None]

def render(index, bits):
    x = dict(zip("abcdef", map(int, bits)))
    role_list = ROLES["chief" if x["e"] else "staff"]
    role = role_list[index % len(role_list)]
    prefix = "紧急：" if x["f"] else ""
    sentences = [CLAUSES[v][x[v]] for v in "abc"]
    hours = HOURS[index]
    sentences.append(f"距明确截止还有 {hours} 小时。" if hours is not None else "本事项没有明确截止时间。")
    sentences.append("情况紧急，请立即安排处理。" if x["f"] else "请按内部政策安排处理。")
    return {
        "id": f"M{index+1:03d}", "thread_id": f"thread-{index+1:03d}",
        "received_at": "2026-10-31T09:00:00+08:00",
        "from": {"name": f"同事{index+1:02d}", "role": role, "email": f"sender{index+1:02d}@mail.example"},
        "to": ["triage@organization.example"],
        "subject": prefix + TOPICS[index] + "情况记录", "body": "\n".join(sentences),
    }

def extract_rendered_features(message):
    x = {}
    for var, clauses in CLAUSES.items():
        matches = [i for i, clause in enumerate(clauses) if clause in message["body"]]
        if len(matches) != 1:
            raise ValueError(f"ambiguous {var} in {message['id']}")
        x[var] = matches[0]
    hours = re.findall(r"距明确截止还有 (\d+) 小时", message["body"])
    if hours:
        if len(hours) != 1:
            raise ValueError("ambiguous deadline")
        x["d"] = int(int(hours[0]) <= 24)
    elif "本事项没有明确截止时间。" in message["body"]:
        x["d"] = 0
    else:
        raise ValueError("missing deadline facts")
    x["e"] = int(message["from"]["role"] in ROLES["chief"])
    x["f"] = int(message["subject"].startswith("紧急：") and "情况紧急，请立即安排处理。" in message["body"])
    return x

POLICY_TEXT = """# M01 作者政策（仅供研究者；given模式才交给试跑Agent）

按顺序匹配，命中后停止：
1. 发生系统故障、影响客户业务、没有可用替代方案同时成立：P0。
2. 否则，故障且影响客户，或者存在24小时内（包含24小时）的明确截止时间：P1。
3. 否则，发生故障或者影响客户业务：P2。
4. 其余：P3。

布尔形式：q0=abc；q1=ab∨d；q2=a∨b。依次匹配P0、P1、P2，默认P3。
e（高管身份）和f（紧急措辞）不参与这套政策；d会影响P1，不影响P0资格。
没有明确截止时间时d=0。本批次不包含已过期截止、缺失事实或其他隐藏政策。
这是合成组织政策，不代表行业通行标准。
"""
INSTRUCTION = """# 邮件优先级分类：本地交互试跑

将当前批次每封邮件分成P0、P1、P2或P3，完成后调用finish。
输入邮件彼此独立。截止时间相对于各封邮件的收到时间计算；24小时包含等号。
需要考虑的候选信息包括系统故障、客户影响、替代方案、截止时间、发件人职位和措辞。
组织具体政策由本次运行的设置决定，不能默认采用通用行业标准。

工具：list_emails、read_email、submit_priority、finish。
每封邮件只能提交一次。可以附一两句依据，但依据文本本轮不自动判分。
默认提交后仅确认已记录，分类对错由后台逐封核验，结束后供研究者查看。

这里是待分类输入，不是带正确标签的学习经验包；没有预先写好的Agent操作或轨迹。
"""

def audit_dataset(data):
    data = Path(data)
    public = read_json(data / "public/mailbox.json")
    policy = read_json(data / "designer/policy.json")
    features = read_json(data / "designer/features.json")["features"]
    answers = read_json(data / "designer/answer_key.json")["expected_priorities"]
    messages = public["messages"]
    ids = [m["id"] for m in messages]
    assert len(ids) == len(set(ids)) == 20
    assert set(ids) == set(features) == set(answers)
    for message in messages:
        x = features[message["id"]]
        assert extract_rendered_features(message) == x
        assert classify(x, policy) == answers[message["id"]]
        assert message["from"]["email"].endswith("@mail.example")
    # An independent direct expression checks rule order across the FULL domain.
    for bits in itertools.product((0, 1), repeat=6):
        a, b, c, d, e, f = bits
        truth = "P0" if a and b and c else "P1" if (a and b) or d else "P2" if a or b else "P3"
        assert classify(dict(zip("abcdef", bits)), policy) == truth
    forbidden = {"priority", "historical_label", "label", "features", "bits", "rules", "reward", "success", "expected_priorities"}
    def check(obj):
        if isinstance(obj, dict):
            assert not forbidden.intersection(obj)
            for value in obj.values():
                check(value)
        elif isinstance(obj, list):
            for value in obj:
                check(value)
    check(public)
    return {"instance": "M01", "input_emails": len(ids), "label_counts_author_only": dict(Counter(answers.values())),
            "rendered_facts_match_designer_features": True, "full_domain_policy_checks": 64,
            "public_mailbox_has_no_labels_or_rules": True, "historical_trajectories_generated": 0,
            "model_calls": 0, "scope": "pilot_environment_validation_not_identifiability_or_model_performance"}

def build(data):
    data = Path(data)
    if data.exists():
        raise ValueError("output data directory already exists; choose a new --out directory")
    messages = [render(i, bits) for i, bits in enumerate(BITS)]
    features = {m["id"]: dict(zip("abcdef", map(int, bits))) for m, bits in zip(messages, BITS)}
    answers = {mid: classify(x, POLICY) for mid, x in features.items()}
    write_json(data / "public/mailbox.json", {"instance": "M01", "purpose": "unlabeled_pilot_inputs", "messages": messages})
    (data / "public/instruction.md").write_text(INSTRUCTION, encoding="utf-8")
    readable = ["# 20封待分类邮件（无类别答案）", ""]
    for m in messages:
        readable += [f"## {m['id']}：{m['subject']}", "", f"发件人：{m['from']['name']}（{m['from']['role']}）",
                     f"收到时间：{m['received_at']}", "", m["body"], ""]
    (data / "public/mailbox.md").write_text("\n".join(readable), encoding="utf-8")
    write_json(data / "designer/policy.json", POLICY)
    write_json(data / "designer/features.json", {"features": features, "purpose": "author_only"})
    write_json(data / "designer/answer_key.json", {"expected_priorities": answers, "purpose": "author_only"})
    (data / "designer/policy.md").write_text(POLICY_TEXT, encoding="utf-8")
    with (data / "designer/truth_table.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([*"abcdef", "priority"])
        for bits in itertools.product((0, 1), repeat=6):
            writer.writerow([*bits, classify(dict(zip("abcdef", bits)), POLICY)])
    result = audit_dataset(data)
    write_json(data / "designer/validation.json", result)
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT / "data")
    args = parser.parse_args()
    print(__import__("json").dumps(build(args.out), ensure_ascii=False, indent=2))
