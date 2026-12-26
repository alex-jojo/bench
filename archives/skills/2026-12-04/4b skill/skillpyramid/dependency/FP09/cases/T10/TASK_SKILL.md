# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated fragments, wall axes, and wall networks.

## Possible Strategies
1. Calibrate east and west fragments to establish a unified coordinate system.
2. Stitch fragments into an assembled plan for alignment.
3. Extract and split wall axes to define wall intersections.
4. Extrude walls into full-height solids using the wall network.
5. Cut scheduled openings in walls using calibrated metrics.
6. Resolve door positions relative to the model's coordinate system.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Emphasizes sequential processing of fragments, axes, and walls to generate accurate door positions.
- **dependency-fp09-r14**: Confirms that `split_intersections` and `weld_endpoints` must precede `resolve_door_positions` for accurate positioning.
- **dependency-fp09-r12**: Validates that `resolve_door_positions` requires `wall_network` and `assembled_plan` from prior steps.

## Execution Checklist
1. **Calibrate fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.
2. **Stitch sheets**: Use `stitch_sheets` to register fragments in a common frame.
3. **Extract axes**: Execute `extract_wall_axes` to identify wall boundaries.
4. **Split intersections**: Run `split_intersections` to define wall junctions.
5. **Weld endpoints**: Use `weld_endpoints` to create a coherent wall network.
6. **Extrude walls**: Generate full-height walls via `extrude_walls`.
7. **Cut openings**: Apply `cut_openings` to schedule door locations.
8. **Resolve doors**: Call `resolve_door_positions` to map openings to model coordinates.
9. **Publish**: Use `publish` only when `door_positions` is confirmed in `available_outputs`.

## Cautions
- Ensure all prior steps (e.g., `split_intersections`, `weld_endpoints`) are completed before resolving door positions.
- Missing intermediate outputs (e.g., `wall_network`, `assembled_plan`) invalidate the final deliverable.
- Processing steps are single-use; repeating or skipping them voids the candidate.
- Verify that `door_positions` is confirmed in `available_outputs` before calling `publish`.