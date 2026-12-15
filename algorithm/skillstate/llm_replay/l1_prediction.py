"""Score blind predictions, including other buckets for Boolean classification."""
from collections import Counter
from functools import partial

from jsonschema import Draft7Validator

from .. import boolean_evidence, l1_prompts, transition_evidence
from ..python_replay import l2_refinement as baseline
from ..python_replay.bucket_skills import SKILL_FORMAT, dump
from ..python_replay import dependency_evidence
from . import l1_cross

VERSION = "l1_bucket_prediction_v1"

PREDICT = l1_prompts.BLIND + """

Check the supplied action and arguments against the pre-action facts.
An attempted action, a case ID or a familiar task cannot establish its result.
Use the following output format only when the skill determines the answer."""

REWRITE = """Rebuild a testable rule for the requested target. Use expected
in each error as the observation. Check where the old prediction failed
or lacked support. Compare pre-action facts across the available records
and test the proposed condition against each observed result. Discard
unsupported claims. Do not invent missing examples or hidden exceptions.
For reward, check validity, arguments and repeated calls before interpreting
zero. A rejected label rules out only that submission. Keep one-sided
evidence tentative and leave the converse open. Give the action, condition
and predicted result without IDs or example lists. Return only a JSON object
with skill, one short English paragraph of at most 150 words."""

# The wire format depends on the task, never on the recorded result or its length.
PROFILES = {
    "dependency": ("operation_status",
                   """Predict the immediate operation.status only if the rule specifies it.
For processing choose processing_completed or candidate_void. For product
submission choose publication_accepted or publication_rejected. Check the
current available_outputs, resources, tool, arguments and requested target.
The starting stock describes only the opening. A missing inventory is unknown.
Do not use required_output as proof of an input or infer acceptance from
processing. A list of candidate prerequisites alone cannot establish
success or failure. Return null if the status is undetermined.""",
                   {"type": "string", "enum": list(dependency_evidence.STATUSES)}),
    "multi_select": ("reward", """Predict the immediate reward as integer 0 or 1.
Check the concrete arguments, validity and prior calls. An absent condition
or a recommendation alone does not imply reward 0. Return null if the
skill leaves the immediate reward open.""",
                     {"type": "integer", "enum": [0, 1]}),
    "boolean": ("correct", "Predict whether the submitted label is correct as true or false.",
                {"type": "boolean"}),
    "P": ("colors", "Predict the entire color bit string immediately after the click.",
          {"type": "string", "pattern": "^[01]+$"}),
    "TK": ("levels", "Predict all absolute integer levels after the action in tank order.",
           {"type": "array", "items": {"type": "integer"}}),
    "Q": ("queue", "Predict the full ordered list of card IDs after the action.",
          {"type": "array", "items": {"type": "string"}}),
    "R": ("tracks", """List every track present after the press exactly once.
Use [] only for a known empty map.""",
          {"type": "array", "items": {"type": "string"}}),
}


def profile(family, instance):
    key = instance[:-2] if family == "state_prediction" else family
    if family not in ("multi_select", "boolean", "state_prediction", "dependency") or key not in PROFILES:
        raise ValueError(f"No L1 prediction target for {family}/{instance}")
    return PROFILES[key]


def observed(member, target):
    if target == "operation_status":
        return dependency_evidence.operation_status(member)
    if target == "reward":
        return member["feedback"]["reward"]
    if target == "correct":
        return member["feedback"]["terminal.feedback"]["correct"]
    return member["after_state"]["colors" if target == "colors" else "value"]


def matches(target, prediction, expected):
    if target == "tracks":
        # The rail grader treats BA and AB as one edge and rejects duplicates.
        edges = ["".join(sorted(edge)) for edge in prediction]
        return len(edges) == len(set(edges)) and sorted(edges) == sorted(expected)
    return prediction == expected


def examples(bucket, target, value_schema, *, state_cross=False, boolean_cross=False):
    """Separate observed targets from the pre-action input used for blind prediction."""
    validator = Draft7Validator(value_schema)
    items = {}
    for row in bucket["evidence"]:
        key = f"{row['case']}/{row['action_id']}"
        if key in items:
            raise ValueError(f"Duplicate L1 record ID {key}")
        condition = row["condition"]
        state = {k: condition[k] for k in ("opening", "state", "previous_observations", "inspection_evidence")
                 if k in condition}
        action = row.get("event", bucket["event"])
        expected = observed(row, target)
        if not validator.is_valid(expected):
            raise ValueError(f"Invalid recorded {target} for {key}")
        if boolean_cross:
            query = dict(input=boolean_evidence.observation(row), submitted=action["submitted"])
        elif state_cross:
            field = "colors" if target == "colors" else "value"
            query = dict(before=condition["state"][field], action=transition_evidence.action_name(action))
        elif target == "operation_status":
            query = dependency_evidence.prediction_input(row, action)
        else:
            query = dict(state=state, action=action)
        items[key] = (query, expected)
    if not items:
        raise ValueError("Cannot verify an empty L1 bucket")
    return items


def draft_rank(draft):
    cross = draft.get("cross_counts", {})
    return (draft["counts"]["consistent"], -cross.get("counterexample", 0),
            -cross.get("unknown", cross.get("uncertain", 0)))


def predict_card(context, instance, bucket, skill, folder, factory, rewrites, target_profile, *,
                 siblings=None, request_pool=None):
    target, instruction, value_schema = target_profile
    state_cross = siblings is not None and target in ("colors", "levels", "queue", "tracks")
    boolean_cross = siblings is not None and target == "correct"
    messages = boolean_evidence.messages if boolean_cross else partial(baseline.messages, compact=True)
    prediction_prompt = boolean_evidence.PREDICT if boolean_cross else PREDICT + "\n" + instruction
    collect = partial(examples, target=target, value_schema=value_schema,
                      state_cross=state_cross, boolean_cross=boolean_cross)
    items = collect(bucket)
    cross_items = {}
    for other in siblings or ():
        for key, (query, expected) in collect(other).items():
            if key in items or key in cross_items:
                raise ValueError(f"Duplicate cross-bucket record ID {key}")
            cross_items[key] = (other["id"], query, expected)
    receipts = None
    if target == "operation_status":
        receipts = {f"{m['case']}/{m['action_id']}": dependency_evidence.receipt(m)
                    for task in [bucket, *(siblings or ())] for m in task["evidence"]}
    schema = baseline.object_schema({"prediction": {"anyOf": [value_schema, {"type": "null"}]}})
    validator = Draft7Validator(schema)
    metadata = dict(endpoint="extraction", instance=instance, bucket=bucket["id"])

    def validate(value):
        if not validator.is_valid(value):
            raise ValueError(f"Invalid prediction response for {target}")
        return value

    def revision(value):
        if (not isinstance(value, dict) or set(value) != {"skill"} or not isinstance(value["skill"], str)
                or not value["skill"].strip()):
            raise ValueError("Expected a nonempty L1 skill")
        return value

    ordered_map = request_pool.map if request_pool is not None else map
    rounds = []
    for n in range(rewrites + 1):
        current = folder / f"round-{n}"
        predictions = {}
        errors = {}
        counts = Counter(consistent=0, contradicted=0, unknown=0)

        def predict(entry, *, cross=False):
            index, (key, (query, expected)) = entry
            prompt = messages(context, prediction_prompt, dict(skill=skill, **query))
            path = current / ("cross" if cross else "predict") / f"record-{index:04d}"
            phase = "l1_cross_predict" if cross else "l1_predict"
            reply = baseline.request(factory, path, prompt, schema, validate,
                                     dict(metadata, phase=phase, round=n, record_id=key),
                                     retry_truncated=True)
            return key, query, expected, path, reply["prediction"]

        for key, query, expected, path, prediction in ordered_map(predict, enumerate(items.items(), 1)):
            label = ("unknown" if prediction is None else
                     "consistent" if matches(target, prediction, expected) else "contradicted")
            counts[label] += 1
            predictions[key] = dict(prediction=prediction, expected=expected, verdict=label,
                                    source=path.relative_to(folder).as_posix())
            if label != "consistent":
                errors[key] = dict(**query, prediction=prediction, expected=expected)

        draft = dict(skill=skill, predictions=predictions, counts=counts, passed=not errors)
        if boolean_cross:
            cross_counts = Counter(dict.fromkeys(l1_cross.BOOLEAN_VERDICTS, 0))
            cross_reviews = {}
            other_items = ((key, (query, expected)) for key, (_, query, expected) in cross_items.items())
            for key, query, expected, path, prediction in ordered_map(
                    partial(predict, cross=True), enumerate(other_items, 1)):
                verdict = ("unknown" if prediction is None else
                           "no_counterexample" if matches(target, prediction, expected) else "counterexample")
                cross_counts[verdict] += 1
                cross_reviews[key] = dict(prediction=prediction, submitted=query["submitted"], correct=expected,
                                          verdict=verdict, bucket_id=cross_items[key][0],
                                          source=path.relative_to(current).as_posix())
            draft.update(cross_counts=cross_counts, cross_reviews=cross_reviews,
                         cross_coverage=l1_cross.boolean_coverage(cross_counts),
                         passed=not (errors or cross_counts["counterexample"]))
        elif siblings is not None:
            cross_counts, cross_reviews = l1_cross.review(
                context, skill, cross_items, current, factory, dict(metadata, round=n),
                receipts=receipts, state_cross=state_cross, request_pool=request_pool)
            draft.update(cross_counts=cross_counts, cross_reviews=cross_reviews,
                         passed=not (errors or cross_counts["counterexample"] or cross_counts["uncertain"]))
        rounds.append(draft)
        dump(current / "scores.json", dict(target=target, **draft))
        if draft["passed"] or n == rewrites:
            break
        update = current / "rewrite"
        if (update / "truncated.json").exists():
            draft["rewrite_error"] = "output_limit"
            break
        if state_cross or boolean_cross or cross_items or receipts is not None:
            rewrite = (boolean_evidence.REWRITE if boolean_cross else
                       transition_evidence.REWRITE if state_cross else
                       l1_cross.DEPENDENCY_REWRITE if receipts is not None else l1_cross.REWRITE)
            payload = l1_cross.rewrite_payload(draft, items, cross_items, receipts=receipts,
                                               state_cross=state_cross, boolean_cross=boolean_cross)
        else:
            rewrite = "Task for the revised skill\n" + instruction + "\n" + REWRITE
            payload = dict(skill=skill, target=target, counts=counts, errors=errors)
        try:
            prompt = messages(context, rewrite, payload)
            revise = partial(baseline.request, factory, update, prompt,
                             None if boolean_cross else SKILL_FORMAT["json_schema"]["schema"],
                             boolean_evidence.skill_text if boolean_cross else revision,
                             dict(metadata, phase="l1_predict_rewrite", round=n), retry_truncated=True)
            result = request_pool.submit(revise).result() if request_pool is not None else revise()
        except baseline.TruncatedResponse:
            # The previous predictions are still valid. Never score a partial skill.
            draft["rewrite_error"] = "output_limit"
            dump(update / "truncated.json", {"reason": "output_limit"})
            break
        skill = result if boolean_cross else result["skill"]

    # A strict pass always ranks first. Equal ranks retain the earliest draft.
    selected = max(range(len(rounds)), key=lambda i: draft_rank(rounds[i]))
    report = dict(bucket_id=bucket["id"], target=target, members=len(items), selected_round=selected,
                  passed=rounds[selected]["passed"], rounds=rounds)
    if siblings is not None:
        report.update(cross_members=len(cross_items), sibling_buckets=[b["id"] for b in siblings])
    dump(folder / "report.json", report)
    return report
