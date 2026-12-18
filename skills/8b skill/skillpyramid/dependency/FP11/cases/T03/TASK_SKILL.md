# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using existing wall network data and room boundaries.

## Possible Strategies
1. Verify room_boundaries exists via `inspect`  
2. Execute `trace_rooms` to create room_boundaries if missing  
3. Use `build_floor_slabs` with room_boundaries and wall_network  
4. Confirm floor_slabs availability before `publish`

## Retrieved Lessons
- **floor_slabs require room_boundaries** (dependency-fp11-r01)  
- **floor slab sequence: weld_endpoints → trace_rooms → build_floor_slabs** (dependency-fp11-r13)  
- **floor_slabs as model completion precondition** (dependency-fp11-r02)  

## Execution Checklist
1. **Check inventory**:  
   - Use `inspect` to confirm `room_boundaries` and `wall_network` are present  
   - If `room_boundaries` missing, execute `trace_rooms`  
2. **Build floor slabs**:  
   - Run `build_floor_slabs` with `room_boundaries` and `wall_network` as inputs  
3. **Verify completion**:  
   - Use `inspect` to confirm `floor_slabs` is in available_outputs  
4. **Finalize**:  
   - Execute `publish` when all required outputs are confirmed  

## Cautions
- Missing `room_boundaries` or `wall_network` will fail `build_floor_slabs`  
- Do not skip `trace_rooms` if `room_boundaries` are absent  
- Ensure `floor_slabs` is confirmed in inventory before `publish`  
- Starting stock includes `wall_network` but requires explicit `room_boundaries` for slab construction  

Current observations and environment feedback always override this skill.