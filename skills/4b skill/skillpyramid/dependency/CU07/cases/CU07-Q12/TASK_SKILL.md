# Confirm and Submit Preview/Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify the readiness of Preview and Print components and submit the workstation when both are confirmed as ready.

## Possible Strategies
1. **Inspect Current State**: Confirm that `preview_ready` and `print_ready` are already present in `available_outputs` (as per starting_stock).
2. **Submit Installation**: Execute `submit_installation` once both required outputs are verified.

## Retrieved Lessons
- **dependency-cu07-cu07-r01**: Confirms that `preview_ready` and `print_ready` are already supplied and do not require additional installations.
- **dependency-cu07-cu07-r06**: Verifies that `preview_ready` and `print_ready` are part of the initial starting_stock and do not depend on other components.
- **dependency-cu07-cu07-r17**: Ensures no missing prerequisites exist for `preview_ready` or `print_ready`, as they are already in the supplied image.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are present in `available_outputs`.
2. **Submit Installation**: If both outputs are confirmed, execute `submit_installation` to finalize the work order.

## Cautions
- **No Redundant Installations**: Avoid installing `preview` or `print` again, as they are already ready.
- **No Missing Prerequisites**: Ensure no prerequisites for `preview_ready` or `print_ready` are missing (they are already satisfied by the starting_stock).
- **Immediate Submission**: Submit as soon as both outputs are confirmed to avoid unnecessary calls.

Current observations and environment feedback always override this skill.