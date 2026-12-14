"""Share public dependency evidence across bucketing, induction and verification."""
from .public_steps import opening_inventory
from .state_diff import diff


STATUSES = ("processing_completed", "candidate_void", "publication_accepted", "publication_rejected")


def inventory(member):
    """Return a known pre-call inventory, including the four public opening formats."""
    condition = member["condition"]
    state = condition.get("state", {})
    if "available_outputs" in state:
        return state["available_outputs"]
    if member["action_id"] != "step/1":
        return None
    return opening_inventory(condition.get("opening", {}).get("initial", {}))


def with_opening_inventory(row):
    """Restore the first processing step when regrouping older public triples."""
    condition = row["condition"]
    if row["action_id"] != "step/1" or "available_outputs" in condition["state"]:
        return row
    stock = inventory(row)
    if stock is None:
        return row
    before = dict(condition["state"], available_outputs=stock)
    refs = dict(row["refs"]["before"], available_outputs="/initial/starting_stock")
    return dict(row, condition=dict(condition, state=before), refs=dict(row["refs"], before=refs),
                state_diff=diff(before, row["after_state"], types=row["state_types"]))


def bound_action(event, condition):
    """Share the current-order binding across L1 and L2, preserving other arguments."""
    args = event.get("arguments", {})
    order = condition.get("opening", {}).get("initial", {}).get("work_order_id")
    if isinstance(order, str) and order and args.get("work_order_id") == order:
        return dict(event, arguments=dict(args, work_order_id={"from": "opening.initial.work_order_id"}))
    return event


def operation_status(member):
    operation = member.get("observations", {}).get("operation")
    result = operation.get("status") if isinstance(operation, dict) else None
    if result not in STATUSES:
        raise ValueError(f"Missing or invalid operation.status for {member['case']}/{member['action_id']}")
    return result


def receipt(member):
    """Keep the immediate status separate from changes that require both snapshots."""
    before = inventory(member)
    after = member["after_state"].get("available_outputs")
    result = {"operation_status": operation_status(member)}
    if isinstance(before, list) and isinstance(after, list):
        result.update(added=sorted(set(after) - set(before)), removed=sorted(set(before) - set(after)))
    elif isinstance(after, list):
        result["after_snapshot"] = after
    return result


def pre_call(member, action):
    """Use the same inventory and tool facts for induction, prediction and review."""
    condition = member["condition"]
    state = dict(condition.get("state", {}))
    before = inventory(member)
    if before is not None:
        state["available_outputs"] = before
    initial = dict(condition.get("opening", {}).get("initial", {}))
    # The workshop repeats the entire catalog on every order. Keep the called tool.
    tools = initial.pop("tools", {})
    name = action.get("name")
    if isinstance(tools, dict) and name in tools:
        initial["tools"] = {name: tools[name]}
    return initial, state


def induction_member(member, event):
    """Keep source pointers in the archive and focus the prompt on public facts."""
    action = member.get("event", event)
    initial, state = pre_call(member, action)
    opening = dict(member["condition"].get("opening", {}), initial=initial)
    result = {k: v for k, v in member.items() if k != "refs"}
    result["condition"] = dict(member["condition"], opening=opening, state=state)
    result["immediate_effect"] = receipt(member)
    return result


def prediction_input(member, action):
    """Hide order identifiers while preserving the call's binding to the current order."""
    initial, before = pre_call(member, action)
    order = initial.pop("work_order_id", None)
    args = action.get("arguments", {})
    if order is not None:
        initial["work_order_id"] = "<current>"
        if "work_order_id" in args:
            binding = "<current>" if args["work_order_id"] == order else "<other>"
            action = dict(action, arguments=dict(args, work_order_id=binding))
    state = dict(opening={"initial": initial}, state=before)
    prior = member["condition"].get("previous_observations", {})
    if "observation.episode_completed_operations" in prior:
        state["previous_observations"] = {
            "observation.episode_completed_operations": prior["observation.episode_completed_operations"]}
    return dict(state=state, action=action)
