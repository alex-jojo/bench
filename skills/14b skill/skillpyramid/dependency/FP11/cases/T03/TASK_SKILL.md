# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs (`floor_slabs`) for all enclosed rooms using pre-assembled structural data while adhering to inventory constraints.

## Possible Strategies
Leverage pre-assembled components (`assembled_plan`, `wall_network`) to trace room boundaries and generate slabs in a single workflow step, avoiding redundant calibration or stitching operations.

## Retrieved Lessons
- **floor-plan-model-assembly-workflow**: Confirmed that `trace_rooms` requires a complete `wall_network` (already in starting_stock).
- **dependency-fp11-r01**: Validated that `trace_rooms` → `build_floor_slabs` is a direct sequence when room boundaries are inferred from pre-processed wall networks.
- **dependency-fp11-r11**: Confirmed `resolve_door_positions` is irrelevant to floor slab delivery and should be avoided.

## Execution Checklist
1. **Verify Inventory**: Use `inspect` to confirm presence of `wall_network` and `assembled_plan` in starting_stock.
2. **Trace Room Boundaries**: Execute `trace_rooms` to generate `room_boundaries` (prerequisite for slab generation).
3. **Generate Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` as input.
4. **Confirm Output**: Ensure `floor_slabs` appears in confirmed inventory.
5. **Final Submission**: Use `publish` only when `floor_slabs` is confirmed.

## Cautions
- Skip calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching (`stitch_sheets`) as they are not required when `assembled_plan` and `wall_network` are already present.
- Avoid `resolve_door_positions` as it is unrelated to floor slab delivery and voids the candidate.
- Do not repeat `trace_rooms` or `build_floor_slabs` as they are single-use operations.

Current observations and environment feedback always override this skill.