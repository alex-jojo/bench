# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with walls, door openings, and floor slabs from calibrated drawing fragments, following sequential processing dependencies.

## Possible Strategies
1. Calibrate east and west fragments for metric alignment
2. Construct wall footprints and extrude to full-height solids
3. Trace room boundaries and build floor slabs
4. Resolve door positions in wall solids
5. Assemble calibrated sheets into metric mosaic

## Retrieved Lessons
- **Calibration Requirement**: Must calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to create aligned `assembled_plan`  
- **Wall Construction Hierarchy**: `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `wall_solids` and `walls_with_openings`  
- **Floor Slab Dependency**: `build_floor_slabs` must occur after room boundaries are defined via `trace_rooms`  
- **Door Integration**: `resolve_door_positions` must precede `cut_openings` to localize openings in model coordinates  

## Execution Checklist
1. **Calibrate West Fragment**  
   - Use `calibrate_west_sheet` on `source_sheets` to produce `west_metric`  
   - *Check*: `west_metric` must be available before proceeding  

2. **Assemble Plan**  
   - Run `stitch_sheets` with `east_metric` and `west_metric` to create `assembled_plan`  
   - *Check*: `assembled_plan` must be present for subsequent wall processing  

3. **Extract Wall Axes**  
   - Execute `extract_wall_axes` on `assembled_plan` to generate `wall_axes`  
   - *Check*: `wall_axes` required for intersection splitting  

4. **Split Intersections**  
   - Use `split_intersections` on `wall_axes` to produce `split_axes`  
   - *Check*: `split_axes` needed for endpoint welding  

5. **Form Wall Network**  
   - Run `weld_endpoints` on `split_axes` to create `wall_network`  
   - *Check*: `wall_network` prerequisite for wall footprints  

6. **Build Wall Footprints**  
   - Execute `build_wall_footprints` using `wall_network`  
   - *Check*: `wall_footprints` required for wall extrusion  

7. **Extrude Walls**  
   - Run `extrude_walls` on `wall_footprints` to generate `wall_solids`  
   - *Check*: `wall_solids` mandatory before door openings  

8. **Resolve Door Positions**  
   - Use `resolve_door_positions` with `wall_network` to produce `door_positions`  
   - *Check*: `door_positions` needed for opening localization  

9. **Cut Openings**  
   - Execute `cut_openings` on `wall_solids` with `door_positions` to create `walls_with_openings`  
   - *Check*: `walls_with_openings` confirms door integration  

10. **Trace Rooms**  
    - Run `trace_rooms` to identify `room_boundaries`  
    - *Check*: `room_boundaries` prerequisite for floor slabs  

11. **Build Floor Slabs**  
    - Execute `build_floor_slabs` using `room_boundaries`  
    - *Check*: `floor_slabs` required for complete model  

12. **Final Validation**  
    - Confirm `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan` are in inventory  
    - *Check*: All required outputs must be present before publication  

## Cautions
- **Resource Limits**: 12 work_units and 14 calls must be managed carefully  
- **Missing Inputs**: Any missing intermediate output (e.g., `west_metric`) blocks subsequent steps  
- **Single-Use Constraints**: Repeating steps voids the workflow  
- **Order Sensitivity**: Wall extrusion must precede door openings; floor slabs require room boundaries  

Current observations and environment feedback always override this skill.