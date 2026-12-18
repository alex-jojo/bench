# Deliver Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially processing wall footprints, extruding to solids, resolving door positions, and cutting openings using metric calibration.

## Possible Strategies
1. **Wall Footprint Construction**: Use `build_wall_footprints` to create wall footprints from source_sheets.
2. **Wall Extrusion**: Generate full-height wall solids via `extrude_walls` to prepare for openings.
3. **Door Position Resolution**: Locate openings using `resolve_door_positions` with west_metric calibration.
4. **Opening Cuts**: Execute `cut_openings` to finalize walls with openings.

## Retrieved Lessons
- **Wall Openings Workflow (dependency-fp01-r18)**: Confirms `resolve_door_positions` must precede `cut_openings` and requires wall_solids as input.
- **Wall Extrusion Requirement (dependency-fp01-r08)**: Emphasizes `extrude_walls` as prerequisite for openings, with strict sequential dependency.
- **Floor-Plan Completion (dependency-fp01-r19)**: Highlights need for calibrated fragments (west_metric) and sequential processing.

## Execution Checklist
1. **Confirm Inputs**: Ensure `source_sheets` and `west_metric` are in inventory.
2. **Build Wall Footprints**: Execute `build_wall_footprints` to generate wall footprints from source_sheets.
3. **Extrude Walls**: Run `extrude_walls` to create full-height wall solids (`wall_solids`).
4. **Resolve Door Positions**: Use `resolve_door_positions` with `west_metric` to determine opening locations.
5. **Cut Openings**: Apply `cut_openings` to walls_with_openings using resolved door positions.
6. **Verify Completion**: Confirm `walls_with_openings` is in inventory before using `publish`.

## Cautions
- **Calibration Dependency**: Requires `west_metric` for accurate door position resolution.
- **Sequential Integrity**: Skipping `extrude_walls` or `resolve_door_positions` will fail `cut_openings`.
- **Input Availability**: Ensure `source_sheets` are available for wall footprint construction; cannot reuse prior outputs.
- **Resource Limits**: Monitor remaining calls and work units, as each step consumes resources.

Current observations and environment feedback always override this skill.