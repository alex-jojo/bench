"""Shared model-facing contract for the balanced Boolean classification tasks."""

import json
from pathlib import Path

from .execution_reference import with_reference
from .induction_prompts import induction_system

PROTOCOL = "bool_six_sections_v2"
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
            'Membership status is "Member".',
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
            "The lead guest takes a train on the final intercity leg into the destination. "
            "High-speed and conventional trains count. An intercity coach is a bus, so b is false. "
            "A local metro or taxi transfer after reaching the city does not change b.",
            "The booking covers at least three consecutive nights.",
            "For hotel arrival, use 22:00 on the scheduled check-in date as the cutoff. "
            "On that date, 21:59 is false and 22:00 or later is true. "
            "An arrival at or after midnight for the same booked night is also true, "
            "including 00:20 on the following date.",
            "This is the lead guest's first visit to the destination city.",
            "At least two people are on the trip, including the lead guest.",
        ),
        "Use one positive fact, two or three facts joined by AND or by OR, "
        "X AND (Y OR Z), or X OR (Y AND Z).",
    ),
}

OUTPUT = (
    'Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. '
    'Replace the placeholder with the exact text of one of the four strings in the current observation\'s '
    'options list. The only field is label. Omit explanations and Markdown fences.'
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
REFERENCE_TITLES = {
    "rules": "Apply this instance's rules in the order shown.",
    "experiences": "These 20 independent historical submissions were generated synthetically offline for this "
                   "instance without model rollouts. Feedback reports only whether the submitted label was correct.",
    "skill": "Use this learned skill as evidence about the current instance.",
}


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


def history_jsonl(environment, records, options):
    """Render the compact Direct20 reference independently of the skill extraction format."""
    if isinstance(records, str):
        records = [json.loads(line) for line in records.splitlines() if line.strip()]
    if len(records) != 20 or len({row["id"] for row in records}) != 20:
        raise ValueError("Direct20 requires twenty distinct historical submissions.")
    field = INPUT_FIELDS[environment]
    lines = []
    for row in records:
        value, submitted, correct = historical_submission(environment, row, options)
        record = {"id": row["id"], "input": {field: value}, "submitted": submitted, "feedback": {"correct": correct}}
        lines.append(json.dumps(record, ensure_ascii=False))
    return "\n".join(lines)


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


def induction_messages(environment, rows, *, mail_profile=None):
    if len(rows) not in (1, 20):
        raise ValueError("Select one training trajectory or all twenty from the same instance.")
    single = len(rows) == 1
    profile = (Path(mail_profile) if mail_profile is not None else Path(__file__).resolve().parents[1]
               / "email_classification_env/prompts/mail_mixed_english_v4_trace2skill")
    if environment == "MX":
        public = (profile / "qwen_induction_system.txt").read_text(encoding="utf-8").strip()
    elif environment == "OD":
        from order_checkout_env.public_structure import PUBLIC_STRUCTURE
        public = ("Use the order facts, submitted promotion and recorded feedback to infer this store's policy. "
                  "Preserve the synthetic replay provenance. Distinguish observed facts from inferred conditions. "
                  "Do not assume a generic promotion policy or invent rules for other orders.\n\n" + PUBLIC_STRUCTURE)
    elif environment == "CO":
        from code_review_routing_pilot.episode import PUBLIC_STRUCTURE
        public = ("Infer this repository's CODEOWNERS review-routing policy from the observed paths, submitted "
                  "teams and explicit feedback. Distinguish observations from inferred conditions.\n\n"
                  + PUBLIC_STRUCTURE)
    elif environment == "HT":
        public = ("Infer a hotel selection skill for future trips under this company's policy. Correct feedback "
                  "confirms the hotel for that trip. Incorrect feedback excludes only the submitted hotel "
                  "for that trip. Distinguish observations from inferred travel policy.")
    else:
        raise ValueError(f"Unknown Boolean environment: {environment}")
    if single and environment != "MX":
        scope = ("An observed combination and its correctness feedback do not establish which individual "
                 "fact was decisive. Use only this trajectory.")
    else:
        scope_file = "qwen_single_trace_scope.txt" if single else "qwen_all20_scope.txt"
        scope = (profile / scope_file).read_text(encoding="utf-8").strip()
    public = "\n\n".join((public, scope, SKILL_SOURCE))
    return [{"role": "system", "content": induction_system(public, single=single)},
            {"role": "user", "content": "\n".join(json.dumps(row, ensure_ascii=False) for row in rows)}]


def messages(environment, observation, kind="none", reference=None, *, compact=False):
    options = observation["options"]
    if len(options) != 4 or len(set(options)) != 4 or not all(isinstance(x, str) for x in options):
        raise ValueError("A Boolean decision requires four distinct option strings.")
    task, _, _ = TASKS[environment]
    public = public_structure(environment, compact=compact)
    system = (f"1. Task Definition\n{task}\n\n2. Output Contract\n{OUTPUT}\n\n"
              f"3. Shared Public Task Structure\n{public}\n\n"
              f"4. Feedback Semantics\n{FEEDBACK}")
    if kind == "skill":
        user = json.dumps(with_reference(observation, kind, reference), ensure_ascii=False)
    else:
        if kind == "none":
            if reference not in ("", None):
                raise ValueError("Direct takes no reference.")
            context = "No additional reference is provided."
        else:
            if kind not in REFERENCE_TITLES or not reference:
                raise ValueError("The selected reference kind requires content.")
            if kind == "experiences":
                body = history_jsonl(environment, reference, options)
            elif isinstance(reference, str):
                body = reference
            else:
                body = json.dumps(reference, ensure_ascii=False, indent=2)
            context = REFERENCE_TITLES[kind] + "\n" + body
        user = ("5. Reference Context\n" + context + "\n\n6. Initial Observation\n"
                + json.dumps(observation, ensure_ascii=False, indent=2))
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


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
