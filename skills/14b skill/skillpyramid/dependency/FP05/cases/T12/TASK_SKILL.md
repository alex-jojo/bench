# Floor-Plan Completion  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model-completion: Deliver a complete floor-plan model (`complete_model`) with rooms, walls, and scheduled door openings using pre-assembled wall networks and calibrated fragments.  

## Possible Strategies  
1. Reuse `wall-network-preparation` to ensure connected wall geometry (`wall_network`) is available.  
2. Extrude walls from footprints to generate solids (`wall_solids`).  
3. Resolve door positions using `split_axes` from wall network preparation.  
4. Cut openings in wall solids using resolved door positions.  
5. Trace room boundaries for floor slab generation.  
6. Calibrate assembled plan to produce `metric_mosaic`.  
7. Confirm all required artifacts (`walls_with_openings`, `floor_slabs`, `metric_mosaic`) before final submission.  

## Retrieved Lessons  
- **wall-network-preparation** establishes foundational connected wall geometry required for door positioning and extrusion.  
- **dependency-fp05-r09** demonstrates the sequence: wall network → extrusion → door positioning → cutting → floor slabs → publication.  
- **dependency-fp05-r04** confirms `extrude_walls` must precede `cut_openings` to generate valid wall solids.  
- **dependency-fp05-r08** emphasizes that door position resolution depends on pre-prepared wall networks.  

## Execution Checklist  
1. **Verify prerequisites**:  
   - Confirm `wall_network` (from wall-network-preparation) and `door_positions` (from `resolve_door_positions`) are in available_outputs.  
   - Ensure `wall_footprints` (in starting_stock) is used for `extrude_walls`.  

2. **Extrude walls**:  
   - Execute `extrude_walls` to generate `wall_solids` (requires `wall_footprints`).  

3. **Resolve door positions**:  
   - Run `resolve_door_positions` using `split_axes` from wall network preparation.  

4. **Cut openings**:  
   - Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  

5. **Build floor slabs**:  
   - Execute `trace_rooms` to get `room_boundaries`, then `build_floor_slabs`.  

6. **Calibrate final output**:  
   - Run `calibrate_mosaic` to produce `metric_mosaic` (if not already in starting_stock).  

7. **Final verification**:  
   - Confirm `walls_with_openings`, `floor_slabs`, and `metric_mosaic` are in available_outputs.  
   - Use `publish` only when all required artifacts are confirmed.  

## Cautions  
- **Single-use operations**: Repeating completed steps (e.g., `extrude_walls`) voids the work order.  
- **Prerequisite alignment**: Door positions must align with `wall_solids` geometry; mismatched coordinates prevent `cut_openings`.  
- **Metric calibration**: If `metric_mosaic` is not in starting_stock, ensure `calibrate_mosaic` is executed after assembling the plan.  
- **Inventory checks**: Always verify `available_outputs` before proceeding; missing inputs (e.g., `room_boundaries`) block floor slab generation.  

Current observations and environment feedback always override this skill.