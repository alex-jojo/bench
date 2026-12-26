# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated room floors, walls, and all scheduled door openings using sequential processing of source sheets and structural elements.

## Possible Strategies
1. Assemble source sheets into a common coordinate system using `stitch_sheets` (from starting_stock)
2. Calibrate fragments with `metric_mosaic` (from starting_stock) to align all elements
3. Trace room boundaries using `trace_rooms` after ensuring wall network coherence
4. Build wall footprints (`build_wall_footprints`) before extruding to full height (`extrude_walls`)
5. Resolve door positions (`resolve_door_positions`) using room boundaries
6. Cut openings in wall solids (`cut_openings`) after door positions are resolved
7. Construct floor slabs (`build_floor_slabs`) as the final structural component

## Retrieved Lessons
- **Critical Output Dependency**: `floor_slabs` and `walls_with_openings` are mandatory for publication (dependency-fp04-r18)
- **Sequential Processing**: `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` (dependency-fp04-r16)
- **Calibration Prerequisite**: `metric_mosaic` (from starting_stock) enables room tracing and door positioning (dependency-fp04-r01)
- **Failure Mode**: Missing any required output invalidates the complete_model deliverable (dependency-fp04-r18)

## Execution Checklist
- Confirm `assembled_plan` and `metric_mosaic` are available from starting_stock
- Execute `trace_rooms` only after `split_intersections` → `weld_endpoints` → `extract_wall_axes`
- Verify `room_boundaries` exists before using `resolve_door_positions`
- Ensure `wall_solids` are available before running `cut_openings`
- Confirm `floor_slabs` are constructed before final publication
- Validate all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`, `assembled_plan`) are in inventory
- Use `publish` only when all artifacts are confirmed

## Cautions
- Missing `floor_slabs` or `walls_with_openings` will invalidate publication
- Repeating completed processing steps (e.g., `extrude_walls`) is prohibited
- Door positions must be resolved before cutting openings
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are assumed complete via starting_stock
- The sequence `build_wall_footprints` → `extrude_walls` is critical for wall solids creation

Current observations and environment feedback always override this skill.