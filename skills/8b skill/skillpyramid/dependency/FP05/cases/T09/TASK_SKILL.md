# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings using fragmented drawings, calibration data, and structural processing tools.

## Possible Strategies
1. **Fragment Integration**: Use `stitch_sheets` to combine east/west fragments into an assembled plan.  
2. **Calibration**: Calibrate the assembled plan (`calibrate_mosaic`) to align metric data.  
3. **Wall Network**: Extract axes, split intersections, and weld endpoints to form a wall network.  
4. **Structural Construction**: Build wall footprints, extrude walls, resolve door positions, and cut openings.  
5. **Room and Floor Integration**: Trace rooms and build floor slabs using room boundaries.  
6. **Final Validation**: Confirm all required outputs are present before publishing.

## Retrieved Lessons
- **Mandatory Steps**: `build_floor_slabs` and `extrude_walls` are required for `complete_model` (dependency-fp05-r19).  
- **Ordering Constraints**: Extrude walls before cutting openings (`extrude_walls` → `cut_openings`) (dependency-fp05-r04).  
- **Room Dependency**: `trace_rooms` must precede `build_floor_slabs` to define room boundaries (sequential-model-assembly-schema).  
- **Calibration**: `calibrate_mosaic` ensures alignment of fragmented sheets (dependency-fp05-r16).  

## Execution Checklist
1. **Assemble Plan**:  
   - Action: `stitch_sheets`  
   - Input: `source_sheets` (starting_stock)  
   - Output: `assembled_plan`  
   - Check: Confirm `assembled_plan` is in inventory.  

2. **Calibrate Plan**:  
   - Action: `calibrate_mosaic`  
   - Input: `assembled_plan`  
   - Output: `metric_mosaic`  
   - Check: Ensure metric alignment for structural processing.  

3. **Extract Wall Axes**:  
   - Action: `extract_wall_axes`  
   - Input: `assembled_plan`  
   - Output: `wall_axes`  
   - Check: Verify axes are extracted for network formation.  

4. **Split and Weld Axes**:  
   - Action: `split_intersections` → `weld_endpoints`  
   - Input: `wall_axes`  
   - Output: `split_axes` → `wall_network`  
   - Check: Confirm `wall_network` is formed for structural basis.  

5. **Build Wall Footprints**:  
   - Action: `build_wall_footprints`  
   - Input: `wall_network`  
   - Output: `wall_footprints`  
   - Check: Ensure footprints match spatial constraints.  

6. **Extrude Walls**:  
   - Action: `extrude_walls`  
   - Input: `wall_footprints`  
   - Output: `wall_solids`  
   - Check: Validate full-height walls are generated.  

7. **Resolve Door Positions**:  
   - Action: `resolve_door_positions`  
   - Input: `wall_solids`  
   - Output: `door_positions`  
   - Check: Confirm openings are mapped to wall solids.  

8. **Cut Openings**:  
   - Action: `cut_openings`  
   - Input: `wall_solids`, `door_positions`  
   - Output: `walls_with_openings`  
   - Check: Ensure openings are correctly cut in walls.  

9. **Trace Rooms**:  
   - Action: `trace_rooms`  
   - Input: `wall_network`  
   - Output: `room_boundaries`  
   - Check: Verify rooms are enclosed and boundaries defined.  

10. **Build Floor Slabs**:  
    - Action: `build_floor_slabs`  
    - Input: `room_boundaries`  
    - Output: `floor_slabs`  
    - Check: Confirm slabs align with room boundaries.  

11. **Final Validation**:  
    - Action: `inspect`  
    - Input: `available_outputs`  
    - Output: Resource/dependency confirmation  
    - Check: Ensure `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are present.  

12. **Publish Model**:  
    - Action: `publish`  
    - Input: All required outputs  
    - Output: `complete_model`  
    - Check: All deliverable components are in inventory.  

## Cautions
- **Calibration Dependency**: Requires `east_metric` (starting_stock) and `west_metric` (if present).  
- **Resource Limits**: 12 work units allocated; prioritize critical steps (`extrude_walls`, `build_floor_slabs`).  
- **No Reuse**: Completed tools (e.g., `stitch_sheets`) cannot be repeated.  
- **Order Sensitivity**: Skipping `trace_rooms` or `build_floor_slabs` will block final publication.  
Current observations and environment feedback always override this skill.