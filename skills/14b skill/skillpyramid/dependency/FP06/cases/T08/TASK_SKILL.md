# Floor-Slab Delivery Orchestration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Floor-plan model assembly focusing on delivering room-specific floor slabs through sequential processing of wall network construction and room boundary identification.

## Possible Strategies
1. Calibrate source sheets to create a unified metric reference
2. Extract and process wall axes to form connected wall network
3. Identify room boundaries from the wall network
4. Generate floor slabs for each enclosed space
5. Verify deliverable completeness before submission

## Retrieved Lessons
- Sequential execution of wall network creation and floor slab generation (floor-plan-model-assembly-composition)
- Direct delivery of enclosed floor slabs as final output (dependency-fp06-r19)
- Reuse of wall network for slab construction (dependency-fp06-r07)

## Execution Checklist
1. Confirm `assembled_plan` and `metric_mosaic` are in starting_stock
2. If missing, calibrate fragments:
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`
   - Use `stitch_sheets` to create `assembled_plan`
   - Use `calibrate_mosaic` to produce `metric_mosaic`
3. Extract wall geometry:
   - Use `extract_wall_axes` to produce `wall_axes`
   - Use `split_intersections` to produce `split_axes`
4. Construct wall network:
   - Use `weld_endpoints` to produce `wall_network`
5. Identify room boundaries:
   - Use `trace_rooms` to produce `room_boundaries`
6. Generate floor slabs:
   - Use `build_floor_slabs` (requires `room_boundaries` and `wall_network`)
7. Verify deliverable:
   - Use `inspect` to confirm `floor_slabs` is in inventory
8. Submit deliverable:
   - Use `publish` when `floor_slabs` is confirmed

## Cautions
- Must verify prior processing steps (calibration, assembly, wall network) are complete before slab generation
- Avoid repeating operations already in starting_stock
- Ensure room_boundaries are fully resolved before invoking build_floor_slabs
- Single-use processing: No step may be repeated once completed
- `publish` is blocked until all required artifacts are confirmed

Current observations and environment feedback always override this skill.