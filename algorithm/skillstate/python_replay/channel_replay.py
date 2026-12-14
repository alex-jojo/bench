"""Replay public-action predictions against independently observed channels."""
from jsonschema import Draft7Validator

from .state_diff import canonical
from .task_effects import SEMANTIC_SCHEMA, TRANSFORMS, state_path

CHANNELS = ("state", "observations", "feedback")


def public_effect(value):
    if not isinstance(value, dict):
        return False
    for name, field in value.items():
        if not isinstance(field, dict):
            continue
        if name == "state" and field.get("kind") in {"state_diff", *TRANSFORMS}:
            return True
        if name in CHANNELS[1:] and field.get("kind") == name and isinstance(field.get("value"), dict):
            return True
    return False


def effect_schema(state_kind=None):
    """One grammar for every public event, independent of its observed answers."""
    path = {"type": "string", "pattern": "^($|/)"}
    items = []
    for op, keys in (("added", ["after"]), ("removed", ["before"]), ("changed", ["before", "after"])):
        props = {"path": path, "op": {"enum": [op]}, **{k: {} for k in keys}}
        items.append({"type": "object", "properties": props, "required": list(props),
                      "additionalProperties": False})
    items.append({"type": "object", "required": ["path", "op", "value"], "additionalProperties": False,
                  "properties": {"path": path, "op": {"enum": ["delta"]}, "value": {"type": "number"}}})
    state = {"type": "object", "required": ["kind", "changes"], "additionalProperties": False,
             "properties": {"kind": {"enum": ["state_diff"]}, "changes": {"type": "array", "items": {"anyOf": items}},
                            "compared": {"type": "boolean"}, "missing": {"type": "array", "items": {
                                "type": "object", "required": ["path", "op"], "additionalProperties": False,
                                "properties": {"path": path, "op": {"enum": ["missing_before", "missing_after"]}}}}}}
    if state_kind in TRANSFORMS:
        item = {"type": "integer"}
        if state_kind == "permutation":
            item["minimum"] = 0
        state = {"type": "object", "required": ["kind", "value"], "additionalProperties": False,
                 "properties": {"kind": {"enum": [state_kind]}, "value": {"type": "array", "items": item}}}
    props = {"state": state}
    for k in CHANNELS[1:]:
        props[k] = {"type": "object", "required": ["kind", "value"], "additionalProperties": False,
                    "properties": {"kind": {"enum": [k]}, "value": {"type": "object"}}}
    return {"type": "object", "minProperties": 1, "properties": props, "additionalProperties": False}


VALIDATORS = {kind: Draft7Validator(effect_schema(kind)) for kind in (None, *TRANSFORMS)}


def check_prediction(prediction):
    kind = prediction.get("state", {}).get("kind") if isinstance(prediction.get("state"), dict) else None
    validator = VALIDATORS.get(kind, VALIDATORS[None])
    error = next(validator.iter_errors(prediction), None)
    if error:
        raise ValueError(f"Invalid channel prediction at {list(error.path)}: {error.message}")


def channel_values(effect, observed, source, scope=None):
    """Mask unobserved fields before comparing rules or comparing with the record."""
    values = {}
    state = observed.get("state", {})
    if state.get("kind") in TRANSFORMS and "state" in effect:
        values["state"] = effect["state"]
    elif state.get("compared") and effect.get("state", {}).get("kind") == "state_diff" and effect["state"].get("compared", True):
        unknown = [e["path"] for e in state["missing"]]
        observed_paths = [e["path"] for e in source["state_diff"] if not e["op"].startswith("missing_")]
        def visible(path):
            if scope and path != scope and not path.startswith(scope + "/"):
                return False
            if any(path == p or path.startswith(p + "/") for p in unknown):
                return False
            if source.get("complete_transition"):
                return True
            return any(path == p or path.startswith(p + "/") or p.startswith(path + "/")
                       for p in observed_paths)
        if not any(visible(e["path"]) for e in effect["state"].get("missing", [])):
            values["state"] = sorted((e for e in effect["state"]["changes"] if visible(e["path"])), key=canonical)
    for name in CHANNELS[1:]:
        if name in observed and name in effect:
            got = effect[name]["value"]
            values[name] = {k: got[k] for k in observed[name]["value"] if k in got}
    return values


def assess(record, rules, answers, overrides):
    observed = record["effect"]
    source = record["source"]
    scope = state_path(source) if "task_event" in record else None
    if record.get("bucket_schema") == SEMANTIC_SCHEMA and source["family"] == "dependency":
        scope = None
    truth = channel_values(observed, observed, source, scope)
    shadowed = set().union(*(overrides[r] for r, a in answers.items() if a["applies"] == "yes"))
    active = {k: [] for k in truth}
    uncertain = {k: [] for k in truth}
    assessments, labels, possible_labels = [], set(), set()
    for rule in rules:
        rid = rule["id"]
        answer = answers[rid]
        applies = answer["applies"]
        result = rule["result"]
        if applies not in ("yes", "no", "unknown") or not answer["reason"].strip():
            raise ValueError("Invalid applicability judgment")
        if "derive" in result:
            prediction = answer["prediction"]
            if applies != "yes" and prediction is not None:
                raise ValueError("A derived prediction requires an applicable rule")
        else:
            if "prediction" in answer:
                raise ValueError("A fixed prediction cannot be supplied by the judge")
            prediction = result.get("fixed")
        if "choose" in result:
            choice = result["choose"]
            agrees = choice == source["event"]["submitted"]
            prediction = {"feedback": {"kind": "feedback", "value": {"terminal.feedback": {"correct": agrees}}}}
            if rid not in shadowed and applies != "no":
                (labels if applies == "yes" else possible_labels).add(choice)
        if prediction is not None:
            check_prediction(prediction)
        values = channel_values(prediction or {}, observed, source, scope)
        per_rule = {}
        for k, actual in truth.items():
            predicted = values.get(k)
            if predicted is None:
                verdict = "unknown"
            elif k != "state" and any(canonical(v) != canonical(actual[p]) for p, v in predicted.items()):
                verdict = "counterexample"
            elif k != "state" and predicted.keys() != actual.keys():
                verdict = "unknown"
            else:
                verdict = "support" if canonical(predicted) == canonical(actual) else "counterexample"
            per_rule[k] = verdict
            if rid not in shadowed and applies != "no":
                (active if applies == "yes" else uncertain)[k].append((predicted, verdict))
        seen = set(per_rule.values())
        status = ("not_applicable" if applies == "no" else "unknown" if applies == "unknown" else
                  "counterexample" if "counterexample" in seen else "support" if seen == {"support"} else "unknown")
        assessments.append({"rule_id": rid, "applies": applies, "reason": answer["reason"],
                            "prediction": prediction if applies == "yes" else None, "overridden": rid in shadowed,
                            "result": status, "channels": per_rule if applies == "yes" else {}})
    channels = dict.fromkeys(CHANNELS, "unknown")
    competition = len(labels) > 1
    for k in truth:
        tested = [(p, v) for p, v in active[k] if p is not None]
        statuses = [v for _, v in tested]
        alternatives = {canonical(p) for p, _ in tested}
        competing = len(alternatives) > 1 and "counterexample" in statuses
        competition |= competing
        if "counterexample" in statuses or k == "feedback" and len(labels) > 1:
            channels[k] = "conflict"
        elif "support" in statuses and all(p is not None and canonical(p) in alternatives for p, _ in uncertain[k]):
            channels[k] = "support"
    if possible_labels - labels and channels["feedback"] == "support":
        channels["feedback"] = "unknown"
    covered = [channels[k] for k in truth]
    if "conflict" in covered:
        verdict, reason = "conflict", "competing_predictions" if competition else "contradicted_by_record"
    elif covered and all(v == "support" for v in covered):
        verdict, reason = "support", "matches_record"
    else:
        verdict = "unknown"
        reason = "unreported_effect" if not truth else "undetermined" if rules else "no_applicable_rule"
    predictions = {canonical(a["prediction"]): a["prediction"] for a in assessments
                   if a["prediction"] is not None and not a["overridden"]}
    return {**record, "assessments": assessments, "channels": channels, "verdict": verdict, "reason": reason,
            "prediction": next(iter(predictions.values())) if len(predictions) == 1 else None}
