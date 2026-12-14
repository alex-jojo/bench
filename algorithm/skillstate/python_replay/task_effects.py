"""Task-level action and effect used for induction. Members retain the complete public row."""
from .dependency_evidence import bound_action, operation_status
from .state_diff import canonical, evidence_effect

DEPENDENCY_PROFILE = "operation_status_delta_v1"
LEGACY_SEMANTIC_SCHEMA = "task_effect_event_v4"
SEMANTIC_SCHEMA = "task_effect_event_v5"
SEMANTIC_SCHEMAS = {LEGACY_SEMANTIC_SCHEMA, SEMANTIC_SCHEMA}
DELTA_INSTRUCTION = (" A delta records a numeric change as after minus before. State changes cover only "
                     "comparable paths. A missing side in a member's receipt leaves that path unknown.")
TRANSFORMS = {"level_delta", "permutation"}
PUBLIC_SCHEMAS = {"effect_event_v3", *SEMANTIC_SCHEMAS}


def channels(*, feedback=None, observations=None):
    return {name: {"kind": name, "value": value}
            for name, value in (("feedback", feedback), ("observations", observations)) if value}


def select(fields, *keys):
    return {k: fields[k] for k in keys if k in fields}


def state_path(row):
    if row["family"] == "dependency":
        return "/available_outputs"
    if row["family"] == "state_prediction":
        return "/colors" if row["instance"][:-2] == "P" else "/value"
    return None


def state_field(row, path):
    entries = [e for e in row["state_diff"] if e["path"] == path or e["path"].startswith(path + "/")]
    return evidence_effect({"state_diff": entries, "observations": {}, "feedback": {}})


def state_prediction(row, prefix):
    if prefix == "P":
        return state_field(row, state_path(row))
    before = row["condition"]["state"].get("value")
    after = row["after_state"].get("value")
    if before is None or after is None or prefix == "R":
        return state_field(row, state_path(row))
    if prefix == "TK" and len(before) == len(after):
        return {"state": {"kind": "level_delta", "value": [y - x for x, y in zip(before, after)]}}
    if prefix == "Q" and len(before) == len(after) == len(set(before)) and set(before) == set(after):
        return {"state": {"kind": "permutation", "value": [before.index(card) for card in after]}}
    return state_field(row, state_path(row))


def dependency(row, name):
    feedback = row["feedback"]
    terminal = feedback.get("terminal.terminal", feedback.get("terminal.outcome", {}))
    submit = row["condition"]["opening"].get("initial", {}).get("submission_tool")
    if name == submit or name in {"finish_work_order", "deliver", "publish", "submit_installation"}:
        return channels(feedback=select(terminal, "task_success", "correct_submission"))
    observed = row["observations"]
    if name == "inspect":
        return channels(observations=select(observed, "available_outputs"))
    result = state_field(row, state_path(row))
    if ("available_outputs" in row["after_state"] and
            "available_outputs" not in row["condition"]["state"]):
        result.update(channels(observations={"available_outputs_snapshot": row["after_state"]["available_outputs"]}))
    # W's historical contract treats an absent processing receipt as unreported.
    # Other dependency environments also expose an explicit failure on a processing action.
    if row["instance"][:-2] != "W" and terminal:
        result.update(channels(feedback=select(terminal, "task_success", "correct_submission")))
    return result


def bind_ol_fields(fields, reference):
    return {k: {"reference": k} if k in reference and reference[k] == v else v
            for k, v in fields.items()}


def task_arguments(row, prefix, args):
    args = dict(args)
    opening = row["condition"]["opening"]
    if prefix == "PR":
        application = opening.get("initial", {}).get("application", {})
        if "application_id" in args and args["application_id"] == application.get("application_id"):
            del args["application_id"]
        if "report" in args and isinstance(args["report"], dict) and "checks" in args["report"]:
            receipts = row["condition"].get("inspection_evidence", {})
            checks = []
            for original in args["report"]["checks"]:
                check = dict(original)
                ref = check.get("evidence_id")
                if ref in receipts:
                    check["evidence_id"] = {"from_check": receipts[ref]}
                checks.append(check)
            args["report"] = {**args["report"], "checks": sorted(checks, key=canonical)}
    elif prefix == "OL" and isinstance(args.get("fields"), dict):
        reference = opening.get("work_order", {}).get("reference", {})
        args["fields"] = bind_ol_fields(args["fields"], reference)
    return args


def legacy_signature(row):
    """Return the semantic event and effect, with no mutation of the source record."""
    family, prefix = row["family"], row["instance"][:-2]
    event, feedback = row["event"], row["feedback"]
    if family == "boolean":
        answer = select(feedback.get("terminal.feedback", {}), "correct")
        return event, channels(feedback={"terminal.feedback": answer} if answer else {})
    if family == "state_prediction":
        return event, state_prediction(row, prefix)
    if family == "dependency":
        # Explicitly preserve a misdirected work order or an additional tool argument.
        args = dict(event.get("arguments", {}))
        initial = row["condition"]["opening"].get("initial", {})
        if "work_order_id" in args and args["work_order_id"] == initial.get("work_order_id"):
            del args["work_order_id"]
        op = {k: v for k, v in event.items() if k != "arguments"}
        if args:
            op["arguments"] = args
        return op, dependency(row, event.get("name"))
    if family == "multi_select":
        args = task_arguments(row, prefix, event.get("arguments", {}))
        op = {k: v for k, v in event.items() if k != "arguments"}
        if args:
            op["arguments"] = args
        outcome = select(feedback, "reward", "terminal.task_success")
        terminal = feedback.get("terminal.outcome")
        if isinstance(terminal, dict):
            outcome.update(select(terminal, "task_success"))
        reads = select(row["observations"], "observation.finding") if prefix == "PR" else {}
        return op, channels(feedback=outcome, observations=reads)
    raise ValueError(f"No task-effect profile for family {family!r}")


def bucket_signature(row, schema=SEMANTIC_SCHEMA, *, dependency_profile=DEPENDENCY_PROFILE):
    if schema == LEGACY_SEMANTIC_SCHEMA or row["family"] not in {"multi_select", "dependency"}:
        return legacy_signature(row)

    if row["family"] == "dependency" and dependency_profile is not None:
        if dependency_profile != DEPENDENCY_PROFILE:
            raise ValueError(f"Unknown dependency bucket profile: {dependency_profile}")
        event = bound_action(row["event"], row["condition"])
        # The immediate result belongs to this call. Terminal grades and full
        # inventory snapshots remain evidence on the original member only.
        effect = (channels(observations={"operation_status": operation_status(row)})
                  if "operation" in row["observations"] else {})
    else:
        event, effect = legacy_signature(row)

    if row["family"] == "multi_select" and row["instance"][:-2] == "PR" and event.get("tool") == "inspect":
        # Findings and call-budget changes belong to individual receipts. Only
        # the immediate reward distinguishes outcomes of the same inspection.
        return event, channels(feedback=select(row["feedback"], "reward"))

    # Missing sides describe receipt coverage, not a transition. Each member
    # retains its missing paths for replay. Read-only stock is an observation.
    entries = []
    for entry in row["state_diff"]:
        if entry["op"].startswith("missing_"):
            continue
        if entry["op"] == "changed":
            before, after = entry["before"], entry["after"]
            if type(before) in (int, float) and type(after) in (int, float):
                entry = {"path": entry["path"], "op": "delta", "value": after - before}
        entries.append(entry)
    effect.pop("state", None)
    if entries:
        effect["state"] = {"kind": "state_diff", "compared": True, "missing": [],
                           "changes": [e for e in entries if e["op"] != "unchanged"]}
    return event, effect
