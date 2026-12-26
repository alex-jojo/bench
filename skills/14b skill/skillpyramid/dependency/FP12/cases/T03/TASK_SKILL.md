# Deliver Room Floor Slabs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Floor-slab delivery using pre-existing wall networks and assembled plans.  

## Possible Strategies  
1. Confirm room boundaries exist via `trace_rooms` (if missing).  
2. Use `build_floor_slabs` with room boundaries to generate output.  
3. Verify `floor_slabs` in inventory before submission.  

## Retrieved Lessons  
- **complete-model-assembly-workflow**: Emphasizes dependencies on `assembled_plan` and `room_boundaries` for slab generation.  
- **dependency-fp12-r03**: Confirms `trace_rooms` is required to derive room boundaries before slab creation.  
- **dependency-fp12-r15**: Validates that `wall_network` must be present for `trace_rooms` to function.  

## Execution Checklist  
1. **Check for room boundaries**:  
   - If `room_boundaries` is missing, execute `trace_rooms` using `wall_network` (already in starting_stock).  
   - Do not re-run `trace_rooms` if `room_boundaries` already exists.  
2. **Generate floor slabs**:  
   - Call `build_floor_slabs` with `room_boundaries` as input.  
3. **Verify inventory**:  
   - Confirm `floor_slabs` is in `available_outputs` via `inspect`.  
4. **Submit deliverable**:  
   - Use `publish` only when `floor_slabs` is confirmed.  

## Cautions  
- Do not assume `wall_network` is valid; verify it exists in starting_stock.  
- Ensure `metric_mosaic` calibration is complete (implied by starting_stock).  
- Avoid redundant operations like `split_intersections` or `weld_endpoints` if `wall_network` is already present.  

Current observations and environment feedback always override this skill.