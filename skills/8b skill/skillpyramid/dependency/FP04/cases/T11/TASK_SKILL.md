# Floor Slab Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using the assembled plan and required processing tools, ensuring publication readiness.

## Possible Strategies
1. Trace room boundaries from the assembled_plan to define spatial limits
2. Construct floor slabs based on identified room boundaries
3. Validate floor_slabs existence before final submission
4. Follow the critical path: trace_rooms → build_floor_slabs → inspect → publish

## Retrieved Lessons
- **Room Boundaries Requirement**: Must execute `trace_rooms` to generate `room_boundaries` before `build_floor_slabs` (dependency-fp04-r07)
- **Publication Dependency**: `floor_slabs` is a mandatory output for successful publication (dependency-fp04-r18)
- **Sequential Processing**: Valid workflow includes `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (dependency-fp04-r03)
- **Inventory Validation**: Requires `assembled_plan` from starting_stock for room tracing (dependency-fp04-r09)

## Execution Checklist
- [ ] Confirm `assembled_plan` is in available_outputs (starting_stock)
- [ ] Execute `trace_rooms` to produce `room_boundaries`
- [ ] Verify `room_boundaries` exists in inventory
- [ ] Run `build_floor_slabs` using `room_boundaries` as input
- [ ] Inspect inventory to confirm `floor_slabs` is present
- [ ] Use `publish` only when `floor_slabs` is confirmed in available_outputs

## Cautions
- Requires `trace_rooms` execution as `room_boundaries` not in starting_stock
- Must avoid executing `build_floor_slabs` before `room_boundaries` is generated
- Publication will fail without visible `floor_slabs` in inventory
- Work units: 12 available - ensure critical path steps stay within resource limits

Current observations and environment feedback always override this skill.