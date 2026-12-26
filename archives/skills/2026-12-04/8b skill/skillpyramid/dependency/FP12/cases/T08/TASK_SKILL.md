# Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using resolved room boundaries and door positions from wall geometry.

## Possible Strategies
1. Trace rooms to identify boundaries using `trace_rooms`
2. Resolve door positions from wall geometry using `resolve_door_positions`
3. Build floor slabs with `build_floor_slabs` using resolved parameters

## Retrieved Lessons
- **dependency-fp12-r08**: Requires room boundaries and wall geometry (network/solids) for door position resolution
- **dependency-fp12-r15**: Needs validated room boundaries and door positions before slab construction
- **dependency-fp12-r03**: Requires complete wall network for accurate room tracing

## Execution Checklist
1. **Check room boundaries**: If `room_boundaries` not in inventory, execute `trace_rooms`  
2. **Verify wall geometry**: Ensure `wall_network` or `wall_solids` exists (if not, execute `extract_wall_axes` → `split_intersections` → `weld_endpoints`)  
3. **Resolve door positions**: Execute `resolve_door_positions` using available wall geometry  
4. **Build floor slabs**: Run `build_floor_slabs` with `room_boundaries` and validated door positions  
5. **Confirm output**: Verify `floor_slabs` appears in `available_outputs`  
6. **Submit deliverable**: Use `publish` when all requirements met  

## Cautions
- Requires complete room boundaries and wall geometry before slab construction  
- Cannot proceed without validated door positions from `resolve_door_positions`  
- Verify all dependencies exist in inventory before executing critical steps  
- Ensure `floor_slabs` is confirmed in `available_outputs` before submission  

Current observations and environment feedback always override this skill.