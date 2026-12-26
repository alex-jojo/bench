# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room using the assembled plan and source sheets as starting inputs.

## Possible Strategies
1. Confirm the availability of `assembled_plan` and `source_sheets` from starting_stock.
2. Execute `build_floor_slabs` to generate the required `floor_slabs` output.
3. Verify the presence of `floor_slabs` in the inventory.
4. Use the `publish` tool to submit the deliverable once all requirements are met.

## Retrieved Lessons
- **dependency-fp10-r03**: Requires `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` for slab construction. However, since `assembled_plan` is already in starting_stock, these steps may be redundant if room boundaries are pre-identified.
- **dependency-fp10-r11**: Emphasizes `weld_endpoints → trace_rooms → build_floor_slabs` as a validated sequence. If `assembled_plan` lacks room boundaries, `trace_rooms` must be executed first.
- **dependency-fp10-r19**: Highlights the necessity of `build_floor_slabs` after foundational wall and door operations. However, since the target is only floor slabs, intermediate wall steps are omitted unless required by the environment.

## Execution Checklist
- **Confirm Inputs**: Use `inspect` to verify `assembled_plan` and `source_sheets` are available in the inventory.
- **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`. This step requires `assembled_plan` to identify room boundaries.
- **Verify Output**: Check that `floor_slabs` is present in the inventory after execution.
- **Submit Deliverable**: Call `publish` only when `floor_slabs` is confirmed and all resources are sufficient (work_units ≥ 1).

## Cautions
- **Missing Inputs**: If `assembled_plan` lacks room boundaries, `trace_rooms` must be executed before `build_floor_slabs` to avoid invalid operations.
- **Resource Limits**: Ensure `work_units` ≥ 1 before calling `build_floor_slabs`. If insufficient, prioritize resource allocation.
- **No Redundant Steps**: Avoid repeating `split_intersections` or `weld_endpoints` if `assembled_plan` already includes structural data.
- **Submission Condition**: `publish` is only valid when `floor_slabs` is confirmed and no prior steps have failed.

Current observations and environment feedback always override this skill.