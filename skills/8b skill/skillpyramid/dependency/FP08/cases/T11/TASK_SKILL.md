# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled plan and source sheets as foundational inputs.

## Possible Strategies
1. Use the assembled_plan to trace room boundaries via `trace_rooms`
2. Build floor slabs using `build_floor_slabs` after confirming room boundaries
3. Verify all prerequisites are complete before submission

## Retrieved Lessons
- **Room Boundaries First**: `trace_rooms` must complete successfully before `build_floor_slabs` (dependency-fp08-r08)
- **Assembled Plan Dependency**: `assembled_plan` is foundational for slab creation (dependency-fp08-r12)
- **Required Output**: `floor_slabs` must be explicitly generated for task success (dependency-fp08-r03)

## Execution Checklist
- [ ] Confirm `assembled_plan` is in inventory (starting stock)
- [ ] Execute `trace_rooms` to identify room boundaries
- [ ] Verify `room_boundaries` output is available
- [ ] Run `build_floor_slabs` using traced room data
- [ ] Confirm `floor_slabs` is in inventory
- [ ] Use `inspect` to verify all required outputs are present
- [ ] Execute `publish` when all artifacts are confirmed

## Cautions
- Missing room boundaries will invalidate slab construction
- Ensure `assembled_plan` is present before tracing rooms
- Do not attempt submission without confirmed `floor_slabs`
- Verify all prerequisites are complete before finalizing

Current observations and environment feedback always override this skill.