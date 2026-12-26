# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by first identifying room boundaries and generating wall footprints, then producing the required `floor_slabs` deliverable.

## Possible Strategies
1. Use `assembled_plan` to trace room boundaries via `trace_rooms`
2. Generate wall footprints using `build_wall_footprints` from room boundaries
3. Construct floor slabs using `build_floor_slabs` with both spatial definitions
4. Finalize with `publish` once all requirements are met

## Retrieved Lessons
- **Mandatory Final Step**: `build_floor_slabs` must occur before `publish` (dependency-fp07-r15)
- **Dependency Chain**: Requires `trace_rooms` → `build_wall_footprints` → `build_floor_slabs` (dependency-fp07-r01)
- **Critical Inputs**: Requires `room_boundaries` and `wall_footprints` for valid slab construction (dependency-fp07-r13)

## Execution Checklist
1. **Confirm Inputs**: Ensure `assembled_plan` is available (starting stock includes this)
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries`
3. **Build Wall Footprints**: Use `build_wall_footprints` with `room_boundaries` to create `wall_footprints`
4. **Construct Floor Slabs**: Run `build_floor_slabs` using both `room_boundaries` and `wall_footprints`
5. **Verify Completion**: Confirm `floor_slabs` is in inventory
6. **Submit Deliverable**: Use `publish` to finalize work order

## Cautions
- Missing `room_boundaries` or `wall_footprints` will block slab construction
- `build_floor_slabs` is single-use and cannot be reapplied
- Must complete all prior steps before attempting `publish`
- Starting stock lacks `wall_footprints` and `room_boundaries`, requiring full dependency chain

Current observations and environment feedback always override this skill.