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
    catalog = "\n".join("- " + entry for entry in TOOLS[instance[:2]])
    if instance.startswith("PR"):
        from parallel_review_env.catalog import CHECKS
        catalog += "\n" + "\n".join(f"{key}: {meaning}" for key, meaning in CHECKS.items())
    return catalog


# These fields describe live user messages, including task-specific nesting.
INITIAL_INPUT = {
    "GB": "order contains the five Boolean attributes. shelf maps string item IDs to names. "
          "box lists the packed IDs, one entry per unit. calls_left is the integer call budget remaining.",
    "PR": "The outer object contains initial_observation and tools. initial_observation.environment names the task, "
          "request gives the goal, tool_call_budget is the initial integer budget, and protocol states the turn rules. "
          "Within initial_observation.application, application_id is the ID to pass to tools, supplier_name names the supplier, "
          "profile gives the five attributes, and material_handles maps check IDs to material handles. "
          "The tools array describes the available functions and their argument schemas.",
    "MR": "venue is the venue ID. booking contains the five Boolean attributes. devices maps string switch IDs "
          "to names. on lists all IDs currently switched on. Every other device is off. calls_left is the integer budget remaining.",
    "OL": "company is the company ID. work_order.id identifies the order, work_order.flags holds the five Boolean attributes, "
          "and work_order.reference maps field names to their string values. catalog maps each section ID to its title and "
          "fields (an array of required field names). draft is the ordered list of appended sections. calls_left is the integer budget remaining.",
}

FLAT_FEEDBACK = ("At the top level, ok (boolean) says whether the tool call succeeded. If false, error (string) "
                 "explains the rejection. calls_left (integer) counts the remaining calls. ")
STEP_INPUT = {
    "GB": FLAT_FEEDBACK + "box is the entire updated array of item IDs, including duplicates. "
          "status is open, sealed, or exhausted. Only open permits another action.",
    "PR": "At the top level, step is the one-based call number, remaining_calls is the number of calls left, and done is a "
          "boolean. When done is true, termination_reason is submitted or tool_call_budget_exhausted and the episode ends. "
          "Read the tool result inside observation. observation.ok is true when the call succeeds. On rejection, observation.error explains why. "
          "A format error consumes one call. If done is false, correct the error and resend the action on your next turn. "
          "A successful inspect returns observation.check_id, observation.material_handle, observation.facts (an object), "
          "observation.finding and observation.evidence_id. Use the returned finding and evidence_id strings for that check "
          "in the report. On submission, observation.accepted acknowledges receipt. The grader evaluates the report separately.",
    "MR": FLAT_FEEDBACK + "on is the complete updated array of IDs currently on. status is open, ready, or exhausted. "
          "Only open permits another action.",
    "OL": FLAT_FEEDBACK + "draft is the complete updated array in append order. Each entry contains a section ID under "
          "section and a fields object with the strings written for that section. status is open, submitted, or exhausted. "
          "Only open permits another action.",
}


ACTION_EXAMPLE = {
    "GB": '{"tool":"pack","arguments":{"item":"<shelf ID>"}}',
    "PR": '{"tool":"inspect","arguments":{"application_id":"<current application ID>","check_id":"<check ID>"}}',
    "MR": '{"tool":"set_device","arguments":{"device":"<device ID>","on":true}}',
    "OL": '{"tool":"write_section","arguments":{"section":"<section ID>","fields":{"<field name>":"<value from reference>"}}}',
}


def observation_protocol(instance, *, show_step_rewards):
    family = instance[:2]
    feedback = ("Each live tool result includes a top-level reward, the integer 0 or 1 earned by the last action. "
                "The terminal task_success is graded separately." if show_step_rewards else
                "Step scores are hidden in this run. Live tool results omit reward. A missing reward conveys no score.")
    return ("### First user message\n\nRead the initial task from the JSON object in the first user message. "
            + INITIAL_INPUT[family] + "\n\n### Subsequent user messages\n\n"
            "After a call, read the JSON object following the observation heading. " + STEP_INPUT[family] + " " + feedback
            + "\n\nExample action shape (replace placeholders with current values and supply all fields required for the chosen action)\n"
            + ACTION_EXAMPLE[family]
            + ("\nAn inspect call ends with two closing braces: one closes arguments and one closes the outer object. "
               "If an inspect call is rejected, the check is still pending. Verify the tool name and JSON syntax, then retry that check. "
               "Use a finding and evidence_id in the report only after a successful inspect returns them for that check."
               if family == "PR" else ""))


PROTOCOL = """### Strict action protocol

Read the latest observation and choose exactly one action from the tool catalog.
Your entire final response must be one valid JSON object with exactly two keys, "tool" and "arguments". Use one listed tool name as a string and put its named parameters in the arguments object. Copy IDs exactly as supplied in the current episode. For a tool without parameters, use an empty arguments object.
Start the response with { and stop at its matching }. Never send a second object, a JSON array of calls, a Markdown fence, comments, or explanatory text.

Wait for the environment's observation before choosing the next action. Use the observed state and remaining budget. If a call is rejected, use the returned state to recover. Avoid repeating completed work."""

CALL_BUDGET = ("The budget is 12 calls, including rejected calls and the final action. Reserve one call to finish. "
               "Send the final action on its own turn once the completion conditions are met.")

TURN_REMINDER = "For this turn, send one tool-call object. Stop at its closing brace and wait."
