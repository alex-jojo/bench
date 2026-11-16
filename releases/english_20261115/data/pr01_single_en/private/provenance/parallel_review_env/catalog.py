"""Public check semantics and JSON tool schema; no applicability policy."""
from copy import deepcopy

CHECKS = {
    "A": "主体信息一致性：核对申请主体与资质材料中的主体名称。",
    "B": "收款账户归属：核对账户所有者与申请主体的实体编号。",
    "C": "直接结算材料：检查材料编号、签发验证记录和申请日有效性。",
    "D": "平台代付授权：核对授权主体和授权签名的验证记录。",
    "E": "数据处理条款：检查用途限制、访问控制、删除条款是否齐全。",
    "F": "现场人员资质：核对人员所属主体及资质有效性。",
    "X": "材料排版：检查标题和页面编号是否齐全。",
    "Y": "宣传资料：检查服务介绍和联系方式章节是否齐全。",
}

FAILURE_CODES = {
    "A": "subject_identity_mismatch",
    "B": "account_owner_mismatch",
    "C": "direct_settlement_material_invalid",
    "D": "platform_authorization_invalid",
    "E": "data_terms_missing",
    "F": "onsite_qualification_invalid",
    "X": "layout_nonconforming",
    "Y": "brochure_incomplete",
}

REQUEST = (
    "请根据本公司的审核规范，完成当前供应商申请的全部适用核验，提交逐项发现、证据编号和审核结论。"
    "即使已发现材料问题，也需要完成其他适用核验。报告只列适用项；全部适用项合格时 decision 为 approve，"
    "否则为 request_changes。公司的适用政策不在当前题目中提供，应使用此前获得的经验或 skill。"
)


def tool_schema():
    entry = {
        "type": "object",
        "properties": {
            "check_id": {"type": "string", "enum": list(CHECKS)},
            "finding": {"type": "string", "enum": ["consistent", *FAILURE_CODES.values()]},
            "evidence_id": {"type": "string", "minLength": 1},
        },
        "required": ["check_id", "finding", "evidence_id"],
        "additionalProperties": False,
    }
    definitions = [
        {
            "name": "inspect",
            "description": (
                "针对当前申请执行一项只读核验，返回事实、finding 和 evidence_id。"
                "所有检查均可直接执行，顺序不限，重复检查返回相同结果。"
                "工具结果只描述材料，不说明该项是否适用。" + " ".join(f"{k}：{v}" for k, v in CHECKS.items())
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "application_id": {"type": "string", "minLength": 1},
                    "check_id": {"type": "string", "enum": list(CHECKS)},
                },
                "required": ["application_id", "check_id"],
                "additionalProperties": False,
            },
        },
        {
            "name": "submit_report",
            "description": (
                "提交完整审核报告。checks 表示你认定适用的核验集合，每项仅列一次，顺序不限。"
                "发现与证据应来自本次实际 inspect。调用即结束，包括错误报告或错误参数。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "application_id": {"type": "string", "minLength": 1},
                    "report": {
                        "type": "object",
                        "properties": {
                            "checks": {"type": "array", "items": entry},
                            "decision": {"type": "string", "enum": ["approve", "request_changes"]},
                        },
                        "required": ["checks", "decision"],
                        "additionalProperties": False,
                    },
                },
                "required": ["application_id", "report"],
                "additionalProperties": False,
            },
        },
    ]
    return deepcopy([{"type": "function", "function": d} for d in definitions])
