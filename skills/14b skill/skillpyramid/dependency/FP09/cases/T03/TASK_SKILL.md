# Deliver Room Floor Slabs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs (`floor_slabs`) for enclosed rooms using pre-assembled structural metrics and plans, ensuring minimal processing steps and adherence to inventory constraints.  

## Possible Strategies  
1. Reuse pre-calibrated metrics (`assembled_plan`, `split_axes`, `wall_network`) from starting stock.  
2. Confirm `room_boundaries` via `trace_rooms` if not already present in inventory.  
3. Directly invoke `build_floor_slabs` to produce the required deliverable.  

## Retrieved Lessons  
- **process-structural-axes**: Ensures `assembled_plan` and `split_axes` are validated as prerequisites for room boundary tracing.  
- **dependency-fp09-r06**: Highlights that `trace_rooms` is critical for generating `room_boundaries`, which are required for `build_floor_slabs`.  
- **dependency-fp09-r20**: Confirms the sequence: `process-structural-axes` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  

## Execution Checklist  
1. **Verify Inventory**: Confirm `assembled_plan`, `split_axes`, and `wall_network` are in `starting_stock`.  
2. **Check Room Boundaries**: Use `inspect` to confirm `room_boundaries` exists in inventory. If missing:  
   - Run `trace_rooms` to generate `room_boundaries` using `wall_network`.  
3. **Build Floor Slabs**: Execute `build_floor_slabs` to produce `floor_slabs`.  
4. **Publish Deliverable**: Use `publish` only when `floor_slabs` is confirmed in inventory.  

## Cautions  
- Avoid reprocessing `calibrate_east_sheet`/`calibrate_west_sheet` as `east_metric`/`west_metric` are already in `starting_stock`.  
- Ensure `wall_network` is fully resolved before invoking `trace_rooms`.  
- Do not repeat `split_intersections` as `split_axes` is already present.  
- Submission via `publish` is invalid unless `floor_slabs` is explicitly confirmed in inventory.  

Current observations and environment feedback always override this skill.