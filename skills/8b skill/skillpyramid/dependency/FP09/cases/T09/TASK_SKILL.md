# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated drawing fragments, constructed floors and walls, and resolved door openings.

## Possible Strategies
1. **Fragment Integration**: Stitch east_metric with source_sheets to create an assembled_plan.
2. **Structural Foundation**: Build floor slabs using room boundaries derived from traced rooms.
3. **Wall Construction**: Extrude wall footprints into full-height solids, then resolve door positions and cut openings.
4. **Validation**: Confirm all required outputs (floor_slabs, walls_with_openings, assembled_plan) are present before submission.

## Retrieved Lessons
- **Sequential Processing**: Floor slabs must precede walls (dependency-fp09-r18), and door resolution requires wall_solids (dependency-fp09-r07).
- **Critical Dependencies**: Missing door_positions invalidates publication (dependency-fp09-r15); walls_with_openings is mandatory (dependency-fp09-r09).
- **Resource Management**: Avoid redundant operations to preserve work_units (dependency-fp09-r03).

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to combine source_sheets into `assembled_plan` (required for calibration).
2. **Calibrate Assembled Plan**: Execute `calibrate_mosaic` to align the assembled_plan (if not already calibrated).
3. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` for floor slab construction.
4. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.
5. **Extrude Walls**: Apply `extrude_walls` to generate `wall_solids` from wall footprints.
6. **Resolve Door Positions**: Call `resolve_door_positions` with `wall_solids` to produce `door_positions`.
7. **Cut Openings**: Use `cut_openings` with `door_positions` to create `walls_with_openings`.
8. **Verify Inventory**: Confirm `floor_slabs`, `walls_with_openings`, and `assembled_plan` are available.
9. **Submit Model**: Use `publish` only when all required outputs are confirmed in inventory.

## Cautions
- **No Repeats**: Avoid rebuilding floors or walls (single-use tools).
- **Order Sensitivity**: Door resolution must follow wall extrusion; missing `door_positions` invalidates submission.
- **Resource Limits**: Monitor remaining_calls (14) and work_units (12) to avoid premature exhaustion.
- **Calibration Dependency**: Ensure `assembled_plan` is calibrated before final publication.

Current observations and environment feedback always override this skill.