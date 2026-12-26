# Room Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms by tracing room boundaries, resolving door positions, and executing sequential dependency resolution.

## Possible Strategies
1. Trace room boundaries using wall network geometry
2. Resolve door positions for accurate slab placement
3. Execute floor slab construction using validated room data

## Retrieved Lessons
- **Dependency-fp12-r03**: Door position resolution is a prerequisite for slab construction
- **Dependency-fp12-r15**: Requires wall network completeness before room boundary tracing
- **Dependency-fp12-r08**: Floor slabs depend on resolved door positions and room boundaries

## Execution Checklist
1. **Validate Wall Network**  
   - Confirm `wall_network` exists via `inspect`  
   - If missing, execute `weld_endpoints` on `split_axes`  

2. **Trace Room Boundaries**  
   - Run `trace_rooms` using `wall_network`  
   - Verify `room_boundaries` appears in `available_outputs`  

3. **Resolve Door Positions**  
   - Execute `resolve_door_positions` with `wall_network` and `room_boundaries`  
   - Confirm `door_positions` is in `available_outputs`  

4. **Build Floor Slabs**  
   - Call `build_floor_slabs` using `room_boundaries`  
   - Ensure `floor_slabs` appears in `available_outputs`  

5. **Final Submission**  
   - Use `publish` only when `floor_slabs` is confirmed in inventory  

## Cautions
- Missing any prerequisite output (wall network, room boundaries, door positions) voids the workflow
- Single-use tools: Cannot repeat `trace_rooms`, `resolve_door_positions`, or `build_floor_slabs` without failure
- Requires 3 work units (1 for each core step) and 4 calls (including submission)
- Starting stock must include `source_sheets` for plan calibration

Current observations and environment feedback always override this skill.