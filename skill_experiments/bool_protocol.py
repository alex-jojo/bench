"""Shared model-facing contract for the balanced Boolean classification tasks."""

import json

from .induction_prompts import POOLED, SINGLE

PROTOCOL = "bool_shared_context_v3"
PRIORITIES = ("P0", "P1", "P2", "P3")

# Only public properties of the policy family belong here.
TASKS = {
    "MX": (
        "Read one complete email and choose its priority under the current organization's policy. "
        "P0 is the most urgent priority and P3 is the least urgent.",
        (
            "The email reports a service failure.",
            "The customer's business is affected.",
            "No workaround is available.",
            "The email states a deadline for completing the work. Any stated deadline counts, however near or far.",
            "The sender is an executive.",
            "The sender explicitly asks for urgent or immediate action. "
            "A request to follow the usual schedule makes f false, even if a deadline is near or the customer's work is blocked.",
        ),
        "Use one positive fact, two or three facts joined by AND or by OR, or (X AND Y) OR Z. "
        "AND takes precedence over OR.",
    ),
    "OD": (
        "Read one order and choose the promotion applied by the current store.",
        (
            "This is the customer's first order (zero prior completed orders).",
            'Membership status is "Member". "Regular customer" makes this fact false.',
            "The customer placed the order through the app.",
            "The merchandise subtotal before discounts and excluding shipping is at least CNY 200.",
            "The order includes a store-brand item.",
            "The order was placed on Saturday or Sunday.",
        ),
        "Use one positive fact, or two or three positive facts joined by AND or by OR.",
    ),
    "CO": (
        "Read the path of the single changed file and choose the team that owns it in the current repository.",
        (
            "The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.\n"
            "    Both `sdk/src/payments/` and `sdk/tests/payments/` satisfy a.\n"
            "    Determine the module from this directory alone. Ignore the filename, "
            "the file's business purpose, and any later directory named `payments`.",
            "The path starts with `sdk/tests/`.",
            "A directory component is exactly `generated`.",
            "A directory component is exactly `v2`.",
            "A directory component is exactly `models`.",
            "The filename ends with `.py`.",
        ),
        "Use one positive fact, two or three facts joined by AND or by OR, "
        "X AND (Y OR Z), or X OR (Y AND Z).",
    ),
    "HT": (
        "All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. "
        "All four hotels are available and within budget. Times are local to the destination.",
        (
            "A meeting starts strictly before 09:00 on the morning after the scheduled check-in date. "
            "08:59 is true. 09:00 and 09:10 are false.",
            "Use the lead guest's final intercity leg into the destination city. Ignore local transfers after arrival.\n"
            "    b = false for an intercity coach (bus), a flight, or a car.\n"
            "    b = true for a train, including a high-speed train or a conventional passenger train.",
            "The booking covers at least three consecutive nights.",
            "Compare the local hotel arrival date and time with 22:00 on the scheduled check-in date.\n"
            "    d = false for arrival before that cutoff (e.g., 19:30, 20:40 or 21:59 on the check-in date).\n"
            "    d = true for arrival at or after that cutoff (e.g., 22:00 on the check-in date "
            "or 00:20 the following day for the same booked night).",
            "This is the lead guest's first visit to the destination city.",
            "At least two people are on the trip, including the lead guest.",
        ),
        "Use one positive fact, two or three facts joined by AND or by OR, "
        "X AND (Y OR Z), or X OR (Y AND Z).",
    ),
}

OUTPUT = (
    'Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. '
    'Use the exact text of one allowed label. The only field is label. Omit explanations and Markdown fences.'
)
STRUCTURE = (
    "Each instance has three ordered conditions and a default. Evaluate the conditions in order and use "
    "the first true condition. If all three are false, use the default. The three conditions and the "
    "default map to four different options. Each of the six facts occurs exactly once across the three conditions."
)
FEEDBACK = (
    "Each historical submission concerns one independent observation. Correct feedback confirms the "
    "submitted label for that observation. Incorrect feedback rules out only the submitted label for "
    "that observation. The correct label remains unknown from that feedback alone."
)


def public_replay(record):
    """Expose the recorded actions and feedback, including when reading older replay files."""
    return {**record, "steps": [{key: value for key, value in step.items() if key != "thought"}
                                for step in record["steps"]]}


INPUT_FIELDS = {"MX": "email", "OD": "order", "CO": "path", "HT": "trip"}
SKILL_SCHEMA = "bool_skill_trajectory_v1"
SKILL_SOURCE = ("The following synthetic offline submissions come from this instance. "
                "Each trajectory records the initial observation, the submitted action.label, "
                "and the environment's observation.correct feedback.")


def historical_submission(environment, row, options):
    """Read the public item, submitted label and correctness from a stored demonstration."""
    field = INPUT_FIELDS[environment]
    if "initial_observation" in row and "synthetic" not in row:
        initial = row["initial_observation"]
        correct = skill_outcome(row)
        if field not in initial or list(options) != initial["options"]:
            raise ValueError("Stored trajectory does not match the task or its options.")
        return initial[field], row["steps"][0]["action"]["label"], correct
    if environment == "OD" and "steps" not in row:
        value, submitted, correct = row[field], row["submitted"], row["label_correct"]
    elif environment in ("MX", "OD"):
        step, = row["steps"]
        if (row["synthetic"] is not True or row["is_real_model_rollout"] is not False
                or row["model_calls"] != 0):
            raise ValueError("Expected a synthetic offline replay.")
        value = row["initial_observation"][field]
        submitted = step["action"]["arguments"]["priority" if environment == "MX" else "label"]
        feedback = step["observation"]
        correct = feedback["label_correct"]
        if row["task_success"] is not correct:
            raise ValueError("Historical submission and terminal feedback disagree.")
        if environment == "OD" and (set(feedback) != {"label_correct", "task_success", "terminal"}
                or feedback["task_success"] is not correct or feedback["terminal"] is not True):
            raise ValueError("Expected terminal checkout correctness feedback.")
    else:
        value, submitted = row[field], row["submitted"]
        correct = row["feedback"]["correct"]
    if type(correct) is not bool or submitted not in options:
        raise ValueError("Expected a listed historical submission with Boolean correctness feedback.")
    return value, submitted, correct


def skill_trajectory(environment, row, *, task=None, options=None):
    """Render one history using the public one-shot decision and terminal feedback."""
    field = INPUT_FIELDS[environment]
    if "initial_observation" in row:
        initial = row["initial_observation"]
        task = initial["task"]
        if options is None:
            options = PRIORITIES if environment == "MX" else initial["options"]
    if not isinstance(task, str) or not task or options is None or len(set(options)) != 4:
        raise ValueError("Expected the public task and its four labels.")
    value, submitted, correct = historical_submission(environment, row, options)
    return {"id": row["id"], "initial_observation": {"task": task, field: value, "options": list(options)},
            "steps": [{"action": {"label": submitted}, "observation": {"correct": correct}}]}


def skill_outcome(row):
    step, = row["steps"]
    action, feedback = step["action"], step["observation"]
    initial = row["initial_observation"]
    fields = set(initial) - {"task", "options"}
    if (set(row) != {"id", "initial_observation", "steps"} or set(step) != {"action", "observation"}
            or not isinstance(row["id"], str) or not row["id"]
            or len(fields) != 1 or not fields.issubset(INPUT_FIELDS.values())
            or not isinstance(initial.get("task"), str) or not initial["task"]
            or not isinstance(initial.get("options"), list) or len(initial["options"]) != 4
            or not all(isinstance(v, str) for v in initial["options"]) or len(set(initial["options"])) != 4
            or set(action) != {"label"} or action["label"] not in initial["options"]
            or set(feedback) != {"correct"} or type(feedback["correct"]) is not bool):
        raise ValueError("Invalid one-step Boolean skill trajectory.")
    return feedback["correct"]


def history_evidence(environment, records, options):
    field = INPUT_FIELDS[environment]
    result = []
    for row in records:
        value, submitted, correct = historical_submission(environment, row, options)
        result.append({"id": row["id"], "input": {field: value}, "submitted": submitted, "feedback": {"correct": correct}})
    return result


def twenty_submissions(environment, records, options):
    if isinstance(records, str):
        records = [json.loads(line) for line in records.splitlines() if line.strip()]
    if not records or len(records) != 20 or len({row["id"] for row in records}) != 20:
        raise ValueError("Direct20 requires twenty distinct historical submissions.")
    return history_evidence(environment, records, options)


def history_jsonl(environment, records, options):
    return "\n".join(json.dumps(row, ensure_ascii=False) for row in twenty_submissions(environment, records, options))


def public_structure(environment, *, compact=False):
    _, facts, syntax = TASKS[environment]
    definitions = "\n".join(f"{key} = {fact}" for key, fact in zip("abcdef", facts))
    if environment == "CO":
        definitions = (
            "Path Interpretation Rules\n\nSplit the path on `/`. The last component is the filename.\n\n"
            + definitions
            + "\n\nFor c, d, and e, a matching directory may occur at any depth. "
            "It does not have to be the file's immediate parent.\n"
            "For example, `generated/models/file.py` satisfies both c and e, "
            "while `generated_models/file.py` satisfies neither."
        )
    structure = ("First matching condition wins. Use the default if none matches. The three ordered conditions "
                 "and the default select four distinct options. Use each fact exactly once across the conditions."
                 if compact else STRUCTURE)
    return f"{definitions}\n\n{structure}\nCondition syntax: {syntax}"


def public_rules(environment, *, compact=False):
    return (f"Shared Public Task Structure\n{public_structure(environment, compact=compact)}\n\n"
            f"Feedback Semantics\n{FEEDBACK}")


def policy_text(rules, default):
    lines = [f"{condition} -> {label}" for condition, label in rules]
    return "\n".join([*lines, f"Default -> {default}"])


def condition_text(terms):
    return " OR ".join(" AND ".join(term) for term in terms)


def allowed_labels(options):
    if (not isinstance(options, (list, tuple)) or len(options) != 4
            or not all(isinstance(label, str) and label.strip() for label in options)
            or len(set(options)) != 4):
        raise ValueError("A Boolean decision requires four distinct option strings.")
    return "Allowed labels: " + json.dumps(options, ensure_ascii=False)


def learning_context(environment, *, options=None, compact=False):
    context = (f"Task Definition\n{TASKS[environment][0]}\n\n" + public_rules(environment, compact=compact)
               + "\nThe historical submissions are synthetic offline records from the current instance.")
    if options is not None:
        context += "\n\n" + allowed_labels(options)
    return context


SKILL_OUTPUT = ("Write one concise English Markdown skill for future cases in this instance. "
                "Give instance-specific guidance and unresolved alternatives. Omit the shared task definition, "
                "fact glossary, label catalog and feedback instructions.")


def training_context(environment, rows):
    """Use the same task definition and instance-wide options as single-trace Qwen."""
    options = rows[0]["initial_observation"]["options"]
    if any(row["initial_observation"]["options"] != options for row in rows):
        raise ValueError("The public label options must agree across the instance's histories.")
    return learning_context(environment, options=options)


def induction_messages(environment, rows):
    if len(rows) not in (1, 20):
        raise ValueError("Select one training trajectory or all twenty from the same instance.")
    options = rows[0]["initial_observation"]["options"]
    scope = SINGLE if len(rows) == 1 else POOLED
    system = (training_context(environment, rows)
              + f"\n\nSkill induction\n{scope} Cite supporting trajectory IDs. {SKILL_OUTPUT}")
    body = history_evidence(environment, rows, options)
    return [{"role": "system", "content": system},
            {"role": "user", "content": "\n".join(json.dumps(row, ensure_ascii=False) for row in body)}]


def merge_messages(public_context, parts):
    system = (public_context + "\n\nSkill merge\nCombine the supplied skills into one decision procedure. "
              "Preserve supported conditions, precedence and exceptions. Record conflicts that the sources "
              f"cannot resolve. {SKILL_OUTPUT}")
    sources = "\n\n".join(f"## Source {ident}\n\n{text}" for ident, text in parts)
    return [{"role": "system", "content": system}, {"role": "user", "content": sources}]


def messages(environment, observation, kind="none", reference=None, *, compact=False):
    options = observation["options"]
    system = learning_context(environment, options=options, compact=compact) + "\n\nOutput Contract\n" + OUTPUT
    if kind == "none" and reference in ("", None):
        reference = None
    elif kind == "experiences":
        reference = twenty_submissions(environment, reference, options)
    elif kind not in ("rules", "skill") or not isinstance(reference, str) or not reference.strip():
        raise ValueError("Expected a nonempty rule or skill reference, twenty histories, or no reference.")
    field = INPUT_FIELDS[environment]
    user = {field: observation[field], "reference_context": {"kind": kind, "content": reference}}
    return [{"role": "system", "content": system}, {"role": "user", "content": json.dumps(user, ensure_ascii=False)}]


def parse_label(answer, options):
    """Return the exact option, or None for an invalid submission (including duplicate keys)."""
    if not isinstance(answer, str):
        return None
    try:
        pairs = json.loads(answer, object_pairs_hook=lambda fields: tuple(fields))
    except (ValueError, RecursionError):
        return None
    if not isinstance(pairs, tuple) or len(pairs) != 1:
        return None
    key, value = pairs[0]
    if key == "label" and isinstance(value, str) and value in options:
        return value
    return None
