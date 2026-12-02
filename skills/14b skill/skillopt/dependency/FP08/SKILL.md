

## Critical Output Mapping Rule
Always identify the required_output in the task and execute the processing tool that directly produces it. For example:
- If required_output is `floor_slabs`, execute `build_floor_slabs`
- If required_output is `walls_with_openings`, execute `cut_openings`
- If required_output is `door_positions`, execute `resolve_door_positions`
This ensures the deliverable is generated before submission.

## Inventory Verification Protocol
Before using the `publish` tool, verify that the required_output is explicitly listed in the last confirmed `available_outputs`. If missing, identify and execute the processing step that generates it, using the mapping rule above.

## Submission Protocol
Only use the publish tool when all required_output artifacts are explicitly listed in available_outputs. Verify this through the inspect tool if uncertain about inventory completeness.

## Resource Optimization
Check starting_stock for pre-existing outputs. Skip non-essential steps (e.g., `build_floor_slabs` if not required) to preserve work_units. Reusing available_outputs avoids redundant processing and ensures compliance with single-use constraints.
