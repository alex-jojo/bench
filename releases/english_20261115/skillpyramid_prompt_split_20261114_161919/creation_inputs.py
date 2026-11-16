"""Separate native skill-authoring context from the environment's execution prompt."""
import json
from english_inputs import english_text


PR_CONTEXT = """Supplier applications are assessed under a fixed policy within each organization.
The public profile fields are settlement_region (domestic/overseas), settlement_channel
(direct/platform), data_access (none/anonymous/personal), onsite_service (false/true), and
supplier_tier (standard/premium). Each check's applicability depends on at most two fields.
A through F inspect subject identity, account ownership, direct settlement, platform
authorization, data-processing terms, and onsite personnel qualifications, respectively.
Check names describe material types. Checks are independent, available in any order, and read-only.

Historical evidence is retrospective. Within a training episode, the first successful inspection
of a check for the correct application earns 1 if applicable and 0 if inapplicable, regardless of
the material's quality. Repetitions, invalid calls, wrong-application calls and submission rewards
do not label applicability. An uninspected check is unobserved. The same application can recur
in a fresh episode. Evidence from a failed report is still informative. An observed counterexample
can rule out a proposed applicability condition.

Live inspection returns material facts, finding and evidence_id. Neither a successful call nor a
consistent finding establishes applicability. Material handles are distinct from observed evidence
IDs. Live rewards, required-check count, applicable set and terminal correctness are hidden.
A report includes each applicable check exactly once with findings and evidence observed in this
episode. Additional inspections do not change the applicable set. Defective applicable materials
remain required. The decision is approve if all applicable findings are consistent, and
request_changes otherwise. A submitted report ends the episode. Acceptance acknowledges receipt.
Every call consumes budget, including invalid calls and submission."""


PUZZLE_CONTEXT = """Buttons with the same glyph share a fixed, unknown update rule within
the instance. One specified click updates the board once. Changed cells do not trigger additional
clicks. Board strings list every cell in A–I order, left to right and top to bottom. Each question
has an independent starting board and asks for the full next board. There is no goal board."""


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def make_creation_inputs(driver, adapter, item, question, baseline_input):
    """Build from the frozen public observation; leave the execution messages untouched."""
    if driver.task_inputs(adapter, item, question) != baseline_input:
        raise ValueError(f"Frozen public input changed for {item['key']}/{question['id']}")

    environment = item["environment"]
    observation = json.loads(baseline_input["initial_observation"])
    actions = json.loads(baseline_input["action_space"])
    if environment == "pr01_suite":
        if observation["tools"] != actions:
            raise ValueError("PR observation and public action schema disagree")
        observation = observation["initial_observation"]
        # Both the imperative request and the turn-format protocol are for the
        # answering agent. Their task goal and domain constraints are expressed below.
        observation.pop("protocol")
        observation.pop("request")
        context = PR_CONTEXT
    elif environment == "workflow_dependency":
        if observation.pop("tools") != actions:
            raise ValueError("Workflow observation and public action schema disagree")
        # The benchmark keeps execution instructions before this boundary; the
        # complete public domain and scoring contract follows it.
        _, separator, context = baseline_input["context"].partition("\nContract:\n")
        if not separator:
            raise ValueError("Frozen Workflow public contract is missing")
    elif environment == "puzzle":
        context = PUZZLE_CONTEXT
    else:
        raise ValueError(f"Unsupported creation environment: {environment}")

    return {key: english_text(value) for key, value in {
        "query": baseline_input["query"], "context": context.strip(),
        "initial_observation": compact(observation), "action_space": baseline_input["action_space"],
    }.items()}
