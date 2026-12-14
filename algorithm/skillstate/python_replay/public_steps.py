"""Map public benchmark envelopes into action-local state, observations and feedback."""
import re

from .state_diff import child, diff

# Field meanings belong to the public interfaces, not to the diff engine.
# Receipt paths not declared as state or feedback are retained as observations.
STATE_PATHS = {
    "multi_select": {
        "box": "box", "on": "on", "calls_left": "calls_left",
        "remaining_calls": "remaining_calls", "status": "status", "done": "done",
    },
    "dependency": {
        "observation.available_outputs": "available_outputs",
        "observation.work_units": "work_units", "observation.remaining_calls": "remaining_calls",
        "observation.candidate_voided": "candidate_voided",
        "work_order_ended": "work_order_ended",
    },
}
FEEDBACK_PATHS = {"reward", "correct", "error", "ok", "observation.ok", "process_score"}
TYPES = {
    ("state_prediction", "P"): {"/colors": "bits"},
    ("state_prediction", "R"): {"/value": "set"},
    ("multi_select", "GB"): {"/box": "set"},
    ("multi_select", "MR"): {"/on": "set"},
}
DEPENDENCY_TYPES = {"/available_outputs": "set"}
READ_FIELDS = {"dependency": {"inspect": ("available_outputs",)}}
STATIC = {"instructions", "shared", "interface", "common_initial_instructions",
          "reading_instructions", "step_reward_guide"}
OPENING = {"input", "initial", "initial_observation", "initial_on", "booking", "work_order",
           "task_id", "instance_id", "goal", "budget"}
TERMINAL = {"feedback", "terminal", "outcome", "task_success", "final_draft", "reward",
            "terminal_reward", "end_reason", "terminal_observation"}
INLINE_ACTION = {"button", "key", "valve"}


STOCK_OUTPUTS = dict(zip(
    ("treated core", "formed core", "activated joint", "shaped joint", "assembly-station",
     "calibrated fixture", "tuning-station", "packaging-station"),
    ("treat_core", "form_core", "activate_joint", "shape_joint", "assemble_unit",
     "calibrate_bench", "tune_unit", "package_unit"),
))


def initial_outputs(row):
    """Decode the workshop's complete public opening inventory only at its first step."""
    if row["action_id"] != "step/1" or row.get("previous_action_id") is not None:
        return None
    return workshop_stock(row["condition"].get("starting_stock"))


def workshop_stock(stock):
    if stock == "No listed processing operation has been performed on the supplied stock.":
        return []
    ending = " All other listed processing has not been performed."
    if not isinstance(stock, str) or not stock.endswith(ending):
        return None
    lookup = {f"The {label} output is already present in the supplied stock": "output:" + tool
              for label, tool in STOCK_OUTPUTS.items()}
    inventory = stock[:-len(ending)]
    if not inventory.endswith("."):
        return None
    sentences = inventory[:-1].split(". ")
    if not all(s in lookup for s in sentences):
        return None
    return sorted({lookup[s] for s in sentences})


def opening_inventory(initial):
    """Decode only complete public stocks. An unrecognized description stays unknown."""
    stock = initial.get("starting_stock")
    if isinstance(stock, list):
        return stock
    if not isinstance(stock, str):
        return None
    if stock == ("The supplied image has no ready component outputs. "
                 "The supplier has performed no other listed installations."):
        return []
    for pattern in (r"The supplied image already contains ({})\. The supplier has performed no other listed installations\.",
                    r"The supplied drawing contains ({})\."):
        match = re.fullmatch(pattern.format(r"[a-zA-Z0-9_]+(?:, [a-zA-Z0-9_]+)*"), stock)
        if match:
            return match[1].split(", ")
    return workshop_stock(stock)


def action_ids(events):
    ids = [k for k in events if k == "submitted" or k.startswith("step/")]
    end = events.get("end_action")
    name = end.get("name") if isinstance(end, dict) else end
    if "end_action" in events and not str(name).startswith("automatic_"):
        ids.append("end_action")
    return ids


def snapshot(value):
    return value if isinstance(value, dict) else {"value": value}


def receipt_parts(receipt, state_paths, pointer):
    state, observations, feedback, refs = {}, {}, {}, {}
    def visit(value, path, ref):
        if path in state_paths:
            name = state_paths[path]
            state[name] = value
            refs["state/" + name] = ref
        elif path in FEEDBACK_PATHS:
            feedback[path] = value
            refs["feedback/" + path] = ref
        elif isinstance(value, dict) and value and (not path or path == "observation"):
            for k, v in value.items():
                visit(v, f"{path}.{k}" if path else k, child(ref, k))
        else:
            observations[path or "value"] = value
            refs["observations/" + (path or "value")] = ref
    visit(receipt, "", pointer)
    return state, observations, feedback, refs


def extract_steps(family, instance, case, events):
    ids = action_ids(events)
    if not ids:
        raise ValueError(f"No public actions for {family}/{instance}/{case}")
    opening = {k: v for k, v in events.items() if k in OPENING}
    unmapped = sorted(events.keys() - set(ids) - OPENING - STATIC - TERMINAL - {"end_action"})
    types = TYPES.get((family, instance[:-2]), DEPENDENCY_TYPES if family == "dependency" else {})
    layout = STATE_PATHS.get(family, {})
    initial = opening.get("initial", {})
    if family == "multi_select" and instance.startswith("OL") and isinstance(initial, dict) and "draft" in initial:
        # Preserve ordered drafts in snapshots, but compare section membership just like GB items.
        layout = {**layout, "draft": "draft"}
        types = {**types, "/draft": "set"}
    previous = {k: initial[k] for k in layout.values() if isinstance(initial, dict) and k in initial}
    previous_refs = {k: child("/initial", k) for k in previous}
    if family == "dependency" and isinstance(initial, dict) and "work_units" in initial.get("resources", {}):
        previous["work_units"] = initial["resources"]["work_units"]
        previous_refs["work_units"] = "/initial/resources/work_units"
    if "initial_on" in opening:
        previous["on"] = opening["initial_on"]
        previous_refs["on"] = "/initial_on"
    if family == "dependency" and ids[0] == "step/1" and "available_outputs" not in previous:
        stock = opening_inventory(initial)
        if stock is not None:
            previous["available_outputs"] = stock
            previous_refs["available_outputs"] = "/initial/starting_stock"
    # Only explicit transition snapshots from these public state-prediction formats
    # guarantee that a missing object key is absent. Tool receipts are partial.
    complete_snapshots = family == "state_prediction"
    prior_observations = {}
    prior_obs_refs = {}
    inspection_evidence, inspection_refs = {}, {}
    for index, ident in enumerate(ids):
        raw = events[ident]
        ptr = child("", ident)
        step = raw if ident.startswith("step/") else {}
        if ident == "submitted":
            event = {"submitted": raw}
        elif ident == "end_action":
            event = raw if isinstance(raw, dict) else {"name": raw}
        else:
            event = step.get("action", {k: step[k] for k in step if k in INLINE_ACTION})
        if not isinstance(event, dict) or not event:
            raise ValueError(f"Unrecognized action at {case}/{ident}")
        state, obs, feedback, refs = {}, {}, {}, {}
        if "observation" in step:
            state, obs, feedback, refs = receipt_parts(step["observation"], layout, ptr + "/observation")
        before = previous.copy()
        before_refs = previous_refs.copy()
        if "before" in step:
            before = snapshot(step["before"])
            before_refs = {"snapshot": ptr + "/before"}
        if ident == "end_action" and "terminal_observation" in events:
            state = snapshot(events["terminal_observation"])
            refs["state"] = "/terminal_observation"
        if "after" in step:
            state = snapshot(step["after"])
            refs["state"] = ptr + "/after"
        if family == "multi_select" and instance.startswith(("MR", "OL")) and "points" in step:
            feedback["points"] = step["points"]
            refs["feedback/points"] = ptr + "/points"
        for k in ("feedback", "reward", "outcome"):
            if k in step:
                feedback[k] = step[k]
                refs["feedback/" + k] = child(ptr, k)
        if index == len(ids) - 1:
            for k in sorted(events.keys() & TERMINAL):
                if k in {"terminal_observation", "final_draft"}:
                    obs[k] = events[k]
                    refs["observations/" + k] = child("", k)
                else:
                    feedback["terminal." + k] = events[k]
                    refs["feedback/terminal." + k] = child("", k)
            if "end_action" in events and "end_action" not in ids:
                obs["automatic_end_action"] = events["end_action"]
                refs["observations/automatic_end_action"] = "/end_action"
        diff_before, diff_after = before.copy(), state.copy()
        operation = event.get("tool", event.get("name"))
        for field in READ_FIELDS.get(family, {}).get(operation, ()):
            if field in state:
                obs[field] = state[field]
                refs["observations/" + field] = refs["state/" + field]
                diff_before.pop(field, None)
                diff_after.pop(field)
        entries = diff(diff_before, diff_after, types=types,
                       before_complete=complete_snapshots and "before" in step,
                       after_complete=complete_snapshots and "after" in step) if (
                           diff_before or diff_after or "before" in step and "after" in step) else []
        condition = {"opening": opening, "state": before}
        if inspection_evidence and operation == "submit_report":
            condition["inspection_evidence"] = dict(inspection_evidence)
            before_refs["inspection_evidence"] = dict(inspection_refs)
        if prior_observations:
            condition["previous_observations"] = prior_observations
        unknown = set(step) - {"step", "action", "before", "after", "reward", "feedback", "outcome", "observation"} - INLINE_ACTION
        if "points" in feedback:
            unknown.discard("points")
        unmapped_paths = [child("", k) for k in unmapped] + [child(ptr, k) for k in sorted(unknown)]
        action_ref = ptr
        if "action" in step:
            action_ref = ptr + "/action"
        elif step:
            action_ref = {k: child(ptr, k) for k in event}
        yield {"schema": "public_action_v3", "family": family, "instance": instance, "case": case,
               "action_id": ident, "condition": condition, "event": event,
               "after_state": state, "state_diff": entries, "state_types": types,
               "complete_transition": complete_snapshots and "before" in step and "after" in step, "observations": obs, "feedback": feedback,
               "refs": {"event": action_ref, "before": before_refs, "opening": {k: child("", k) for k in opening},
                        "previous_observations": prior_obs_refs, "outcome": refs},
               "unmapped_paths": unmapped_paths}
        if family == "multi_select" and instance[:-2] == "PR" and operation == "inspect":
            receipt = obs.get("observation.evidence_id")
            if receipt is not None and "observation.check_id" in obs:
                inspection_evidence[receipt] = obs["observation.check_id"]
                inspection_refs[receipt] = {k: refs["observations/observation." + k]
                                            for k in ("check_id", "evidence_id")}
        previous = state
        previous_refs = {k: refs.get("state/" + k, refs.get("state")) for k in state}
        prior_observations = obs
        prior_obs_refs = {k: refs["observations/" + k] for k in obs}
