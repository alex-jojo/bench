# Complete Model Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model-assembly task requiring `floor_slabs`, `walls_with_openings`, and `assembled_plan` in confirmed inventory for a complete_model deliverable.  

## Possible Strategies  
1. Calibrate source fragments (east/west sheets) and stitch into a unified plan.  
2. Extract wall geometry, process into a network, and extrude into solids.  
3. Resolve door positions and cut openings into walls.  
4. Build floor slabs using room boundaries.  
5. Finalize with calibration and publish only when all required artifacts are confirmed.  

## Retrieved Lessons  
- **complete-model-assembly-workflow**: Synchronization of floor/wall elements with room boundaries requires `trace_rooms` before `build_floor_slabs`.  
- **dependency-fp12-r18**: Wall model assembly requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
- **dependency-fp12-r19**: `assembled_plan` must be confirmed before wall processing; pre-existing `floor_slabs` and `wall_network` eliminate calibration steps.  

## Execution Checklist  
1. **Calibrate Source Sheets**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Use `stitch_sheets` to combine into `assembled_plan`.  

2. **Process Wall Geometry**  
   - Use `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`.  
   - If `wall_network` is missing, execute `build_wall_footprints` → `extrude_walls` to generate `wall_solids`.  

3. **Prepare Walls for Openings**  
   - Use `resolve_door_positions` to locate openings (requires `wall_network` or `wall_solids`).  
   - Use `cut_openings` to produce `walls_with_openings` (must follow `resolve_door_positions`).  

4. **Construct Floor Slabs**  
   - Use `trace_rooms` to derive `room_boundaries`.  
   - Use `build_floor_slabs` to generate `floor_slabs` (requires `room_boundaries`).  

5. **Finalize and Publish**  
   - Confirm `assembled_plan`, `floor_slabs`, and `walls_with_openings` are in inventory.  
   - Use `publish` only when all required outputs are confirmed.  

## Cautions  
- Avoid repeating operations like `calibrate_east_sheet` if `east_metric` is already in inventory.  
- Ensure `resolve_door_positions` is completed before `cut_openings` (order-critical).  
- Verify `assembled_plan` exists before wall processing to avoid redundant calibration.  
- Do not exceed `work_units` budget (12 units available) or `remaining_calls` (14 calls).  
- If `wall_network` is missing, explicitly execute `build_wall_footprints` → `extrude_walls`.  

Current observations and environment feedback always override this skill.