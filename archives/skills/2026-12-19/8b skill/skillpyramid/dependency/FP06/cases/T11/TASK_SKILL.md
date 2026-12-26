# Deliver Room Floors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by tracing room boundaries and constructing slabs.

## Possible Strategies
1. Trace room boundaries from the assembled plan to define room extents.
2. Build floor slabs using the identified room boundaries.
3. Verify the completion of floor slabs before final submission.

## Retrieved Lessons
- **Mandatory Floor Slab Construction** (dependency-fp06-r03): `build_floor_slabs` must be executed after wall preparation (e.g., `extrude_walls`, `cut_openings`) and before publication. However, this task focuses solely on floor slabs, so wall preparation steps may be omitted unless required by the environment.
- **Floor Slab Construction Workflow** (dependency-fp06-r12): `build_floor_slabs` requires `room_boundaries` as a prerequisite. This confirms that tracing rooms is essential.
- **Floor Slab Dependency** (dependency-fp06-r15): Floor slabs must be constructed after wall solids and openings are prepared. However, this task may not require full wall preparation, so this step may be adjusted based on inventory.
- **Room Boundaries Requirement** (dependency-fp06-r19): `room_boundaries` is a prerequisite for `build_floor_slabs`. This confirms that tracing rooms is critical.

## Execution Checklist
- **Check for room_boundaries**: If not present, execute `trace_rooms` to identify enclosed rooms.
- **Build floor slabs**: Use `build_floor_slabs` once room boundaries are confirmed.
- **Verify output**: Use `inspect` to ensure `floor_slabs` is in the inventory.
- **Submit deliverable**: Use `publish` only when `floor_slabs` is confirmed and all required steps are completed.

## Cautions
- Assumes `assembled_plan` contains spatial data for room tracing.
- If `room_boundaries` is missing, `trace_rooms` must be executed before `build_floor_slabs`.
- Avoid redundant steps like `extrude_walls` or `cut_openings` unless explicitly required by the environment.
- Ensure `floor_slabs` is the only required output; omit steps unrelated to floor construction.

Current observations and environment feedback always override this skill.