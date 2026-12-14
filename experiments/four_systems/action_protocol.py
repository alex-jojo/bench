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
        "enable_device(device) — device is one catalog ID (string).",
        "ready() — takes an empty arguments object.",
    ),
    "OL": (
        "add_section(section) — section is one catalog ID (string).",
        "submit() — takes an empty arguments object.",
    ),
}


def tool_catalog(instance):
    catalog = "\n".join("- " + entry for entry in TOOLS[instance[:2]])
    if instance.startswith("PR"):
        from parallel_review_env.catalog import CHECKS
        catalog += "\n" + "\n".join(f"{key}: {meaning}" for key, meaning in CHECKS.items())
    return catalog


FLAT_FEEDBACK = ("At the top level, ok (boolean) says whether the tool call succeeded. If false, error (string) "
                 "explains the rejection. calls_left (integer) counts the remaining calls. ")
STEP_INPUT = {
    "GB": FLAT_FEEDBACK + "box is the entire updated array of item IDs, including duplicates. "
          "status is open, sealed, or exhausted. Only open permits another action.",
    "PR": "At the top level, step is the one-based call number, remaining_calls is the number of calls left, and done is a "
          "boolean. When done is true, termination_reason is submitted or tool_call_budget_exhausted and the episode ends. "
          "Read the tool result inside observation. observation.ok is true when the call succeeds. On rejection, observation.error explains why. "
          "A format error consumes one call.{recovery} "
          "A successful inspect returns observation.check_id, observation.material_handle, observation.facts (an object), "
          "observation.finding and observation.evidence_id. Use the returned finding and evidence_id strings for that check "
          "in the report. On submission, observation.accepted acknowledges receipt. The grader evaluates the report separately.",
    "MR": FLAT_FEEDBACK + "on is the complete updated array of IDs currently on. status is open, ready, or exhausted. "
          "Only open permits another action.",
    "OL": FLAT_FEEDBACK + "draft is the complete array of section IDs in append order, including duplicates. "
          "status is open, submitted, or exhausted. "
          "Only open permits another action.",
}


ACTION_EXAMPLE = {
    "GB": '{"tool":"pack","arguments":{"item":"<shelf ID>"}}',
    "PR": '{"tool":"inspect","arguments":{"application_id":"<current application ID>","check_id":"<check ID>"}}',
    "MR": '{"tool":"enable_device","arguments":{"device":"<device ID>"}}',
    "OL": '{"tool":"add_section","arguments":{"section":"<section ID>"}}',
}


def observation_protocol(instance, *, show_step_rewards):
    family = instance[:2]
    feedback = ("Each live tool result includes a top-level reward, the integer 0 or 1 earned by the last action. "
                "The terminal task_success is graded separately." if show_step_rewards else
                "Step scores are hidden in this run. Live tool results omit reward. A missing reward conveys no score.")
    if family == "OL":
        return ("### Tool calls\n\nUse a single lowercase letter from the Section ID column in place of <section ID>.\n"
                + ACTION_EXAMPLE[family] + '\nTo finish, send {"tool":"submit","arguments":{}} on its own turn.\n\n'
                "### Observation\n\n" + STEP_INPUT[family] + " " + feedback)
    recovery = " If done is false, correct the error and resend the action on your next turn."
    return ("### First user message\n\nRead the work order and its catalog. Use the IDs in the work order "
            "when calling tools. Any reference material follows the work order.\n\n### Subsequent user messages\n\n"
            "After a call, read the JSON object following the observation heading. " + STEP_INPUT[family].format(recovery=recovery) + " " + feedback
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
