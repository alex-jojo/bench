# Floor Slab Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using validated wall networks and room boundaries.

## Possible Strategies
1. Use `trace_rooms` on `assembled_plan` and `wall_network` to identify room boundaries
2. Validate wall network integrity through `split_intersections` and `weld_endpoints`
3. Execute `build_floor_slabs` for each identified room
4. Confirm `floor_slabs` availability before final publication

## Retrieved Lessons
- From dependency-fp04-r09: Room tracing must precede floor slab construction
- From dependency-fp04-r11: Wall network validation is prerequisite for room boundary detection
- From dependency-fp04-r18: Missing floor slabs directly invalidate publication

## Execution Checklist
- [ ] Confirm `assembled_plan`, `wall_network`, and `metric_mosaic` are in inventory
- [ ] Execute `trace_rooms` to generate `room_boundaries`
- [ ] Verify `wall_network` completeness via `split_intersections` → `weld_endpoints`
- [ ] Call `build_floor_slabs` using `room_boundaries` and `metric_mosaic`
- [ ] Inspect inventory to confirm `floor_slabs` production
- [ ] Check remaining work units and calls before final `publish`

## Cautions
- Do not repeat `build_floor_slabs` after initial execution
- Requires `wall_network` and `room_boundaries` as prerequisites
- Must verify resource limits before final publication
- Cannot proceed if `floor_slabs` are missing from inventory

Current observations and environment feedback always override this skill.