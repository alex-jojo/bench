"""English edition of the fixed mixed-mail vocabulary and its public rule contract."""
import hashlib
import json
import re


HAN = re.compile(r"[\u3400-\u9fff]")
TASK = "Classify the complete email below as P0, P1, P2, or P3. Submit once to end the task."
TEXT = {
    "根据下面完整邮件提交一次P0/P1/P2/P3分类，提交后任务结束。": TASK,
    "林悦": "Yue Lin",
    "项目专员": "Project Specialist",
    "首席运营官": "Chief Operating Officer",
    "协作事项的进展同步": "Update on our joint work",
    "各位同事好，": "Hello everyone,",
    "技术排查确认，内部处理服务目前运行正常。": "Our technical team has confirmed that the internal processing service is running normally.",
    "技术排查确认，内部处理服务的进程发生了故障，目前尚未恢复。": "Our technical team has confirmed that the internal processing service has failed and has not yet recovered.",
    "客户侧确认，这项业务仍在正常办理，没有受到影响。": "The customer has confirmed that their work is proceeding normally and is unaffected.",
    "客户侧确认，这项业务目前受阻，暂时无法继续办理。": "The customer has confirmed that their work is blocked and cannot proceed for now.",
    "针对本次待办事项，已经验证有一套可用的替代处理办法。": "We have verified that a workaround is available for this request.",
    "针对本次待办事项，目前没有可用的替代处理办法。": "There is currently no workaround available for this request.",
    "本次事项尚未约定交付日期或完成截止时间。": "We have not agreed on a delivery date or completion deadline for this request.",
    "双方已经明确约定在11月10日09:00前完成本次事项的交付。": "Both parties have agreed that delivery must be completed by 09:00 on November 10.",
    "请按日常安排跟进，收到后回复确认即可。": "Please follow up on the usual schedule and acknowledge receipt.",
    "这件事很急，请立即处理并尽快回复。": "This is urgent. Please act immediately and reply as soon as possible.",
    "首席运营官｜云舟科技": "Chief Operating Officer | Yunzhou Technology",
    "项目专员｜云舟科技": "Project Specialist | Yunzhou Technology",
    "邮件已完整读取；现记录本例提交。": "I have read the entire email and will now record my submission.",
    "记录本例提交。": "Recording my submission for this case.",
}

RULE_FAMILY = """# Constraints on candidate priority rules

Each email supplies six Boolean facts: (a) a service failure, (b) an impact on the customer's work, (c) no available workaround, (d) an explicit deadline, (e) an executive sender, and (f) an urgent request for action.

- Evaluate three conditions in order. Use the first match, or the default if none match.
- Use each of the six factors once across the three conditions. Each condition has one to three factors.
- A condition may consist of a single factor, two or three factors joined by AND or OR, or two factors joined by AND followed by OR with a third factor. Examples include a, ab, abc, a OR b, a OR b OR c, and ab OR c.
- Adjacent letters indicate AND. AND takes precedence over OR. The rules use no negation, nested parentheses, counts, weights, or numeric thresholds.
- The three matches and the default use P0, P1, P2, and P3 once each. Infer the assignment from the records.
- Each trajectory contains one independent submission. The Boolean fields label_correct and task_success report whether that submission was correct. A false value rules out the submitted label for that case.

These structural constraints are the assumptions behind rule identifiability. They disclose no instance's factor grouping, condition order, or mapping to priority labels. If future experiments include these constraints in model input, disclose them consistently across conditions and record the version. The earlier no-context development calibration omitted these constraints, so its scores belong to a different prompt setting.
"""


def english(value):
    """Translate the fixed corpus without altering any identifiers or outcomes."""
    if isinstance(value, dict):
        return {key: english(item) for key, item in value.items()}
    if isinstance(value, list):
        return [english(item) for item in value]
    if not isinstance(value, str) or not HAN.search(value):
        return value
    lines = value.split("\n")
    for index, line in enumerate(lines):
        if HAN.search(line):
            try:
                lines[index] = TEXT[line]
            except KeyError as exc:
                raise ValueError(f"Unrecognized mixed-mail source text: {line!r}") from exc
    return "\n".join(lines)


def english_jsonl(rows):
    return "".join(json.dumps(english(row), ensure_ascii=False, separators=(",", ":")) + "\n"
                   for row in rows).encode("utf-8")


def english_training(source_path):
    """Retain the synthetic replay contract and bind it to the translated bytes."""
    data = source_path.read_bytes()
    contract = json.loads(source_path.with_name("LABEL_CONTRACT.json").read_text(encoding="utf-8"))
    if contract["trajectory_sha256"] != hashlib.sha256(data).hexdigest():
        raise ValueError(f"Training data do not match the recorded replay contract: {source_path}")
    from skill_experiments.bool_protocol import public_replay
    translated = english_jsonl(public_replay(json.loads(line)) for line in data.splitlines())
    return translated, {**contract, "trajectory_sha256": hashlib.sha256(translated).hexdigest()}
