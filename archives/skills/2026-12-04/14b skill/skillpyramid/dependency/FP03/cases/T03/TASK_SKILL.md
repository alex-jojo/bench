# Deliver Room Floor Slabs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs for enclosed rooms by leveraging pre-calibrated metrics and wall network data from the starting stock.  

## Possible Strategies  
1. Confirm room boundaries via `trace_rooms` if missing from inventory  
2. Use pre-calibrated east/west metrics (already present in starting_stock)  
3. Execute `build_floor_slabs` with room boundaries as input  
4. Submit via `publish` when floor_slabs are complete  

## Retrieved Lessons  
- **calibrate-stitch-process-axes-trace-build**: Room boundary tracing requires wall_network and split_axes as prerequisites  
- **dependency-fp03-r20**: Workflow assumes pre-processed wall axes and assembled plan are available  
- **dependency-fp03-r17**: Floor slab generation depends on calibrated metrics and assembled plan  

## Execution Checklist  
1. **Verify inventory**: Check if `room_boundaries` exists in starting_stock or available_outputs  
   - If missing, execute `trace_rooms` using `wall_network` and `split_axes` as inputs  
2. **Confirm calibration**: Use existing `east_metric` and `west_metric` from starting_stock (no need to re-calibrate)  
3. **Build floor slabs**: Execute `build_floor_slabs` with `room_boundaries` as input  
4. **Submit deliverable**: Use `publish` only when `floor_slabs` is confirmed in inventory  

## Cautions  
- Do not re-execute operations listed in `episode_completed_operations`  
- Ensure `wall_network` and `split_axes` are present before tracing rooms  
- Skip calibration steps since `east_metric` and `west_metric` are already in starting_stock  
- Verify `work_units` ≥ 1 before executing `build_floor_slabs`  

Current observations and environment feedback always override this skill.