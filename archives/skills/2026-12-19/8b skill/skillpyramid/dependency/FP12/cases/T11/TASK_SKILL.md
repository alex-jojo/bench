# Room Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by tracing room boundaries, resolving door positions, and constructing slabs using the assembled plan.

## Possible Strategies
1. Use `trace_rooms` on `assembled_plan` to create room boundaries
2. Resolve door positions using `resolve-door-positions` with wall network data
3. Extrude walls into 3D solids with `extrude_walls`
4. Cut openings in walls using `cut_openings` with door positions
5. Build floor slabs using `build_floor_slabs` with room boundaries

## Retrieved Lessons
- **Dependency-fp12-r03**: Requires door position resolution before room boundary tracing
- **Dependency-fp12-r15**: Floor slabs depend on door position data for accurate construction
- **Dependency-fp12-r10**: Wall network must be validated before room boundary tracing
- **Dependency-fp12-r04**: Floor slabs are a prerequisite for publication

## Execution Checklist
- [ ] Confirm `assembled_plan` is in available_outputs
- [ ] Execute `trace_rooms` to generate `room_boundaries`
- [ ] Validate wall network with `weld_endpoints` and `split_intersections`
- [ ] Run `resolve_door_positions` to create `door_positions`
- [ ] Extrude walls with `extrude_walls` to produce `wall_solids`
- [ ] Cut openings using `cut_openings` with `door_positions`
- [ ] Execute `build_floor_slabs` using `room_boundaries`
- [ ] Verify `floor_slabs` appears in available_outputs
- [ ] Use `publish` to submit final deliverable

## Cautions
- Requires `assembled_plan` from starting stock
- Must resolve door positions before tracing rooms
- Cannot repeat completed steps without voiding the workflow
- Ensure all room boundaries are traced before slab construction
- Verify wall network integrity with `weld_endpoints` and `split_intersections`

Current observations and environment feedback always override this skill.