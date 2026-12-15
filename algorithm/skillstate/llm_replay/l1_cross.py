"""Cross-bucket evidence for blind Boolean prediction and model-reviewed families."""
from collections import Counter, defaultdict

from jsonschema import Draft7Validator

from .. import l1_prompts, transition_evidence
from ..python_replay import l2_refinement as baseline
from .event_family import canonical

VERSION = "l1_bucket_prediction_cross_v2"
VERDICTS = ("counterexample", "no_counterexample", "uncertain")
BOOLEAN_VERSION = "l1_boolean_blind_cross_v1"
BOOLEAN_VERDICTS = ("counterexample", "no_counterexample", "unknown")

REVIEW = l1_prompts.CHECK_CLAIM + """

Use the recorded immediate reward for this concrete action. Check the
pre-action facts, arguments, validity and repeated calls. Keep final task
success separate.

Return counterexample if the record refutes a stated claim. Check universal
claims, sufficient conditions and explicit requirements such as "only if".
Return no_counterexample if the record agrees with the applicable claims
or falls outside their stated scope. A rule saying "if X, reward 1" makes
no claim when X is false. Do not assume its inverse or invent exceptions.
Return uncertain if no contradiction is established and ambiguity or missing
facts prevent a decision.

Return JSON with verdict, claim and reason. Explain the verdict using
concrete facts and the observed reward. Limit claim and reason to 30 words each."""

REWRITE = l1_prompts.REBUILD + """

For each in_bucket example, compare prediction with expected, the recorded
immediate reward for the concrete action.
In cross_feedback, compare each reviewed claim and reason with the state,
action and recorded reward. Compare otherwise similar calls with different
rewards. Check validity, repeated calls and argument bindings before
attributing a zero to the option itself. Separate the immediate reward
from final success. Keep one-sided evidence tentative.
Do not assume a converse, invent exceptions, enumerate cases or use IDs as
conditions. State the applicable conditions and reward in one concise English
paragraph of at most 150 words. Return only a JSON object with skill."""

DEPENDENCY_REVIEW = l1_prompts.CHECK_CLAIM + """

Check one observed call of the same action. Use operation_status from the
immediate receipt. Compare the pre-call inventory, argument bindings and
resources with the stated conditions. Check status and output claims. added and
removed are observed inventory changes. An after_snapshot alone cannot
establish what changed. Missing inventory is unknown.

Return counterexample when a claim is contradicted. Completion without a
claimed necessary input refutes necessity. Failure despite the full claimed
sufficient condition refutes sufficiency. A shared candidate input need not
be necessary. A failure with that input present does not refute necessity.
Distinguish an operation's product from required_output. For submissions
compare the requested product and tool before testing acceptance claims.

Return no_counterexample for agreement or a record clearly outside the
claim's scope. Do not infer the converse. Return uncertain for a summary
without a testable claim or when the available facts cannot settle the check.
Return JSON with verdict, claim and reason. Cite decisive inventory names
and the observed status. Limit claim and reason to 30 words each."""

DEPENDENCY_REWRITE = l1_prompts.REBUILD + """

Compare each in_bucket prediction with expected, the immediate operation
status. Recheck cross_feedback against the observed operation_status and
inventory changes. Check whether each proposed prerequisite is necessary,
sufficient or simply present in the examples.

Contrast inventories immediately before processing_completed and candidate_void.
Look first for otherwise similar calls differing by one input. Name candidate
prerequisites, alternatives, and exact outputs added or removed. Do not require
an item missing before a completion. A missing inventory is unknown. Check
resource limits, work order binding and repeated processing before attributing
a failure. Separate required_output from inputs and products. Compare
publication_accepted with publication_rejected by submission tool and requested
product. Keep local handoffs separate from product acceptance.

Give testable pre-call conditions and exact status names. Preserve uncertainty
about direct dependencies, especially with one outcome or tied explanations.
Never assume the inverse or use identifiers, frequency, reward or later facts
as conditions. Return only JSON with skill, one English paragraph of at most
150 words."""

SCHEMA = baseline.object_schema({
    "verdict": {"type": "string", "enum": list(VERDICTS)},
    "claim": {"type": "string", "minLength": 1},
    "reason": {"type": "string", "minLength": 1},
})
VALIDATOR = Draft7Validator(SCHEMA)


def siblings(tasks, *, family=None):
    """Review all other Boolean buckets in this instance, or match the exact event elsewhere."""
    groups = defaultdict(list)
    for task in tasks:
        key = None if family == "boolean" else canonical(task["event"])
        groups[key].append(task)
    return {task["id"]: [other for other in group if other["id"] != task["id"]]
            for group in groups.values() for task in group}


def validate(value):
    if not VALIDATOR.is_valid(value) or not value["claim"].strip() or not value["reason"].strip():
        raise ValueError("Invalid cross-bucket counterexample review")
    return value


def boolean_coverage(counts):
    total = sum(counts.values())
    return dict(predicted=total - counts["unknown"], total=total)


def outcome(key, expected, receipts, state_cross):
    if receipts is not None:
        return receipts[key]
    return {"next_state" if state_cross else "reward": expected}


def review(context, skill, items, folder, factory, metadata, *, receipts=None, state_cross=False,
           request_pool=None):
    """Expose the observed outcome only to the reviewer, without sibling skills or IDs."""
    counts = Counter(dict.fromkeys(VERDICTS, 0))
    reviews = {}
    instruction = (transition_evidence.REVIEW if state_cross else
                   DEPENDENCY_REVIEW if receipts is not None else REVIEW)

    def check(entry):
        index, (key, (source, query, expected)) = entry
        observed = outcome(key, expected, receipts, state_cross)
        payload = dict(skill=skill, **query, **observed)
        prompt = baseline.messages(context, instruction, payload, compact=True)
        path = folder / "cross" / f"record-{index:04d}"
        reply = baseline.request(factory, path, prompt, SCHEMA, validate,
                                 dict(metadata, phase="l1_cross_review", record_id=key),
                                 retry_truncated=True)
        return key, dict(**reply, **observed, bucket_id=source, source=path.relative_to(folder).as_posix())

    # Keep evidence in source order even when the requests finish out of order.
    ordered_map = request_pool.map if request_pool is not None else map
    for key, result in ordered_map(check, enumerate(items.items(), 1)):
        counts[result["verdict"]] += 1
        reviews[key] = result
    return counts, reviews


def rewrite_payload(draft, items, cross_items, *, receipts=None, state_cross=False, boolean_cross=False):
    own = [dict(**query, prediction=draft["predictions"][key]["prediction"], expected=expected)
           for key, (query, expected) in items.items()]
    if receipts is not None:
        for key, example in zip(items, own, strict=True):
            example.update({k: v for k, v in receipts[key].items() if k != "operation_status"})
    feedback = []
    for key, result in draft.get("cross_reviews", {}).items():
        if result["verdict"] in ("counterexample", "uncertain"):
            _, query, expected = cross_items[key]
            if boolean_cross:
                feedback.append(dict(**query, prediction=result["prediction"], correct=expected,
                                     verdict=result["verdict"]))
                continue
            observed = outcome(key, expected, receipts, state_cross)
            feedback.append(dict(**query, **observed, verdict=result["verdict"],
                                 claim=result["claim"], reason=result["reason"]))
    return dict(skill=draft["skill"], counts=draft["counts"], in_bucket=own,
                cross_counts=draft.get("cross_counts", {}), cross_feedback=feedback)
