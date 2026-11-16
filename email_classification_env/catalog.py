"""Tool contracts shared by every mail instance."""
if __package__:
    from .policy import LABELS
else:
    from policy import LABELS

def tool(name, description, properties, required=()):
    return {"name": name, "description": description, "parameters": {
        "type": "object", "properties": properties, "required": list(required), "additionalProperties": False}}

TOOLS = [
    tool("list_emails", "List email IDs, subjects, senders, and submission status, one page at a time.", {
        "offset": {"type": "integer", "minimum": 0}, "limit": {"type": "integer", "minimum": 1, "maximum": 20}}),
    tool("read_email", "Read the body and metadata of one email awaiting classification.",
         {"email_id": {"type": "string"}}, ("email_id",)),
    tool("submit_priority", "Submit one priority per email, with an optional brief reason.", {
        "email_id": {"type": "string"}, "priority": {"type": "string", "enum": list(LABELS)},
        "reason": {"type": "string"}}, ("email_id", "priority")),
    tool("finish", "End the attempt. Emails without submissions are scored as missing.", {}),
]


ONE_STEP_TOOLS = [tool for tool in TOOLS if tool["name"] == "submit_priority"]
