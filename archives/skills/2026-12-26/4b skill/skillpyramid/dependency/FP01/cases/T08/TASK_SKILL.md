# Build Floor Slabs with Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using calibrated drawing fragments, wall networks, and room boundaries.

## Possible Strategies
1. Calibrate east and west fragments to create metric references.
2. Stitch fragments into a unified plan.
3. Trace rooms to define boundaries using wall networks.
4. Build slabs directly from room boundaries.

## Retrieved Lessons
- **Room Boundaries and Wall Network**: `build_floor_slabs` requires `room_boundaries` and `wall_network` (dependency-fp01-r02).
- **Sequential Tool Application**: Tools must be applied in order to avoid missing dependencies (building-floor-plan-model).
- **Required Outputs**: `floor_slabs` is only produced by `build_floor_slabs` (dependency-fp01-r06).

## Execution Checklist
1. **Calibrate Fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`.
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from calibrated fragments.
3. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes`.
4. **Split Intersections**: Use `split_intersections` to generate `split_axes`.
5. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.
6. **Trace Rooms**: Run `trace_rooms` with `wall_network` and `split_axes` to get `room_boundaries`.
7. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`.
8. **Publish**: Confirm `floor_slabs` is in inventory and call `publish`.

## Cautions
- Missing `room_boundaries` or `wall_network` voids the order; ensure all prior steps are complete.
- `build_floor_slabs` is the only tool producing `floor_slabs`; do not attempt alternative methods.
- Reusing completed tools (e.g., `calibrate_east_sheet`) is invalid if already executed.
- If `floor_slabs` is missing, explicitly call `build_floor_slabs` after confirming `room_boundaries`.

Current observations and environment feedback always override this skill.