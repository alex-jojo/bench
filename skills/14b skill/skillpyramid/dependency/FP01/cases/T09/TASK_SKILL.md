# Model Assembly with Plan Preparation Reuse  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a complete floor-plan model (`complete_model`) by integrating foundational plan data with task-specific construction operations for rooms, walls, and door openings  

## Possible Strategies  
1. Reuse `plan-preparation-workflow` to generate foundational plan data (assembled_plan, room_boundaries)  
2. Build floor slabs using room boundaries  
3. Construct walls with openings via extrusion, door positioning, and cutting  

## Retrieved Lessons  
- **plan-preparation-workflow**: Provides foundational calibration and assembly steps for drawing fragments (stitch_sheets, calibrate_east_sheet, extract_wall_axes, etc.)  
- **dependency-fp01-r08**: Confirms `walls_with_openings` requires `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence  
- **dependency-fp01-r17**: Shows wall model construction pattern with opening integration (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings)  

## Execution Checklist  
1. **Inspect** current inventory to confirm presence of `assembled_plan`, `room_boundaries`, `east_metric`, and `source_sheets`  
   - If missing, execute `plan-preparation-workflow` (stitch_sheets, calibrate_east_sheet, extract_wall_axes, split_intersections, weld_endpoints, trace_rooms)  
2. **Build floor slabs** using `build_floor_slabs` (requires `room_boundaries`)  
3. **Construct wall footprints** with `build_wall_footprints` (if not already in inventory)  
4. **Extrude walls** using `extrude_walls` to generate `wall_solids`  
5. **Resolve door positions** with `resolve_door_positions` (requires `wall_solids`)  
6. **Cut openings** in walls using `cut_openings` (requires `door_positions` and `wall_solids`)  
7. **Publish** only when `floor_slabs` and `walls_with_openings` are confirmed in inventory  

## Cautions  
- Ensure `plan-preparation-workflow` completes successfully before proceeding to avoid missing `room_boundaries`  
- Do not repeat calibration steps (e.g., `calibrate_east_sheet`) if `east_metric` is already in starting_stock  
- Verify `door_positions` are resolved before executing `cut_openings`  
- Monitor work_units to prevent exceeding resource limits (12 units available)  
- If `walls_with_openings` fails, inspect for missing `door_positions` or invalid `wall_solids`  

Current observations and environment feedback always override this skill.