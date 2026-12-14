"""Project public dependency receipts without changing the v5 training buckets."""
import re

from .public_steps import initial_outputs


STATUSES = ("processing_completed", "candidate_void", "publication_accepted", "publication_rejected")


def inventory(member):
    """Return a known pre-call inventory, including the four public opening formats."""
    condition = member["condition"]
    state = condition.get("state", {})
    if "available_outputs" in state:
        return state["available_outputs"]
    if member["action_id"] != "step/1":
        return None
    initial = condition.get("opening", {}).get("initial", {})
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
    return initial_outputs({"action_id": "step/1", "condition": initial})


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
