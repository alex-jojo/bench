# Floor Slab Delivery for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for all enclosed rooms by tracing room boundaries, validating door position dependencies, and executing explicit construction.

## Possible Strategies
1. Use `trace_rooms` to identify room boundaries from source sheets.
2. Validate door position prerequisites using `resolve_door_positions` with `wall_solids` and `assembled_plan`.
3. Execute `build_floor_slabs` after confirming all dependencies are met.
4. Publish `floor_slabs` once confirmed in inventory.

## Retrieved Lessons
- **dependency-fp06-r02**: Requires sequential processing of wall axes, intersections, and footprints before room tracing.
- **dependency-fp06-r15**: Mandates validation of `wall_solids` and `door_positions` before slab construction.
- **dependency-fp06-r19**: Explicitly requires `build_floor_slabs` tool execution to produce deliverable.

## Execution Checklist
- **Confirm `room_boundaries` exists**: Execute `trace_rooms` if missing.  
- **Validate door prerequisites**:  
  - Ensure `wall_solids` (via `extrude_walls`) and `assembled_plan` (via `stitch_sheets`) are present.  
  - Execute `resolve_door_positions` to generate `door_positions`.  
- **Construct floor slabs**:  
  - Run `build_floor_slabs` only after `room_boundaries` and `door_positions` are confirmed.  
- **Finalize delivery**:  
  - Use `publish` only when `floor_slabs` is in inventory.  

## Cautions
- Fails if `room_boundaries`, `wall_solids`, or `assembled_plan` are missing.  
- Avoid redundant steps: `build_floor_slabs` must be executed explicitly.  
- Ensure `door_positions` is validated before slab construction to prevent irreversible failures.  

Current observations and environment feedback always override this skill.