"""The tool catalog is public input for both task execution and offline skill creation."""

TOOLS = {
    "GB": (
        "pack(item) — item is one shelf ID (string).",
        "seal() — takes an empty arguments object.",
    ),
    "PR": (
        "inspect(application_id, check_id) — both arguments are strings from the current application.",
        "submit_report(application_id, report) — application_id is the current ID (string). "
        "report is an object with checks (an array) and decision (a string). Each checks entry "
        "is an object with the string fields check_id, finding and evidence_id. "
        "The decision is approve or request_changes.",
    ),
    "MR": (
        "set_device(device, on) — device is one catalog ID (string). on is a JSON boolean, true or false.",
        "ready() — takes an empty arguments object.",
    ),
    "OL": (
        "write_section(section, fields) — section is one catalog ID (string). "
        "fields is an object mapping that section's field names to their string values.",
        "submit() — takes an empty arguments object.",
    ),
}


def tool_catalog(instance):
    return "\n".join("- " + entry for entry in TOOLS[instance[:2]])


PROTOCOL = """### Strict action protocol

Read the latest observation and choose exactly one action from the tool catalog.
Your entire final response must be one valid JSON object with exactly two keys, "tool" and "arguments". Use the listed tool name as a string and put its named parameters in the arguments object. For a tool without parameters, use an empty arguments object.
Start the response with { and stop at its matching }. Never send a second object, a JSON array of calls, a Markdown fence, comments, or explanatory text.

Wait for the environment's observation before choosing the next action. Use the observed state and remaining budget. If a call is rejected, use the returned state to recover. Avoid repeating completed work.
The budget is 12 calls, including rejected calls and the final action. Reserve one call to finish. Send the final action on its own turn once the completion conditions are met."""

TURN_REMINDER = "For this turn, send one tool-call object. Stop at its closing brace and wait."
