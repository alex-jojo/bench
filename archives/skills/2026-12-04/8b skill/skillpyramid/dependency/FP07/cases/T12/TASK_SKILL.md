# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model including floor slabs, wall solids with door openings, and metric calibration using existing drawing fragments and spatial data.

## Possible Strategies
1. Prepare wall network from existing footprints and axes
2. Extrude wall footprints into full-height solids
3. Cut door openings in walls using pre-resolved positions
4. Construct floor slabs from room boundaries
5. Calibrate assembled plan for metric consistency

## Retrieved Lessons
- Wall network preparation requires splitting axes and welding endpoints (from wall-network-preparation)
- Floor slabs must be built after wall network completion (from dependency-fp07-r02)
- Door positions require wall network and room boundaries (from dependency-fp07-r12)
- Complete model needs metric calibration (from calibrate_mosaic)

## Execution Checklist
1. **Confirm Wall Network Completeness**  
   - Check for `split_axes` and `room_boundaries` in inventory  
   - Execute: `split_intersections` (if missing)  
   - Execute: `weld_endpoints` (if missing)  
   - Execute: `trace_rooms` (if missing)  

2. **Extrude Wall Footprints**  
   - Check for `wall_footprints` in inventory  
   - Execute: `extrude_walls` to produce `wall_solids`  

3. **Cut Door Openings**  
   - Check for `door_positions` in inventory  
   - Execute: `cut_openings` to produce `walls_with_openings`  

4. **Construct Floor Slabs**  
   - Check for `room_boundaries` in inventory  
   - Execute: `build_floor_slabs` to produce `floor_slabs`  

5. **Calibrate Assembled Plan**  
   - Check for `assembled_plan` in inventory  
   - Execute: `calibrate_mosaic` to produce `metric_mosaic`  

6. **Final Submission**  
   - Verify inventory contains: `floor_slabs`, `walls_with_openings`, `metric_mosaic`  
   - Execute: `publish` to deliver complete_model  

## Cautions
- Ensure all prerequisite outputs exist before processing
- Avoid redundant operations that could consume work units
- If any step fails, restart from the last confirmed inventory state
- Metric calibration requires assembled_plan and wall_solids to be complete
- Floor slabs must be built before final submission
Current observations and environment feedback always override this skill.