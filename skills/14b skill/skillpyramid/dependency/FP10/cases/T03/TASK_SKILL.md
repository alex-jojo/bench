# Room Floor Slab Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `floor_slabs` for enclosed rooms by leveraging precomputed wall network data and room boundary detection.  

## Possible Strategies  
1. Reuse precomputed wall network data from starting_stock.  
2. Trace enclosed rooms using `assembled_plan` and `wall_axes` to generate `room_boundaries`.  
3. Use `room_boundaries` as input for `build_floor_slabs`.  
4. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **wall-network-and-door-position-preparation**: Ensures wall network and door positions are available for room boundary detection.  
- **dependency-fp10-r15**: Demonstrates the sequence: trace rooms → build floor slabs.  
- **dependency-fp10-r06**: Confirms that `build_floor_slabs` requires `room_boundaries` and reuses precomputed wall network data.  

## Execution Checklist  
1. Confirm `assembled_plan` and `wall_axes` are in starting_stock.  
2. Run `trace_rooms` to generate `room_boundaries`.  
3. Execute `build_floor_slabs` using `room_boundaries` as input.  
4. Verify `floor_slabs` is present in confirmed inventory.  
5. Use `publish` to submit deliverable.  

## Cautions  
- Ensure `room_boundaries` are generated before invoking `build_floor_slabs`.  
- Avoid redundant processing of wall network data already in starting_stock.  
- Single-use operations; repeating steps voids the only candidate.  
- If `room_boundaries` are missing, trace_rooms must be executed first.  

Current observations and environment feedback always override this skill.