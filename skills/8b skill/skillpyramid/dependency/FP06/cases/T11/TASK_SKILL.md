# Generate Floor Slabs from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for all enclosed rooms using the `assembled_plan` as foundation, ensuring prerequisite dependencies are validated before final publication.

## Possible Strategies
1. Validate wall structures and plan alignment using `validate-door-prerequisites`
2. Trace room boundaries from `assembled_plan` using `trace_rooms`
3. Resolve door positions relative to wall solids
4. Construct floor slabs using `build_floor_slabs` after dependency validation

## Retrieved Lessons
- **dependency-fp06-r12**: Requires `room_boundaries` (from `trace_rooms`) and validates door position dependencies
- **dependency-fp06-r02**: Establishes wall network foundation (`weld_endpoints`) as prerequisite for room tracing
- **dependency-fp06-r17**: Enforces `build_floor_slabs` before `publish` with dependency checks
- **dependency-fp06-r16**: Confirms `extrude_walls` and `resolve_door_positions` as critical predecessors

## Execution Checklist
1. **Validate Prerequisites**  
   - Check if `wall_solids` and `assembled_plan` exist (from `extrude_walls` and `stitch_sheets`)  
   - Execute `validate-door-prerequisites` if missing  

2. **Trace Enclosed Rooms**  
   - Confirm `room_boundaries` exists via `trace_rooms`  
   - Verify `wall_network` (from `weld_endpoints`) is available  

3. **Resolve Door Positions**  
   - Use `resolve_door_positions` with `wall_solids` to determine openings  
   - Ensure `walls_with_openings` is generated via `cut_openings`  

4. **Construct Floor Slabs**  
   - Execute `build_floor_slabs` only after `room_boundaries` and `wall_solids` are confirmed  
   - Verify `floor_slabs` appears in inventory  

5. **Final Publication**  
   - Use `publish` only when `floor_slabs` is present and all dependencies validated  

## Cautions
- Fails if `room_boundaries` or `wall_solids` are missing  
- Cannot proceed without validated `assembled_plan` and `wall_network`  
- `build_floor_slabs` must execute before `publish`  
- Missing door positions will block slab construction  
- Requires `trace_rooms` to identify enclosed spaces  

Current observations and environment feedback always override this skill.