"""Refine an L2 policy against recorded training steps, retaining the best candidate."""
import hashlib
import json
from jsonschema import Draft7Validator
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

from .bucket_skills import dump, l1_reuse_plan
from .effect_buckets import action_section, case_outcomes, outcome_instruction
from . import channel_replay
from .task_effects import DELTA_INSTRUCTION, PUBLIC_SCHEMAS, SEMANTIC_SCHEMA, SEMANTIC_SCHEMAS
from .l1_support import encode

PROPOSE = """Propose one coherent operational skill for this environment from the recorded
states and bucket effects. Each rule must describe its applicability and
the concrete action or predicted result. Use stable rule IDs and cite supporting
bucket IDs. Resolve competing decisions in one explicit order where evidence
supports an order. Incorrect feedback only excludes the submitted label for that
case. Common conditions and absence of counterexamples do not establish necessity
or sufficiency. Preserve undecided cases. Read observations, processing changes
and terminal feedback have distinct meanings. Generalize only as far as the
records support. Return JSON with rules and unresolved (strings). Give each rule an id, an event,
a pre-action condition in "when", a "result", supporting_buckets, contrast_buckets, and overrides
(rule IDs, or []). Use {"fixed": <effect object>} for a constant prediction,
including positive and negative feedback. For a state-dependent prediction use
{"derive": "<exact procedure to compute the effect from the pre-action state>"}.
Array order has no precedence. Do not use record identifiers as predicates.
These fields are the operational policy that will be published and verified.
If a concrete combination of pre-action conditions has no recorded example,
describe it in unresolved as "Untested condition: <event, conditions, and open
question>". Reserve this prefix for a specific gap outside replay coverage."""

REPLAY = """Check each supplied rule independently against this single
pre-action condition. Bind wildcard arguments to the concrete recorded event
using the public task context. For a label decision, only the pre-action input
is supplied. For EACH rule ID, decide whether its "when" condition
holds: yes, no, or unknown if the available facts do not decide it. Give a short
reason identifying the relevant facts or the missing information. Do not choose
a winning rule or suppress a match because another rule seems more specific.
For a rule with "derive", return its predicted effect only if the rule applies
and the stated procedure determines the exact effect; otherwise return null.
For constant rules the recorder already holds the prediction. Do not guess
feedback from the event, use other rules to fill gaps, or repair a rule.
For position_diff use 1-based positions and exact from/to values. For set_diff
list additions and removals. Return an object keyed by every supplied rule ID."""

REFLECT = """Revise the candidate using verification failures and the attached
original public trajectories and all L1 cards. Read the per-rule assessments,
their individual predictions, and the recorded effect. Distinguish disagreement
between applicable rules from a prediction contradicted by the record. Narrow, split, prioritize
or withdraw rules to address counterexamples. Unknown means the policy made no
testable prediction. Improve coverage only with evidence. Use information
available before an action to state its conditions. Keep useful rules and stable
IDs, cite supporting buckets, and integrate revisions into one coherent policy.
All records will be verified again. Omitted failure details remain unresolved
until checked. Preserve justified scopes and pre-action conditions. Array order has no precedence.

Rebuild unresolved after revising the rules. Use the full verification_by_event
summary, including events with no matching rule or deferred failure details.
Remove a previous item when the rules cover its recorded scope without conflict
and there is no specific evidence gap. For each remaining or newly discovered
gap, identify the exact event, what the rule cannot predict, and the supporting
bucket or counterexample. For a concrete condition outside replay coverage,
use "Untested condition: <event, conditions, and open question>". Reconsider
each such claim against the current evidence. Avoid bare names of outputs, glyphs, and rules.
A new rule remains a hypothesis until the next replay. Return the same policy schema."""

REFLECT += """\n\nInspect support_regressions first. Each entry identifies an earlier supporting
rule and records the current policy no longer explains. Compare the previous
and current rule, its arguments and negations, and those original records.
Restore or narrow the rule if justified. Preserve improvements on other
records. A rule replaced by another one that still explains the record is
not a coverage regression."""

REFLECT += """\n\nUse rule_evidence from the preceding verification. Preserve the exact "when"
of a supported rule with no counterexample or unresolved competing prediction.
Never add an AND clause merely to account for unknown records. Address those
records with a separate evidence-backed branch or leave them unresolved.
Before narrowing any supported rule, identify a specific failing record for
that rule and how the change addresses it."""

SCOPE_INSTRUCTIONS = """Use a concrete event for a specific action. For a shared
transition use "*" in an argument, retain the operation name, and put the
argument's relevant properties in "when". Reference the actual argument in
"derive" and compute its effect from the public context and current state.
For single-label classification use event {"submitted":"*"} and result
{"choose":"<label>"}: decide solely from the input. Use this decision format
consistently throughout a classification policy. Cite direct evidence in supporting_buckets; for a choice
include a correct submission of that label. Put comparison evidence, including
rejected alternative labels, in contrast_buckets. Failure of one label alone
cannot establish a different correct label. Explicit overrides may order
competing choices or overlapping action scopes when supported by evidence."""

LEGACY_INVENTORY = """\nUse typed field comparisons or collection membership when they express the
observed condition. For inventory use initial_available_outputs at opening
or the latest previously_observed_outputs. Use required_output for the task
target. Missing inventory is unknown. Avoid matching complete sentences from
starting_stock or task descriptions when an equivalent structured fact exists."""

PROPOSE += "\n\n" + SCOPE_INSTRUCTIONS + LEGACY_INVENTORY
REFLECT += "\n\n" + SCOPE_INSTRUCTIONS + LEGACY_INVENTORY


def object_schema(properties):
    return {"type": "object", "properties": properties, "required": list(properties),
            "additionalProperties": False}


def effect_is_testable(effect):
    if channel_replay.public_effect(effect):
        return bool(effect.get("feedback") or effect.get("observations") or effect.get("state", {}).get("compared")
                    or effect.get("state", {}).get("kind") in channel_replay.TRANSFORMS)
    known = {"feedback", "position_diff", "set_diff", "read_observation", "state_snapshot", "terminal_feedback"}
    return bool(effect) and all(v["kind"] in known for v in effect.values())


def distinct(values):
    return list({encode(v): v for v in values}.values())


def policy_schema(cards):
    text = {"type": "string"}
    events = distinct(card["event"] for card in cards)
    shapes = distinct(prediction_schema(c["effect"]) for c in cards if effect_is_testable(c["effect"]))
    results = [object_schema({"derive": text})]
    if shapes:
        results.append(object_schema({"fixed": {"anyOf": shapes}}))
    rule = object_schema({
        "id": text, "when": text,
        "event": {"anyOf": [object_schema({k: {"enum": [v]} for k, v in e.items()}) for e in events]},
        "result": {"anyOf": results}, "overrides": {"type": "array", "items": text},
        "bucket_ids": {"type": "array", "items": {"type": "string", "enum": [c["bucket_id"] for c in cards]},
                       "minItems": 1}})
    return object_schema({"rules": {"type": "array", "items": rule},
                          "unresolved": {"type": "array", "items": text}})


def scoped_policy_schema(cards, *, scope_keys=("name", "tool")):
    schema = policy_schema(cards)
    variants = []
    scopes = []
    for event in distinct(c["event"] for c in cards):
        if set(event) == {"submitted"}:
            scopes.append({"submitted": "*"})
            continue
        scopes.append(event)
        if any(key in event for key in scope_keys):
            scopes.append({k: v if k in scope_keys else "*" for k, v in event.items()})
    for scope in distinct(scopes):
        matching = [c for c in cards if matches(scope, c["event"])]
        props = policy_schema(matching)["properties"]["rules"]["items"]["properties"]
        props["event"] = object_schema({k: {"enum": [v]} for k, v in scope.items()})
        props["supporting_buckets"] = props.pop("bucket_ids")
        props["contrast_buckets"] = {"type": "array", "items": {"type": "string",
                                    "enum": [c["bucket_id"] for c in cards]}}
        if scope == {"submitted": "*"}:
            labels = distinct(c["event"]["submitted"] for c in matching if correct_submission(c))
            for label in labels:
                evidence = [c["bucket_id"] for c in matching if
                            c["event"]["submitted"] == label and correct_submission(c)]
                variants.append(object_schema({**props,
                    "result": object_schema({"choose": {"enum": [label]}}),
                    "supporting_buckets": {"type": "array", "minItems": 1,
                                           "items": {"type": "string", "enum": evidence}}}))
            continue
        variants.append(object_schema(props))
    if variants:
        schema["properties"]["rules"]["items"] = {"anyOf": variants}
    else:
        schema["properties"]["rules"]["maxItems"] = 0
    return schema


def matches(scope, event):
    return scope.keys() == event.keys() and all(scope[k] == "*" or scope[k] == v for k, v in event.items())


def overlap(left, right):
    return left.keys() == right.keys() and all(left[k] == right[k] or "*" in (left[k], right[k]) for k in left)


def correct_submission(card):
    feedback = card["effect"].get("feedback", {}).get("value", {}).get("terminal.feedback", {})
    if isinstance(feedback, dict) and feedback.get("correct") is True:
        return True
    field = card["effect"].get("correct", {})
    return field.get("kind") == "feedback" and field.get("value") is True


def supporting(rule):
    return rule.get("supporting_buckets", rule.get("bucket_ids", []))


class RuleFieldError(ValueError):
    def __init__(self, message, fields):
        super().__init__(message)
        self.fields = fields


def compatible_override_ids(rule, by_id):
    return [rid for rid, other in by_id.items()
            if rid != rule["id"] and overlap(rule["event"], other["event"])]


def override_closure(rules):
    by_id = {r["id"]: r for r in rules}
    closure = {}

    def visit(rule_id, path):
        if rule_id in path:
            cycle = (*path[path.index(rule_id):], rule_id)
            raise RuleFieldError(f"Cyclic rule priority: {' -> '.join(cycle)}. Revise the overrides in this cycle "
                                 "using the evidence. An empty overrides list is allowed.",
                                 {rid: ("overrides",) for rid in cycle})
        if rule_id not in closure:
            rule = by_id[rule_id]
            lower = set(rule["overrides"])
            for other in rule["overrides"]:
                if other not in by_id or not overlap(rule["event"], by_id[other]["event"]):
                    targets = compatible_override_ids(rule, by_id)
                    cause = "absent from this candidate" if other not in by_id else "for an incompatible event"
                    raise RuleFieldError(f"Rule {rule_id} cannot override {other} ({cause}). "
                                     f"Other rule IDs with compatible events: {encode(targets)}. "
                                     "Only cite a lower-priority rule for the same event when supported by evidence, or use [].",
                                     {rule_id: ("overrides",)})
                lower.update(visit(other, (*path, rule_id)))
            closure[rule_id] = lower
        return closure[rule_id]

    for rule_id in by_id:
        visit(rule_id, ())
    return closure


def validate_policy(value, cards):
    ids = set()
    by_bucket = {c["bucket_id"]: c for c in cards}
    for rule in value["rules"]:
        if not rule["id"].strip() or not rule["when"].strip():
            raise ValueError("Empty rule")
        if rule["id"] in ids:
            raise ValueError("Duplicate rule IDs")
        ids.add(rule["id"])
        if set(rule["event"]) == {"submitted"} and (
                rule["event"] != {"submitted": "*"} or set(rule["result"]) != {"choose"}):
            raise ValueError('Label decisions require event {"submitted":"*"} and result {"choose": label}')
        for field in ("supporting_buckets", "contrast_buckets", "bucket_ids"):
            if field in rule:
                if not isinstance(rule[field], list) or not all(isinstance(i, str) for i in rule[field]):
                    raise ValueError(f"{field} must be a list of bucket IDs")
                rule[field] = list(dict.fromkeys(rule[field]))
        direct = supporting(rule)
        contrast = set(rule.get("contrast_buckets", []))
        issues = []
        if not direct:
            issues.append("supporting_buckets is empty")
        for field, cited_ids in (("supporting_buckets", set(direct)), ("contrast_buckets", contrast)):
            unknown = sorted(cited_ids - by_bucket.keys())
            if unknown:
                issues.append(f"{field} cites unknown IDs {encode(unknown)}")
        shared = sorted(contrast.intersection(direct))
        if shared:
            issues.append(f"both supporting_buckets and contrast_buckets cite {encode(shared)}")
        if issues:
            eligible = [c['bucket_id'] for c in cards if matches(rule['event'], c['event'])]
            raise RuleFieldError(f"Invalid supporting buckets for rule {rule['id']}: {'. '.join(issues)}. "
                                 f"Buckets matching its event: {encode(eligible)}. Keep the citation lists disjoint.",
                                 {rule["id"]: ("supporting_buckets", "contrast_buckets")})
        cited = [by_bucket[i] for i in direct if matches(rule["event"], by_bucket[i]["event"])]
        if not cited or ("supporting_buckets" in rule and len(cited) != len(direct)):
            eligible = [c["bucket_id"] for c in cards if matches(rule["event"], c["event"])]
            raise RuleFieldError(f"Rule {rule['id']} must cite evidence for its exact event "
                                 f"{encode(rule['event'])}. Eligible buckets: {eligible}.",
                                 {rule["id"]: ("supporting_buckets",)})
        result = rule["result"]
        if rule["event"] == {"submitted": "*"}:
            if set(result) != {"choose"} or not all(correct_submission(c) and
                    c["event"]["submitted"] == result["choose"] for c in cited):
                raise ValueError("Use only correct submissions of the chosen label as supporting buckets; "
                                 "place comparison evidence in contrast_buckets")
        elif set(result) == {"fixed"}:
            if any(channel_replay.public_effect(c["effect"]) for c in cited):
                channel_replay.check_prediction(result["fixed"])
            shape = prediction_schema(result["fixed"])
            if not any(matches(rule["event"], c["event"]) and effect_is_testable(c["effect"])
                       and prediction_schema(c["effect"]) == shape for c in cards):
                raise ValueError("Invalid fixed effect format for this event")
            normalized(result["fixed"])
        elif set(result) != {"derive"} or not result["derive"].strip():
            raise ValueError("Expected a fixed effect or a state-dependent effect procedure")
    if any("choose" in r["result"] for r in value["rules"]) and any(
            "choose" not in r["result"] for r in value["rules"]):
        raise ValueError("Use a consistent label decision format across this policy")
    override_closure(value["rules"])
    return value


def scope_candidate_priorities(value):
    """Keep unverifiable cross-event preferences as unresolved observations."""
    events = {r["id"]: r["event"] for r in value["rules"]}
    rules = []
    unresolved = list(value["unresolved"])
    for rule in value["rules"]:
        local = []
        for other in rule["overrides"]:
            if other in events and not overlap(events[other], rule["event"]):
                note = (f"Priority of {rule['id']} over {other} across different recorded "
                        "events is unverified.")
                if note not in unresolved:
                    unresolved.append(note)
            else:
                local.append(other)
        rules.append({**rule, "overrides": local})
    return {**value, "rules": rules, "unresolved": unresolved}


def messages(context, instruction, payload, *, compact=False):
    separators = (",", ":") if compact else None
    return [{"role": "system", "content": "Use the public task context to interpret evidence.\n\n" + context},
            {"role": "user", "content": instruction + "\n\n" +
             json.dumps(payload, ensure_ascii=False, separators=separators)}]


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate response key {key!r}")
        obj[key] = value
    return obj


class InvalidCandidate(ValueError):
    """Candidate generation completed but all final validation attempts failed."""


def candidate_retry_prompt(prompt, error, rejected_text, cards, model):
    """Present validation evidence for one attempt, preserving the original training evidence."""
    try:
        rejected = json.loads(rejected_text, object_pairs_hook=unique_keys, parse_constant=invalid_constant)
    except ValueError:
        rejected = None
    rule_ids = []
    if isinstance(rejected, dict) and isinstance(rejected.get("rules"), list):
        rule_ids = [r["id"] for r in rejected["rules"] if isinstance(r, dict) and isinstance(r.get("id"), str)]
    feedback = ("\n\nCorrect the previous validation error and return the complete JSON object. " + error +
                "\nRule IDs in the rejected candidate: " + encode(rule_ids) +
                "\nBucket IDs in the supplied evidence: " + encode([c["bucket_id"] for c in cards]))
    def append(text):
        return [*prompt[:-1], {**prompt[-1], "content": prompt[-1]["content"] + text}]

    if rejected is not None:
        full = append(feedback + "\nRejected candidate (data):\n" + encode(rejected))
        reserve = min(4096, model.settings.extraction_tokens)
        if model.counter(full) + reserve <= model.settings.context_window:
            return full
    return append(feedback)


class TruncatedResponse(ValueError):
    """A structured response was cut off before it could be scored."""


def request(factory, folder, prompt, schema, validate, metadata, *, candidate_cards=None, replay_wire_schema=None,
            candidate_edit=None, field_repair=None, recover_validation=None, retry_truncated=False):
    """A None schema requests the original completion text without JSON decoding or repair."""
    folder.mkdir(parents=True, exist_ok=True)
    replay = metadata.get("phase") == "verification"
    wire, assemble = candidate_edit or (schema, None)
    response_format = {"type": "json_schema", "json_schema": {"name": "result", "schema": wire}}
    if schema is None:
        if replay or candidate_cards is not None or candidate_edit or field_repair or recover_validation:
            raise ValueError("Structured edits and replay require a response schema")
        response_format = None
    elif replay:
        if replay_wire_schema is None:
            response_format = {"type": "json_object"}
        else:
            response_format = {"type": "json_schema", "json_schema": {
                "name": "replay_judgment", "schema": replay_wire_schema}}
        validator = Draft7Validator(schema)
        prompt = [*prompt[:-1], {**prompt[-1], "content":
                  "Return one JSON object conforming to this response schema:\n" + encode(schema) +
                  "\n\n" + prompt[-1]["content"]}]

    def checked(value):
        if replay:
            error = next(validator.iter_errors(value), None)
            if error is not None:
                raise ValueError(f"Response schema mismatch at {list(error.absolute_path)}: {error.message}")
        return validate(value)

    def signature_for(fmt):
        inputs = [prompt, fmt]
        if candidate_edit:
            inputs.append(candidate_edit[0])
        return hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()

    signature = signature_for(schema)
    saved = folder / "result.json"
    if saved.exists():
        cached = json.loads(saved.read_bytes())
        if cached["input_sha256"] != signature and not (
                candidate_cards and cached["input_sha256"] == signature_for(policy_schema(candidate_cards))):
            raise ValueError("Request changed in existing output")
        value = checked(cached["value"])
        if hasattr(factory, "cache_hit"):
            factory.cache_hit(metadata["phase"])
        return value
    feedback = None
    rejected_text = ""
    active_prompt = prompt
    for retry in range(3):
        attempt = folder / f"attempt-{1 + len(list(folder.glob('attempt-*')))}"
        attempt.mkdir()
        model = factory(attempt)
        try:
            attempt_prompt = active_prompt
            if feedback and candidate_cards is not None and assemble is None:
                attempt_prompt = candidate_retry_prompt(prompt, feedback, rejected_text, candidate_cards, model)
            elif feedback:
                attempt_prompt = [*active_prompt[:-1], {**active_prompt[-1], "content": active_prompt[-1]["content"] +
                                  "\n\nCorrect the previous validation error and return the complete JSON object. " + feedback}]
            generation = model.generate(attempt_prompt, model.settings.extraction_tokens, metadata,
                                        response_format=response_format)
            if retry_truncated and getattr(generation, "finish", None) == "length":
                if schema is None:
                    raise TruncatedResponse("The skill reached its token limit.")
                feedback = "The output reached its token limit. Shorten the answer and close the JSON immediately."
                raise TruncatedResponse(feedback)
            if replay and getattr(generation, "finish", None) == "length":
                # Direct verdicts keep their schema on every retry.
                if replay_wire_schema is None:
                    response_format = None
                feedback = ("The previous response reached its output limit. Write compact JSON, "
                            "keep each reason brief, and close the object immediately.")
            raw = generation.skill()
            try:
                value = raw if schema is None else json.loads(
                    raw, object_pairs_hook=unique_keys, parse_constant=invalid_constant)
                if assemble is not None:
                    error = next(Draft7Validator(wire).iter_errors(value), None)
                    if error:
                        raise ValueError(f"Invalid scoped edit at {list(error.path)}: {error.message}")
                    value = assemble(value)
                value = checked(value)
            except ValueError as exc:
                if replay or candidate_cards:
                    feedback = str(exc)
                    if candidate_cards and retry == 2:
                        raise InvalidCandidate(feedback) from exc
                    if candidate_cards:
                        rejected_text = raw
                    if field_repair and isinstance(exc, RuleFieldError):
                        active_prompt, wire, assemble = field_repair(value, exc)
                        response_format = {"type": "json_schema", "json_schema": {"name": "result", "schema": wire}}
                        feedback = None
                if retry != 2 or recover_validation is None:
                    raise
                value = checked(recover_validation(exc))
                dump(attempt / "error.json", {"error": repr(exc), "resolution": "unverified_evidence"})
            dump(saved, {"input_sha256": signature, "value": value})
            return value
        except Exception as exc:
            dump(attempt / "error.json", {"error": repr(exc)})
            if retry == 2:
                raise


def invalid_constant(token):
    raise ValueError(f"Invalid JSON number: {token}")


def prediction_schema(value, field=""):
    """Expose representation types, without exposing feedback values or array lengths."""
    if not field and channel_replay.public_effect(value):
        return channel_replay.effect_schema(value.get("state", {}).get("kind"))
    if field == "kind":
        return {"type": "string", "enum": [value]}
    if isinstance(value, dict):
        return object_schema({k: prediction_schema(v, k) for k, v in value.items()})
    if isinstance(value, list):
        item = {"type": "string"}
        if field == "changes":
            item = object_schema({"position_1based": {"type": "integer", "minimum": 1},
                                  "from": {"type": "string"}, "to": {"type": "string"}})
        return {"type": "array", "items": item}
    if isinstance(value, bool):
        return {"type": "boolean"}
    if isinstance(value, (int, float)):
        return {"type": "number"}
    if value is None:
        return {"type": "null"}
    return {"type": "string"}


def normalized(effect):
    result = json.loads(json.dumps(effect))
    for field in result.values():
        if field.get("kind") == "feedback" and type(field.get("value")) is float and field["value"].is_integer():
            field["value"] = int(field["value"])
        if field.get("kind") == "set_diff":
            for key in ("added", "removed"):
                field[key] = sorted(set(field[key]))
        if field.get("kind") == "position_diff":
            field["changes"] = sorted(field["changes"], key=lambda change: change["position_1based"])
        if field.get("kind") in {"read_observation", "state_snapshot"} and isinstance(field.get("value"), list):
            field["value"] = sorted(set(field["value"]))
    return json.dumps(result, sort_keys=True, separators=(",", ":"))


def assess_record(record, rules, answers, overrides):
    """Compare each in-scope rule with the evidence, then count this step once."""
    if set(answers) != {r["id"] for r in rules}:
        raise ValueError("Verification must assess every in-scope rule exactly once")
    if record.get("source", {}).get("schema") == "public_action_v3":
        return channel_replay.assess(record, rules, answers, overrides)
    expected = normalized(record["effect"]) if effect_is_testable(record["effect"]) else None
    shadowed = set()
    for rule_id, answer in answers.items():
        if answer["applies"] == "yes":
            shadowed.update(overrides[rule_id])

    assessments, active, uncertain = [], [], []
    choices = {}
    for rule in rules:
        rule_id = rule["id"]
        answer = answers[rule_id]
        applies = answer["applies"]
        if applies not in {"yes", "no", "unknown"} or not answer["reason"].strip():
            raise ValueError("Expected an applicability judgment with a reason")
        choice = rule["result"].get("choose")
        fixed = "fixed" in rule["result"] or choice is not None
        if fixed and "prediction" in answer:
            raise ValueError("A replay cannot supply a fixed rule's prediction")
        if choice is not None:
            agrees = choice == record["source"]["event"]["submitted"]
            prediction = {"correct": {"kind": "feedback", "value": agrees}}
            choices[encode(choice)] = prediction
        else:
            prediction = rule["result"]["fixed"] if fixed else answer["prediction"]
        if not fixed and applies != "yes" and prediction is not None:
            raise ValueError("A derived prediction requires an applicable rule")
        key = normalized(prediction) if prediction is not None else None
        result = "unknown"
        if applies == "no":
            result = "not_applicable"
        elif applies == "yes" and key is not None and expected is not None:
            result = "support" if key == expected else "counterexample"
        assessments.append({"rule_id": rule_id, "applies": applies, "reason": answer["reason"],
                            "prediction": prediction if applies == "yes" else None,
                            "overridden": rule_id in shadowed, "result": result})
        if choice is not None:
            assessments[-1]["proposed_label"] = choice
            key = encode(choice)
        if rule_id not in shadowed:
            if applies == "yes":
                active.append(key)
            elif applies == "unknown":
                uncertain.append(key)

    concrete = set(active) - {None}
    prediction = None
    if expected is None:
        verdict, reason = "unknown", "unreported_effect"
    elif len(concrete) > 1:
        verdict, reason = "conflict", "competing_predictions"
    elif not active or None in active or set(uncertain) - concrete:
        verdict, reason = "unknown", "undetermined" if active or uncertain else "no_applicable_rule"
    else:
        key, = concrete
        prediction = choices[key] if choices else json.loads(key)
        if normalized(prediction) == expected:
            verdict, reason = "support", "matches_record"
        else:
            verdict, reason = "conflict", "contradicted_by_record"
    return {**record, "assessments": assessments, "prediction": prediction, "verdict": verdict, "reason": reason}


def replay_event(record):
    return record.get("task_event", record["source"]["event"])


def verify(context, policy, records, factory, folder, instance, workers):
    if len({r["record_id"] for r in records}) != len(records):
        raise ValueError("Verification requires unique record IDs")
    folder.mkdir(parents=True, exist_ok=True)
    overrides = override_closure(policy["rules"])
    shapes = defaultdict(list)
    for record in records:
        if effect_is_testable(record["effect"]):
            key = encode(replay_event(record))
            shape = prediction_schema(record["effect"])
            if shape not in shapes[key]:
                shapes[key].append(shape)

    def replay(record):
        event = replay_event(record)
        key = encode(event)
        rules = [r for r in policy["rules"] if matches(r["event"], event)]
        if not rules:
            return assess_record(record, [], {}, overrides)
        prompts, specs = {}, {}
        aliases = {}
        for index, rule in enumerate(rules, 1):
            # A candidate ID may itself mention an effect or a training bucket.
            alias = f"r{index}"
            aliases[alias] = rule["id"]
            fields = {"applies": {"type": "string", "enum": ["yes", "no", "unknown"]}, "reason": {"type": "string"}}
            prompt = {"when": rule["when"]}
            if "derive" in rule["result"]:
                prompt["derive"] = rule["result"]["derive"]
                fields["prediction"] = {"anyOf": [{"type": "null"}, *shapes.get(key, [])]}
            prompts[alias] = prompt
            specs[alias] = object_schema(fields)
        payload = {"condition": record["condition"], "event": event, "rules": prompts}
        if all("choose" in r["result"] for r in rules):
            del payload["event"]
        if any("derive" in prompt for prompt in prompts.values()):
            payload["effect_formats"] = shapes.get(key, [])

        def validate(value):
            if value.keys() != aliases.keys():
                raise ValueError("Verification must assess every in-scope rule exactly once")
            for answer in value.values():
                prediction = answer.get("prediction")
                if prediction is not None and prediction_schema(prediction) not in shapes.get(key, []):
                    raise ValueError("Prediction does not match an effect format for this event")
            assess_record(record, rules, {aliases[k]: v for k, v in value.items()}, overrides)
            return value

        path = folder / hashlib.sha256(record["record_id"].encode()).hexdigest()[:20]
        instruction = REPLAY
        if record["source"].get("schema") == "public_action_v3":
            instruction = REPLAY[:REPLAY.index("For position_diff")] + (
                "Use zero-based JSON Pointer paths. Predict state changes, observations and feedback "
                "independently. Return an object keyed by every supplied rule ID.")
        if "task_event" in record:
            instruction += ("\nPredict the task effect. A level_delta gives the signed change at each tank. "
                            "A permutation gives the zero-based input slot for each output slot.")
        if record.get("bucket_schema") == SEMANTIC_SCHEMA:
            instruction += DELTA_INSTRUCTION
        answers = request(factory, path, messages(context, instruction, payload), object_schema(specs), validate,
                         {"endpoint": "extraction", "phase": "verification", "instance": instance,
                          "case": record["source"]["case"], "record_id": record["record_id"]})
        return assess_record(record, rules, {aliases[k]: v for k, v in answers.items()}, overrides)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        verdicts = list(pool.map(replay, records))
    return replay_report(verdicts)


def replay_report(verdicts):
    totals = {label: sum(v["verdict"] == label for v in verdicts) for label in ("support", "conflict", "unknown")}
    report = {"counts": totals, "records": verdicts}
    if any("channels" in v for v in verdicts):
        report["channel_counts"] = {k: {label: sum(v["channels"][k] == label for v in verdicts)
                                        for label in totals} for k in channel_replay.CHANNELS}
    return report


STATE_EVIDENCE = """Read the L1 skill in every bucket as a candidate condition and check it against the recorded facts.
Each bucket lists its event, effect, skill and state_counts (pre-action
state IDs mapped to their observed counts in that bucket). Look up each state ID in pre_action_states.
Use the state's facts directly. If it has an opening_id, reconstruct its opening by merging shared_opening
with that entry in openings, recursively at nested dictionaries. A state can occur in more than one bucket.
Cite the bucket IDs as evidence. Use the recorded facts in rule conditions, never the state or opening IDs."""


def common_opening_fields(openings):
    """Find the opening fields that can be shared without losing any recorded values."""
    common = {}
    for key, value in openings[0].items():
        if not all(key in opening for opening in openings[1:]):
            continue
        values = [opening[key] for opening in openings]
        if all(encode(other) == encode(value) for other in values[1:]):
            common[key] = value
        elif all(isinstance(other, dict) for other in values):
            nested = common_opening_fields(values)
            if nested:
                common[key] = nested
    return common


def opening_overrides(opening, common):
    overrides = {}
    for key, value in opening.items():
        if key not in common:
            overrides[key] = value
        elif encode(value) != encode(common[key]):
            nested = opening_overrides(value, common[key])
            if nested:
                overrides[key] = nested
    return overrides


def proposal_evidence(cards, records):
    """List each pre-action state once and retain the multiplicity of every bucket member."""
    state_ids, opening_ids = {}, {}
    states, openings = {}, {}
    counts = defaultdict(Counter)
    for record in records:
        condition = record["condition"]
        key = encode(condition)
        if key not in state_ids:
            state_id = f"S{len(states) + 1}"
            state_ids[key] = state_id
            facts = dict(condition)
            state = {"facts": facts}
            if isinstance(facts.get("opening"), dict):
                opening = facts.pop("opening")
                opening_key = encode(opening)
                if opening_key not in opening_ids:
                    opening_id = f"O{len(openings) + 1}"
                    opening_ids[opening_key] = opening_id
                    openings[opening_id] = opening
                state["opening_id"] = opening_ids[opening_key]
            states[state_id] = state
        counts[record["bucket_id"]][state_ids[key]] += 1

    common = common_opening_fields(list(openings.values())) if openings else {}
    return {
        "shared_opening": common,
        "openings": {key: opening_overrides(value, common) for key, value in openings.items()},
        "pre_action_states": states,
        "buckets": [{"bucket_id": card["bucket_id"], "event": card["event"], "effect": card["effect"],
                     "skill": card["skill"], "state_counts": dict(counts[card["bucket_id"]])} for card in cards],
    }


def prepare(rows, data, instance):
    section = action_section(data, instance)
    rows = [row for _, row in l1_reuse_plan(rows, data, instance)]
    if any(row is None for row in rows):
        raise ValueError("Mixed protocol and learnable records require rebuilding the affected L1 cards")
    sources = {}
    for parent in section["buckets"]:
        for leaf in parent["event_buckets"]:
            for row in leaf["members"]:
                sources[row["case"], row["action_id"]] = row
    cards, records = [], []
    for row in rows:
        bucket = row["bucket"]
        cards.append({"bucket_id": bucket["id"], "n": len(bucket["evidence"]),
                      "event": bucket["event"], "effect": bucket["effect"], "skill": row["skill"]})
        for member in bucket["evidence"]:
            source = sources[member["case"], member["action_id"]]
            records.append({"record_id": f"{member['case']}/{member['action_id']}",
                            "bucket_id": bucket["id"], "condition": member["condition"],
                            "source": source, "effect": bucket["effect"]})
            if data.get("schema") in SEMANTIC_SCHEMAS:
                records[-1]["task_event"] = bucket["event"]
            if data.get("schema") == SEMANTIC_SCHEMA:
                records[-1]["bucket_schema"] = data["schema"]
    evidence = proposal_evidence(cards, records)
    outcomes = case_outcomes(section)
    if outcomes:
        evidence["case_outcomes"] = outcomes
    return cards, evidence, records


def render(policy):
    lines = ["## Operational Rules", ""]
    for rule in policy["rules"]:
        result = rule["result"]
        priority = f" Takes precedence over {', '.join(rule['overrides'])} when both apply." if rule["overrides"] else ""
        if "choose" in result:
            decision = f"submit `{result['choose']}`"
        else:
            effect = encode(result["fixed"]) if "fixed" in result else result["derive"]
            decision = f"expect {effect} for event `{encode(rule['event'])}`"
        citations = ", ".join(supporting(rule))
        if rule.get("contrast_buckets"):
            citations += ". Contrast: " + ", ".join(rule["contrast_buckets"])
        lines.append(f"- **{rule['id']}** When {rule['when']}, {decision}.{priority} ({citations})")
    if not policy["rules"]:
        lines.append("No operational rule is supported.")
    if policy["unresolved"]:
        lines.extend(["", "## Unresolved / Low-Evidence Cases", ""])
        lines.extend("- " + item for item in policy["unresolved"])
    return "\n".join(lines) + "\n"


def verification_by_event(report):
    summary = {}
    for record in report["records"]:
        event = replay_event(record)
        key = encode(event)
        if key not in summary:
            summary[key] = {"event": event, "support": 0, "conflict": 0, "unknown": 0,
                            "buckets": set(), "gaps": {}}
        row = summary[key]
        verdict = record["verdict"]
        row[verdict] += 1
        row["buckets"].add(record["bucket_id"])
        if verdict != "support":
            gap = row["gaps"].setdefault(record["reason"], {"count": 0, "example": record["record_id"],
                                                            "bucket": record["bucket_id"]})
            gap["count"] += 1
    return [{**summary[k], "buckets": sorted(summary[k]["buckets"])} for k in sorted(summary)]


def verified_policy(policy, summary):
    descriptions = {"no_applicable_rule": "no applicable rule", "undetermined": "no definite prediction",
                    "unreported_effect": "the effect was unreported",
                    "competing_predictions": "applicable rules gave competing predictions",
                    "contradicted_by_record": "the prediction disagreed with the recorded effect"}
    issues = []
    for row in summary:
        event = encode(row["event"])
        if row["gaps"]:
            details = []
            for reason, gap in sorted(row["gaps"].items()):
                details.append(f"{descriptions[reason]} in {gap['count']} "
                               f"(e.g. {gap['example']}, {gap['bucket']})")
            issues.append(f"For event `{event}`, " + "; ".join(details) + ".")
        elif row["support"] == 1:
            issues.append(f"Event `{event}` has only one supporting record ({', '.join(row['buckets'])}).")
    # Keep explicitly out-of-sample questions separate from measured replay gaps.
    issues.extend(item for item in policy["unresolved"]
                  if item.startswith("Untested condition: ") or
                  (item.startswith("Priority of ") and item.endswith("across different recorded events is unverified.")))
    return {**policy, "unresolved": list(dict.fromkeys(issues))}


def support_regressions(previous, current):
    old_rules = {r["id"]: r for r in previous["policy"]["rules"]}
    new_rules = {r["id"]: r for r in current["policy"]["rules"]}
    before = {r["record_id"]: r for r in previous["report"]["records"]}
    losses = {}
    counts = [defaultdict(int), defaultdict(int)]
    for record in current["report"]["records"]:
        earlier = before[record["record_id"]]
        for tally, row in zip(counts, (earlier, record)):
            if row["verdict"] != "support":
                continue
            for assessment in row["assessments"]:
                if assessment["result"] != "support" or assessment["overridden"]:
                    continue
                rid = assessment["rule_id"]
                tally[rid] += 1
                if row is earlier and record["verdict"] != "support":
                    losses.setdefault(rid, {})[record["record_id"]] = record["verdict"]
    return [{"rule_id": rid, "previous_rule": old_rules[rid], "current_rule": new_rules.get(rid),
             "previous_support": counts[0][rid], "current_support": counts[1][rid], "lost_records": lost}
            for rid, lost in losses.items()]


def restore_exact_events(previous, current, cards):
    """Reuse verified event-local rule sets only when every replay input is identical to its source."""
    losses = current["regressions"]
    lost = {key for change in losses for key in change["lost_records"]}
    by_event = defaultdict(list)
    old_rows = {r["record_id"]: r for r in previous["report"]["records"]}
    for row in current["report"]["records"]:
        by_event[encode(replay_event(row))].append(row)
    restored = set()
    for event, rows in by_event.items():
        if not any(r["record_id"] in lost for r in rows):
            continue
        # Preserve all newer successes and avoid introducing new conflicts.
        if any((r["verdict"] == "support" and old_rows[r["record_id"]]["verdict"] != "support")
               or (r["verdict"] != "conflict" and old_rows[r["record_id"]]["verdict"] == "conflict")
               for r in rows):
            continue
        concrete = replay_event(rows[0])
        if any(matches(rule["event"], concrete) and rule["event"] != concrete
               for version in (previous, current) for rule in version["policy"]["rules"]):
            continue
        restored.add(event)
    if not restored or len(restored) == len(by_event):
        return None
    rules = [r for r in current["policy"]["rules"] if encode(r["event"]) not in restored]
    rules.extend(r for r in previous["policy"]["rules"] if encode(r["event"]) in restored)
    policy = {**current["policy"], "rules": rules}
    try:
        validate_policy(policy, cards)
    except ValueError:
        return None
    # Verify ordered rules and effective priorities, including transitive overrides,
    # against the original judge call for every recorded event before reusing it.
    new_priorities = override_closure(rules)
    for event, rows in by_event.items():
        source = previous if event in restored else current
        concrete = replay_event(rows[0])
        scoped = [r for r in rules if matches(r["event"], concrete)]
        if scoped != [r for r in source["policy"]["rules"] if matches(r["event"], concrete)]:
            return None
        priorities = override_closure(source["policy"]["rules"])
        if any(new_priorities[r["id"]] != priorities[r["id"]] for r in scoped):
            return None
    rows = [old_rows[r["record_id"]] if encode(replay_event(r)) in restored else r
            for r in current["report"]["records"]]
    report = replay_report(rows)
    counts = report["counts"]
    return {"policy": verified_policy(policy, verification_by_event(report)), "report": report, **counts,
            "round": current["round"], "restored_from_round": previous["round"],
            "restored_events": [json.loads(k) for k in sorted(restored)]}


def reflection_payload(inputs, instance, policy, report, cards, model, summary, regressions, instruction=REFLECT,
                       *, family=None, outcomes=()):
    lost = {key for change in regressions for key in change["lost_records"]}
    failures = [r for r in report["records"] if r["verdict"] != "support"]
    failures.sort(key=lambda r: (r["record_id"] not in lost, r["verdict"] != "conflict"))
    evidence = {r["id"]: {"support": 0, "failure_ids": []} for r in policy["rules"]}
    for row in report["records"]:
        for assessment in row["assessments"]:
            if assessment["overridden"] or assessment["applies"] != "yes":
                continue
            stats = evidence[assessment["rule_id"]]
            if assessment["result"] == "counterexample" or row["reason"] == "competing_predictions":
                stats["failure_ids"].append(row["record_id"])
            elif assessment["result"] == "support":
                stats["support"] += 1
    payload = {"candidate": policy, "verification_counts": report["counts"], "verification_by_event": summary,
               "rule_evidence": evidence,
               "support_regressions": regressions,
               "failures": [], "trajectories": {}, "l1_cards": cards,
               "deferred_record_ids": [r["record_id"] for r in failures]}
    if outcomes:
        payload["case_outcomes"] = outcomes
    if family is not None:
        from ..llm_replay.replay import historical_evidence
        del payload["trajectories"]
        payload["event_family"] = family
    for failure in failures:
        trial = json.loads(json.dumps(payload))
        if family is None:
            case = failure["source"]["case"]
            from ...skill_state import training_text
            trial["trajectories"][case] = training_text(inputs, instance, case)
            trial["failures"].append(failure)
        else:
            detail = {k: failure[k] for k in ("record_id", "bucket_id", "assessments", "verdict", "reason")}
            trial["failures"].append({**detail, **historical_evidence(failure)})
        trial["deferred_record_ids"].remove(failure["record_id"])
        if model.counter(messages(inputs.pyramid_context, instruction, trial)) + 4096 <= model.settings.context_window:
            payload = trial
    if failures and not payload["failures"]:
        raise ValueError("A complete counterexample exceeds the reflection context window")
    return payload


EVENT_PROTOCOL = "event_conditioned_python_v1"


def refine(inputs, instance, rows, data, folder, factory, workers, max_reflections=3):
    cards, evidence, records = prepare(rows, data, instance)
    return refine_group(inputs, instance, cards, evidence, records, data.get("schema"), folder, factory,
                        workers, max_reflections)


def refine_group(inputs, instance, cards, evidence, records, bucket_schema, folder, factory, workers,
                 max_reflections, *, family=None):
    if not 0 <= max_reflections <= 3:
        raise ValueError("At most three reflection rounds are supported")
    folder.mkdir(parents=True, exist_ok=True)
    protocol = "parameterized_rule_replay_v6_json_object" if family is None else EVENT_PROTOCOL
    signature = hashlib.sha256(json.dumps([protocol, cards, evidence, records, inputs.pyramid_context, max_reflections],
                                        sort_keys=True).encode()).hexdigest()
    schema = scoped_policy_schema(cards)
    validate = lambda value: validate_policy(scope_candidate_priorities(value), cards)
    proposal, reflection = PROPOSE, REFLECT
    outcomes = evidence.get("case_outcomes", [])
    if outcomes:
        proposal += "\n" + outcome_instruction(outcomes)
        reflection += "\n" + outcome_instruction(outcomes)
    if bucket_schema in PUBLIC_SCHEMAS:
        instructions = ("\nUse opening facts and the recorded pre-action state. State paths use zero-based JSON "
                        "Pointers. Predict supported channels independently. Missing fields are unknown.")
        if bucket_schema in SEMANTIC_SCHEMAS:
            instructions += (" Predict the task-level event and effect shared by the bucket. Raw evidence can differ "
                             "across members. A level_delta lists signed changes in tank order. A permutation lists "
                             "the zero-based input slot for each output slot.")
        if bucket_schema == SEMANTIC_SCHEMA:
            instructions += DELTA_INSTRUCTION
        proposal = proposal.replace(LEGACY_INVENTORY, instructions)
        reflection = reflection.replace(LEGACY_INVENTORY, instructions)
    if family is not None:
        from ..llm_replay.event_family import digest
        from ..llm_replay.group_refinement import SCOPE, candidate_validator
        schema = scoped_policy_schema(cards, scope_keys=("tool", "name", "action", "op"))
        validate = candidate_validator(family, cards, schema)
        proposal += "\n" + SCOPE
        reflection = reflection.replace("original public trajectories and all L1 cards",
                                        "action-local evidence and this event family's L1 cards") + "\n" + SCOPE
        signature = digest([signature, family, bucket_schema, proposal, STATE_EVIDENCE, reflection, REPLAY,
                            schema, vars(factory(folder / "count").settings)])
    manifest = folder / "refinement.json"
    if manifest.exists() and json.loads(manifest.read_bytes())["input_sha256"] != signature:
        raise ValueError("Use a fresh output directory for changed refinement inputs")
    if (folder / "SKILL.md").exists() and not manifest.exists():
        raise ValueError("Use a fresh output directory for the refinement workflow")
    dump(manifest, {"input_sha256": signature, "verification_protocol": protocol, "max_reflections": max_reflections,
                    "proposal_evidence_format": "unique_pre_action_states_with_l1_skills_v2",
                    "record_count": len(records), "selection": ["support descending", "conflict ascending", "round ascending"]})
    prompt = messages(inputs.pyramid_context, proposal + "\n\n" + STATE_EVIDENCE, evidence, compact=True)
    candidates = []
    stopped = {}
    for round_id in range(max_reflections + 1):
        current = folder / f"round-{round_id}"
        try:
            policy = request(factory, current / "candidate", prompt, schema, validate,
                             {"endpoint": "extraction", "phase": "propose" if round_id == 0 else "reflection",
                              "instance": instance, "round": round_id}, candidate_cards=cards)
        except InvalidCandidate as exc:
            if not candidates:
                raise
            stopped = {"rejected_round": round_id, "stop_reason": str(exc)}
            print(instance, "rejected round", round_id, str(exc), flush=True)
            break
        dump(current / "candidate.json", policy)
        report = verify(inputs.pyramid_context, policy, records, factory, current / "replay", instance, workers)
        dump(current / "verification.json", report)
        summary = verification_by_event(report)
        checked_policy = verified_policy(policy, summary) if family is None else policy
        candidate = {"round": round_id, **report["counts"], "policy": checked_policy, "report": report}
        regressions = support_regressions(candidates[-1], candidate) if candidates else []
        candidate["regressions"] = regressions
        dump(current / "support-regressions.json", regressions)
        candidates.append(candidate)
        print(instance, "round", round_id, report["counts"], flush=True)
        if report["counts"]["support"] == len(records) or round_id == max_reflections:
            break
        payload = reflection_payload(inputs, instance, checked_policy, report, cards, factory(current / "count"),
                                     summary, regressions, reflection, family=family, outcomes=outcomes)
        if family is not None:
            dump(current / "reflection-input.json", payload)
        prompt = messages(inputs.pyramid_context, reflection, payload)
    alternatives = []
    for previous, candidate in zip(candidates, candidates[1:]):
        if family is None and candidate["regressions"]:
            repaired = restore_exact_events(previous, candidate, cards)
            if repaired:
                repaired["regressions"] = support_regressions(previous, repaired)
                alternatives.append(repaired)
    options = candidates + alternatives
    best = max(options, key=lambda c: (c["support"], -c["conflict"], -c["round"]))
    if family is not None or "restored_events" in best:
        dump(folder / "selected-verification.json", best["report"])
        dump(folder / "selected-policy.json", best["policy"])
    dump(folder / "selection.json", {**stopped, "selected_round": best["round"], "records": len(records),
         "restored_events": best.get("restored_events", []), "restored_from_round": best.get("restored_from_round"),
         "remaining_regressions": best["regressions"],
         "candidates": [{k: v for k, v in c.items() if k not in {"policy", "report", "regressions"}} for c in options]})
    target = folder / "SKILL.md"
    temporary = target.with_suffix(".tmp")
    heading = "" if family is None else f"# Event family `{family}`\n\n"
    temporary.write_text(heading + render(best["policy"]), encoding="utf-8")
    temporary.replace(target)
    return best
