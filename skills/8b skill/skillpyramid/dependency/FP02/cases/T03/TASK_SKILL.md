# Build Floor Slabs from Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using an existing architectural plan with wall network and room boundaries.

## Possible Strategies
1. Trace room boundaries from the wall network to define spatial constraints
2. Execute floor slab construction using the traced room boundaries
3. Verify completion before final publication

## Retrieved Lessons
- **Critical Dependency**: `build_floor_slabs` must follow `trace_rooms` (dependency-fp02-r02)
- **Publication Requirement**: `floor_slabs` is a mandatory deliverable (dependency-fp02-r08)
- **Sequential Pattern**: Follow the validated workflow pattern from wall-openings-preparation (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings)

## Execution Checklist
- [ ] Confirm `room_boundaries` exists via `trace_rooms` (required for spatial constraints)
- [ ] Execute `build_floor_slabs` using room boundaries as input
- [ ] Inspect inventory to verify `floor_slabs` is present
- [ ] Use `publish` only when `floor_slabs` is confirmed in inventory

## Cautions
- Requires `room_boundaries` not present in starting_stock
- Depends on `wall_network` availability from starting_stock
- Resource limits (12 work units) may affect parallel operations
- Ensure `trace_rooms` completes successfully before slab construction

Current observations and environment feedback always override this skill.