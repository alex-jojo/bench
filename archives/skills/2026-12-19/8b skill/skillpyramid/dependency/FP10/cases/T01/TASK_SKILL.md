# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors and walls that include all scheduled door openings, ensuring all required outputs are available for submission.

## Possible Strategies
1. Generate wall footprints from source sheets
2. Extrude footprints into wall solids
3. Resolve door positions in model coordinates
4. Cut openings in wall solids using door positions
5. Construct floor slabs for all rooms
6. Calibrate assembled drawing fragments
7. Submit complete model with all components

## Retrieved Lessons
- **Extrude-and-Cut Sequence**: Walls must be extruded before openings are cut (from `extrude-and-cut`)
- **Prerequisite Ordering**: Wall extrusion must precede opening cuts (from `extrude-walls-before-cut-openings`)
- **Floor Slab Dependency**: Floor slabs require wall solids as input (from `dependency-fp10-r04`)
- **Calibration Requirement**: Assembled plan fragments need calibration for geometric consistency (from `dependency-fp10-r10`)

## Execution Checklist
1. **Verify Starting Stock**: Confirm `source_sheets` is available (from task instruction)
2. **Build Wall Footprints**: Use `build_wall_footprints` to create `wall_footprints`
3. **Resolve Door Positions**: Execute `resolve_door_positions` to get `door_positions`
4. **Extrude Walls**: Apply `extrude_walls` with `wall_footprints` to produce `wall_solids`
5. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` for `walls_with_openings`
6. **Build Floor Slabs**: Run `build_floor_slabs` with `room_boundaries` (derived from `trace_rooms`)
7. **Calibrate Assembled Plan**: Use `calibrate_mosaic` with `assembled_plan` and `metric_mosaic`
8. **Final Inspection**: Check for `floor_slabs`, `walls_with_openings`, and `assembled_plan` in `available_outputs`
9. **Submit Model**: Use `publish` when all required outputs are confirmed

## Cautions
- **Order Dependency**: Wall extrusion (`extrude_walls`) must precede opening cuts (`cut_openings`)
- **Prerequisite Checks**: Ensure `wall_footprints` and `door_positions` exist before extrusion/cutting
- **Calibration Requirement**: `metric_mosaic` must be validated before final submission
- **Submission Condition**: `publish` only valid when all components (floors, walls, plan) are complete
- **Resource Limits**: Monitor work units (12 available) and remaining calls (14)