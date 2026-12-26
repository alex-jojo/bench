# Build Floor Slabs from Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using spatial relationships derived from the wall network and room boundaries.

## Possible Strategies
1. Confirm wall network integrity through existing `wall_network` output
2. Trace enclosed rooms to generate precise room boundaries
3. Execute floor slab construction using the defined room boundaries

## Retrieved Lessons
- **Wall Network Preparation:** Requires `split_intersections` and `weld_endpoints` to form a coherent wall network (dependency-fp03-r12)
- **Boundary Dependency:** Floor slabs depend on room boundaries produced by `trace_rooms` (dependency-fp03-r07)
- **Construction Sequence:** Must follow `weld_endpoints` → `trace_rooms` → `build_floor_slabs` workflow (dependency-fp03-r20)

## Execution Checklist
- [ ] **Verify Inputs:** Confirm `wall_network` exists in available_outputs
- [ ] **Trace Rooms:** Execute `trace_rooms` to generate `room_boundaries`
- [ ] **Validate Boundaries:** Use `inspect` to confirm `room_boundaries` appears in available_outputs
- [ ] **Build Slabs:** Run `build_floor_slabs` with confirmed room boundaries
- [ ] **Final Check:** Verify `floor_slabs` is listed in available_outputs before submission

## Cautions
- Requires a complete, connected `wall_network` for accurate room tracing
- Cannot reapply `trace_rooms` to the same wall network after initial execution
- Must complete room tracing before slab construction to avoid missing boundaries
- Use `inspect` after each step to confirm outputs are available

Current observations and environment feedback always override this skill.