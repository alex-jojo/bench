# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls from a network, resolving door positions using axis data, and cutting openings.

## Possible Strategies
1. **Build Wall Footprints**: Since `wall_footprints` is not in the starting stock, use `build_wall_footprints` to generate it.
2. **Extrude Walls**: Use `extrude_walls` with `wall_footprints` (newly created) and `wall_network` (from starting stock) to produce `wall_solids`.
3. **Resolve Door Positions**: Leverage `split_axes` (from starting stock) to determine door positions via `resolve_door_positions`.
4. **Cut Openings**: Apply door positions to `wall_solids` using `cut_openings` to produce `walls_with_openings`.
5. **Publish**: Submit the final deliverable once `walls_with_openings` is confirmed in inventory.

## Retrieved Lessons
- **dependency-fp08-r06**: Prioritize axis processing (`split_intersections`, `extract_wall_axes`) and extrusion before openings. However, `split_axes` is already in starting stock, so `split_intersections` is skipped.
- **dependency-fp08-r18**: Confirms `resolve_door_positions` and `cut_openings` are mandatory for `walls_with_openings`. `build_floor_slabs` is omitted as it is not required for this task.
- **dependency-fp08-r16**: Validates the sequence `extrude_walls → resolve_door_positions → cut_openings` for achieving `walls_with_openings`.

## Execution Checklist
- **Check for `wall_footprints`**: If missing, execute `build_wall_footprints` (costs 1 work unit).
- **Extrude Walls**: Run `extrude_walls` only if `wall_footprints` (from `build_wall_footprints`) and `wall_network` (from starting stock) are present (costs 1 work unit).
- **Resolve Door Positions**: Use `resolve_door_positions` with `split_axes` (from starting stock) to generate `door_positions` (costs 1 work unit).
- **Cut Openings**: Apply `cut_openings` to `wall_solids` (from `extrude_walls`) and `door_positions` (from previous step) to produce `walls_with_openings` (costs 1 work unit).
- **Publish**: Call `publish` only when `walls_with_openings` is confirmed in inventory (costs 0 work units).

## Cautions
- **Work Unit Limit**: Ensure sufficient work units (12 available) for four operations (`build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`). Remaining work units: 8.
- **Dependency Checks**: Verify `wall_network` and `split_axes` are present in starting stock before proceeding.
- **No Room Tracing**: `trace_rooms` is omitted as it is not required for this task.
- **No Calibration Needed**: `metric_mosaic` and `assembled_plan` from starting stock bypass the need for `calibrate_mosaic` or `stitch_sheets`.

Current observations and environment feedback always override this skill.