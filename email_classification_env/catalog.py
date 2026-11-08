"""Tool contracts shared by every mail instance."""
if __package__:
    from .policy import LABELS
else:
    from policy import LABELS

def tool(name, description, properties, required=()):
    return {"name": name, "description": description, "parameters": {
        "type": "object", "properties": properties, "required": list(required), "additionalProperties": False}}

TOOLS = [
    tool("list_emails", "分页查看邮件ID、主题、发件人和提交状态。", {
        "offset": {"type": "integer", "minimum": 0}, "limit": {"type": "integer", "minimum": 1, "maximum": 20}}),
    tool("read_email", "读取一封待分类邮件的正文与元数据。",
         {"email_id": {"type": "string"}}, ("email_id",)),
    tool("submit_priority", "提交邮件类别和可选的简短依据；每封只提交一次。", {
        "email_id": {"type": "string"}, "priority": {"type": "string", "enum": list(LABELS)},
        "reason": {"type": "string"}}, ("email_id", "priority")),
    tool("finish", "结束本次尝试；未提交邮件保留为缺失答案。", {}),
]


ONE_STEP_TOOLS = [tool for tool in TOOLS if tool["name"] == "submit_priority"]
