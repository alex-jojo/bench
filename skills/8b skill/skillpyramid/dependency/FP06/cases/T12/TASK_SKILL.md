# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with integrated walls, floors, and door openings using existing plan components and sequential processing.

## Possible Strategies
1. Reuse the wall-preparation-sequence to create walls_with_openings, wall_network, and door_positions
2. Trace rooms to identify boundaries for floor slab creation
3. Build floor slabs using room boundaries
4. Finalize with publication once all required outputs are available

## Retrieved Lessons
- wall-preparation-sequence provides foundational wall structures and door positioning
- dependency-fp06-r10 confirms floor slabs must follow wall preparation
- dependency-fp06-r14 establishes sequential processing order for model assembly

## Execution Checklist
- Confirm `assembled_plan` and `metric_mosaic` are available in inventory
- Execute `wall-preparation-sequence` to produce:
  - walls_with_openings (requires wall_axes and split_axes)
  - wall_network (from welded endpoints)
  - door_positions (for opening placement)
- Run `trace_rooms` to generate `room_boundaries`
- Execute `build_floor_slabs` using room boundaries
- Verify all required outputs (floor_slabs, walls_with_openings, room_boundaries) are present
- Use `publish` to finalize `complete_model` when all artifacts are available

## Cautions
- Do not repeat completed operations like wall-preparation-sequence
- Ensure `assembled_plan` and `metric_mosaic` are present before processing
- Monitor work_units (12 available) and remaining_calls (14)
- Avoid missing inputs like `wall_solids` that could block subsequent steps
- Calibration tools (calibrate_east_sheet, calibrate_west_sheet) are not required in this workflow

Current observations and environment feedback always override this skill.