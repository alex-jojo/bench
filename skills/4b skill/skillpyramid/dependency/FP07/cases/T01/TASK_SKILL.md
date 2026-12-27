# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings by calibrating fragments, stitching sheets, constructing walls/floors, resolving door positions, and validating outputs before publication.

## Possible Strategies
1. Calibrate east and west fragments for metric alignment.
2. Stitch fragments into a unified plan.
3. Construct wall solids and floor slabs using room boundaries.
4. Resolve door openings in model coordinates using wall axes and room boundaries.
5. Cut openings in wall solids to finalize door placements.
6. Validate all artifacts before publication.

## Retrieved Lessons
- **Calibration**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments (from `floor-plan-model-orchestration`).
- **Fragment Assembly**: Stitch sheets with `stitch_sheets` to create `assembled_plan` (from `floor-plan-model-orchestration`).
- **Door Positioning**: Use `resolve_door_positions` to locate openings in model coordinates (from `resolve-door-positions`).

## Execution Checklist
1. **Calibrate Fragments**:
   - Run `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`.
2. **Stitch Sheets**:
   - Use `stitch_sheets` to create `assembled_plan` from fragments.
3. **Construct Walls and Floors**:
   - Extract wall axes with `extract_wall_axes` and split intersections with `split_intersections`.
   - Weld endpoints into a wall network with `weld_endpoints`.
   - Trace room boundaries with `trace_rooms` to generate `room_boundaries`.
   - Build wall footprints with `build_wall_footprints` and extrude walls with `extrude_walls` to create `wall_solids`.
   - Build floor slabs with `build_floor_slabs` using `room_boundaries`.
4. **Resolve Door Positions**:
   - Use `resolve_door_positions` to generate `door_positions` (requires `wall_axes`, `split_axes`, `wall_network`, and `room_boundaries`).
5. **Cut Openings**:
   - Apply `cut_openings` to `wall_solids` using `door_positions` to create `walls_with_openings`.
6. **Validate and Publish**:
   - Confirm `assembled_plan`, `walls_with_openings`, and `floor_slabs` are in confirmed inventory.
   - Run `publish` to deliver `complete_model`.

## Cautions
- **Single-Use Processing**: Do not repeat calibration steps (e.g., `calibrate_east_sheet` is irreversible).
- **Order Dependency**: Ensure `wall_axes` and `room_boundaries` are resolved before `resolve_door_positions`.
- **Publication Requirements**: All artifacts (`assembled_plan`, `walls_with_openings`, `floor_slabs`) must be confirmed in inventory before `publish`.
- **Missing Inputs**: If `wall_axes` or `room_boundaries` are missing, the `resolve_door_positions` step will fail.
- **Resource Constraints**: Monitor work units and remaining calls to avoid exceeding limits.

Current observations and environment feedback always override this skill.