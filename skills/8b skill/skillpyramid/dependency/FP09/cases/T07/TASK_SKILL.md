# Generate Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `walls_with_openings` by extruding wall footprints, resolving door positions using calibration data, and cutting openings in wall solids.

## Possible Strategies
1. **Build Wall Footprints**: Use `build_wall_footprints` on `source_sheets` to create foundational wall structures.
2. **Extrude Walls**: Apply `extrude_walls` to generate full-height `wall_solids` from the wall footprints.
3. **Resolve Door Positions**: Use `resolve_door_positions` with `west_metric` calibration data to determine opening locations (already present in starting stock).
4. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.

## Retrieved Lessons
- **wall-openings-workflow**: Extrusion and cutting workflow requires `wall_network` and `door_positions`. Since `door_positions` are pre-existing, skip redundant resolution.
- **dependency-fp09-r09**: Leverage pre-existing `door_positions` and `west_metric` for calibration without recalibration steps.
- **dependency-fp09-r14**: Preprocess `wall_network` via `build_wall_footprints` and `extrude_walls` before cutting.

## Execution Checklist
- **Confirm Inputs**: Ensure `source_sheets` and `west_metric` are in inventory.
- **Build Wall Footprints**: Execute `build_wall_footprints` to generate foundational walls.
- **Extrude Walls**: Run `extrude_walls` on output to create `wall_solids`.
- **Cut Openings**: Use `cut_openings` with `wall_solids` and pre-existing `door_positions` to produce `walls_with_openings`.
- **Verify Output**: Confirm `walls_with_openings` appears in `available_outputs` before submission.

## Cautions
- **Resource Limits**: Ensure sufficient work units (12 available) for extrusion and cutting.
- **Prerequisite Checks**: Do not skip `build_wall_footprints` if `wall_network` is missing.
- **Submission**: Use `publish` only when `walls_with_openings` is confirmed in inventory and remaining calls (14) are sufficient.