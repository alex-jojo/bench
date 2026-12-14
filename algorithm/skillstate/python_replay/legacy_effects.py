"""Effect semantics for previously exported v1 and v2 bucket inputs."""
from .public_steps import initial_outputs


def field_effect(name, condition, outcome):
    if name not in outcome or outcome[name] is None:
        return {"kind": "missing_after"}
    after = outcome[name]
    if name in {"correct", "reward", "error", "ok"}:
        return {"kind": "feedback", "value": after}
    if name == "colors":
        before = condition.get(name)
        if before is None:
            return {"kind": "missing_before"}
        if not (isinstance(before, str) and isinstance(after, str) and before
                and len(before) == len(after) and set(before + after) <= {"0", "1"}):
            raise ValueError("Expected equal-length bit strings for colors")
        changes = [{"position_1based": pos, "from": old, "to": new}
                   for pos, (old, new) in enumerate(zip(before, after), 1) if old != new]
        return {"kind": "position_diff", "changes": changes}
    if name == "available_outputs":
        before = condition.get("previously_observed_outputs")
        if before is None:
            return {"kind": "missing_before"}
        if not all(isinstance(v, list) and all(isinstance(x, str) for x in v)
                   for v in (before, after)):
            raise ValueError("Expected lists of output names for available_outputs")
        return {"kind": "set_diff", "added": sorted(set(after) - set(before)),
                "removed": sorted(set(before) - set(after))}
    raise ValueError(f"No defined effect semantics for {name!r}")


def observed_effect(row, *, legacy=False):
    outcome = row["outcome"]
    fields = sorted(set(outcome) | set(row["missing_outcome_fields"]))
    condition = row["condition"]
    if not legacy and ("available_outputs" in fields or "starting_stock" in condition):
        action = row["event"].get("name")
        effects = {k: field_effect(k, condition, outcome) for k in fields if k != "available_outputs"}
        if action in {"finish_work_order", "deliver"}:
            result = row.get("terminal_result") or {}
            feedback = {k: result[k] for k in ("task_success", "correct_submission")
                        if isinstance(result.get(k), bool)}
            effects["terminal_result"] = ({"kind": "terminal_feedback", "value": feedback}
                                          if feedback else {"kind": "terminal_action"})
        else:
            after = outcome.get("available_outputs")
            before = condition.get("previously_observed_outputs")
            if before is None:
                before = initial_outputs(row)
            if after is None:
                effect = {"kind": "observation_unreported"}
            elif action == "inspect":
                effect = {"kind": "read_observation", "value": after}
            elif before is None:
                effect = {"kind": "state_snapshot", "value": after}
            else:
                effect = field_effect("available_outputs", {"previously_observed_outputs": before}, outcome)
            effects["available_outputs"] = effect
        return effects
    if not fields:
        raise ValueError("No projected outcome field was identified")
    return {name: field_effect(name, row["condition"], outcome) for name in fields}
