# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Construct a 3D floor-plan model with room floors and walls containing scheduled door openings, leveraging shared pipelines for wall-network and room-boundary processing.  

## Possible Strategies  
1. Calibrate west fragment (if missing) and stitch with east_metric to create an assembled_plan.  
2. Use wall-network pipeline (split_intersections → weld_endpoints → trace_rooms) to generate room_boundaries.  
3. Construct wall_solids, resolve door positions, and cut openings.  
4. Build floor slabs using room_boundaries.  
5. Verify complete_model requirements (floor_slabs + walls_with_openings) before submission.  

## Retrieved Lessons  
- **dependency-fp07-r11**: Door positioning requires resolving model coordinates after wall-network completion.  
- **wall-network-and-room-boundary-processing-pipeline**: Standardized sequence of split_intersections → weld_endpoints → trace_rooms is required for room_boundaries.  
- **dependency-fp07-r06**: Wall model construction depends on shared pipeline outputs (room_boundaries, wall_network).  

## Execution Checklist  
1. **Calibrate west fragment** (if west_metric not in inventory):  
   - Use `calibrate_west_sheet` to produce west_metric.  
2. **Stitch fragments**:  
   - Use `stitch_sheets` (requires east_metric + west_metric) to produce assembled_plan.  
3. **Extract wall axes**:  
   - Use `extract_wall_axes` to generate wall_axes (prerequisite for pipeline).  
4. **Process wall axes through shared pipeline**:  
   - Use `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` to produce room_boundaries.  
5. **Construct wall solids**:  
   - Use `extrude_walls` (requires wall_network from pipeline) to generate wall_solids.  
6. **Resolve door positions**:  
   - Use `resolve_door_positions` (requires room_boundaries) to produce door_positions.  
7. **Cut openings in walls**:  
   - Use `cut_openings` (requires wall_solids + door_positions) to produce walls_with_openings.  
8. **Build floor slabs**:  
   - Use `build_floor_slabs` (requires room_boundaries) to produce floor_slabs.  
9. **Verify deliverable**:  
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory.  
10. **Submit model**:  
    - Use `publish` to export complete_model.  

## Cautions  
- Avoid recalibrating east_metric (already in starting_stock).  
- Ensure pipeline steps (split_intersections → weld_endpoints) are completed before trace_rooms.  
- `cut_openings` must follow `resolve_door_positions` to align openings with model coordinates.  
- Limited work_units (12) require minimal calls; avoid redundant processing.  
- `publish` is invalid unless both floor_slabs and walls_with_openings are confirmed.  

Current observations and environment feedback always override this skill.