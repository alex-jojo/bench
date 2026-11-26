"""Render the checksummed public workshop histories in the live report protocol."""
from copy import deepcopy

from .core import OUTPUTS, TOOLS, expand_initial


def report_history(record):
    if "target_code" not in record.get("initial", {}):
        return record
    row = deepcopy(record)
    initial = row["initial"]
    row["initial"] = expand_initial(initial)
    ready = {"output:" + TOOLS[n] for n, label in OUTPUTS.items()
             if label + " is already present" in initial["starting_stock"]}
    completed = []
    cause = None
    earned = 0
    for step in row["steps"]:
        earned += step["reward"]
        old = step["observation"]
        status = old["operation"]["status"]
        state = old["observation"]
        name = step["action"]["name"]
        public = {"work_order_id": state["work_order_id"], "candidate_voided": old["operation"]["irreversible_failure"],
                  "work_units": state["resources"]["work_units"], "remaining_calls": state["remaining_calls"]}
        if status == "stage_completed":
            ready.add("output:" + name)
            completed.append(name)
        if status in ("stage_completed", "inspected_no_change"):
            public["available_outputs"] = sorted(ready)
        if status == "inspected_no_change":
            public["episode_completed_operations"] = completed.copy()
        if status == "irreversible_processing_defect":
            cause = "reprocessing_completed_stage" if "output:" + name in ready else "missing_processing_prerequisite"
        elif status == "final_acceptance_rejected":
            cause = "publication_rejected"
        if old["work_order_ended"] and not row["terminal"]["task_success"] and cause is None:
            cause = "call_budget_exhausted"
        status = {"stage_completed": "processing_completed", "accepted_final_product": "publication_accepted",
                  "final_acceptance_rejected": "publication_rejected", "irreversible_processing_defect": "candidate_void",
                  "inspected_no_change": "inspected", "unavailable_tool_no_processing": "unavailable_tool",
                  "invalid_arguments_no_processing": "invalid_action_format" if "format_error" in old else "invalid_arguments",
                  "resource_limit_no_processing": "no_work_units", "invalid_tool_no_processing": "unavailable_tool"}[status]
        receipt = {"operation": {"status": status, "irreversible_failure": public["candidate_voided"]},
                   "work_order_ended": old["work_order_ended"], "observation": public,
                   "process_score": earned / (row["terminal"]["new_required_outputs_total"] + 1)}
        if "format_error" in old:
            receipt["format_error"] = old["format_error"]
        step["observation"] = receipt
    row["terminal"]["terminal_cause"] = cause
    row["terminal"]["work_units_spent"] = initial["resources"]["work_units"] - row["steps"][-1]["observation"]["observation"]["work_units"]
    return row
