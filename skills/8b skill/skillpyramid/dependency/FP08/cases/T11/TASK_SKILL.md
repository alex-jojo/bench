# Floor Slab Construction from Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using room boundaries derived from the assembled plan.

## Possible Strategies
1. Trace room boundaries from the assembled plan to define slab extents.
2. Use room boundaries to build floor slabs directly.
3. Validate all required outputs before final submission.

## Retrieved Lessons
- **Room Boundary Tracing**: `trace_rooms` must precede `build_floor_slabs` to define slab boundaries (dependency-fp08-r12).
- **Mandatory Output**: `build_floor_slabs` is required for publication; its absence invalidates the deliverable (dependency-fp08-r08).
- **Sequential Dependency**: Wall network and footprints are prerequisites for room tracing, but starting_stock may already satisfy these (dependency-fp08-r02).

## Execution Checklist
- **Check room_boundaries**: If not present, execute `trace_rooms` to identify enclosed rooms.
- **Check floor_slabs**: If not present, execute `build_floor_slabs` using room boundaries as input.
- **Validate inventory**: Ensure `floor_slabs` is in `available_outputs` before using `publish`.

## Cautions
- **Order dependency**: Always trace rooms before constructing slabs; skipping this step causes publication failure.
- **Resource constraints**: `build_floor_slabs` consumes 1 work unit (12 available), leaving sufficient units for submission.
- **Starting stock**: If `room_boundaries` are already in inventory, skip `trace_rooms` to save calls.

Current observations and environment feedback always override this skill.