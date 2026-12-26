# Construct Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by processing source_sheets and west_metric into walls_with_openings.

## Possible Strategies
1. **Build Wall Footprints**: Use `build_wall_footprints` on source_sheets to create wall footprints.
2. **Extrude Walls**: Generate full-height wall solids using `extrude_walls` from wall footprints.
3. **Resolve Door Positions**: Locate openings using `resolve_door_positions` with west_metric calibration.
4. **Cut Openings**: Apply scheduled openings to wall solids with `cut_openings`.

## Retrieved Lessons
- **dependency-fp11-r05**: Confirmed sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required for walls_with_openings.
- **dependency-fp11-r09**: Emphasizes necessity of `extrude_walls` and `cut_openings` for openings, with `resolve_door_positions` providing door_positions.
- **dependency-fp11-r18**: Validates workflow prioritizing wall construction before openings, though floor slabs are omitted here.

## Execution Checklist
1. **Confirm Inputs**: Ensure `source_sheets` and `west_metric` are in inventory.
2. **Build Wall Footprints**: Execute `build_wall_footprints` to produce `wall_footprints`.
3. **Extrude Walls**: Run `extrude_walls` using `wall_footprints` to generate `wall_solids`.
4. **Resolve Door Positions**: Use `resolve_door_positions` with `west_metric` to create `door_positions`.
5. **Cut Openings**: Apply `cut_openings` to `wall_solids` and `door_positions` to produce `walls_with_openings`.
6. **Inspect Inventory**: Verify `walls_with_openings` is available via `inspect`.
7. **Submit**: Use `publish` to deliver the final output.

## Cautions
- **Preprocessing Dependency**: All prior steps must succeed before cutting openings; no retries allowed.
- **Calibration Requirement**: `west_metric` must be calibrated and available in inventory.
- **Resource Limits**: Monitor work units (12 available) to avoid exceeding limits during extrusion or cutting.
- **No Parallelism**: Steps must follow strict order; skip any step risks invalidating subsequent operations.

Current observations and environment feedback always override this skill.