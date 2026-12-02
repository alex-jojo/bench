# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using an assembled plan and source sheets, ensuring compliance with the required deliverable of `floor_slabs`.

## Possible Strategies
1. Trace room boundaries from the assembled plan to define spatial constraints
2. Execute floor slab construction using the traced boundaries
3. Verify completion before final submission

## Retrieved Lessons
- **Sequential workflow**: Must follow tracing rooms before slab construction (from `sequential-floor-plan-assembly`)
- **Critical final step**: `build_floor_slabs` is required before publication (from `dependency-fp02-r15`)
- **Model completeness**: Floor slabs are essential for final deliverables (from `dependency-fp02-r08`)
- **Order dependency**: Slab construction requires defined room boundaries (from `dependency-fp02-r02`)

## Execution Checklist
- [ ] Confirm `assembled_plan` is available in inventory
- [ ] Execute `trace_rooms` to generate `room_boundaries`
- [ ] Verify `room_boundaries` exists in available_outputs
- [ ] Call `build_floor_slabs` using `room_boundaries` as input
- [ ] Confirm `floor_slabs` appears in available_outputs
- [ ] Use `publish` tool only when `floor_slabs` is confirmed in inventory

## Cautions
- Requires proper calibration of `assembled_plan` for accurate room tracing
- Ensure sufficient work units (12 available) for slab construction
- Do not skip `trace_rooms` - missing room boundaries will prevent slab creation
- Verify all required outputs are present before submission to avoid rejection
- Monitor remaining calls (14 available) to avoid exceeding limits

Current observations and environment feedback always override this skill.