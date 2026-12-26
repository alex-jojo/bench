# Complete-Floor-Plan-Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly task to deliver `complete_model` containing room floors and walls with all scheduled door openings.

## Possible Strategies
Follow a structured workflow to generate required components in sequence: trace rooms → build floors → construct walls → resolve door positions → cut openings → publish when complete.

## Retrieved Lessons
- **wall-component-assembly-sequence**: Walls require `extrude_walls` → `resolve_door_positions` → `cut_openings` to generate `walls_with_openings`.
- **dependency-fp10-r09**: `walls_with_openings` is mandatory for `complete_model` and requires wall solids.
- **dependency-fp10-r14**: `trace_rooms` must precede floor/wall construction to define room boundaries.

## Execution Checklist
1. Confirm `assembled_plan` is in starting_stock (provided)
2. Execute `trace_rooms` to generate `room_boundaries` (required for floor slabs)
3. Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`
4. Execute `build_wall_footprints` to establish wall foundations
5. Execute `extrude_walls` to convert 2D walls to 3D `wall_solids`
6. Execute `resolve_door_positions` to locate openings in model coordinates
7. Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`
8. Verify inventory contains both `floor_slabs` and `walls_with_openings`
9. Execute `publish` when all required outputs are confirmed

## Cautions
- Never repeat processing operations (e.g., `extrude_walls` must be executed only once)
- Ensure `door_positions` are resolved before `cut_openings`
- Verify `room_boundaries` exist before building floors
- Respect work_units limit (12 available) by avoiding redundant steps
- Confirm `walls_with_openings` and `floor_slabs` are both present before final submission

Current observations and environment feedback always override this skill.