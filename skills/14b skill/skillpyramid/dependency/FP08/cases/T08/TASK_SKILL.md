# Deliver Room Floor Slabs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `floor_slabs` for enclosed rooms in a floor-plan model, ensuring compliance with task constraints on work units and processing order.  

## Possible Strategies  
1. Confirm room boundaries via `trace_rooms` if not already in inventory.  
2. Use `build_floor_slabs` to generate slabs for enclosed rooms.  
3. Submit via `publish` once `floor_slabs` is confirmed.  

## Retrieved Lessons  
- **assemble-complete-floor-plan-model**: Sequential processing of wall geometry (e.g., `extract_wall_axes`, `weld_endpoints`) is critical for room boundary identification.  
- **dependency-fp08-r15**: `build_floor_slabs` must execute **after** `trace_rooms` to ensure room enclosures are defined.  
- **dependency-fp08-r08**: `build_floor_slabs` is explicitly required to produce `floor_slabs`; skipping it voids the deliverable.  

## Execution Checklist  
1. **Verify Inventory**:  
   - Use `inspect` to check if `room_boundaries` is in `available_outputs`.  
   - If missing, execute `trace_rooms` (requires `wall_network` or `wall_footprints` as inputs, inferred from `starting_stock`).  
2. **Generate Floor Slabs**:  
   - Execute `build_floor_slabs` (requires `room_boundaries` as input).  
3. **Submit Deliverable**:  
   - Confirm `floor_slabs` is in `available_outputs`.  
   - Use `publish` to export the deliverable.  

## Cautions  
- Do not skip `trace_rooms`—it defines room enclosures required for `build_floor_slabs`.  
- Reusing `starting_stock` (e.g., `assembled_plan`, `wall_network`) avoids redundant processing.  
- If `room_boundaries` is missing, ensure `wall_network` or `wall_footprints` are present to avoid voiding the candidate.  
- Publishing without confirmed `floor_slabs` results in task failure.  

Current observations and environment feedback always override this skill.