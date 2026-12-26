# Assemble Floor Plan with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with walls, floors, and scheduled door openings by sequentially applying tools to generate required outputs, reusing intermediate artifacts, and finalizing with publication when all components are confirmed.

## Possible Strategies
1. **Calibrate fragments** (`calibrate_east_sheet`, `calibrate_west_sheet`) to generate `east_metric`, `west_metric`.  
2. **Stitch fragments** (`stitch_sheets`) to create `assembled_plan`.  
3. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to produce `wall_axes`, `split_axes`.  
4. **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
5. **Resolve door positions** (`resolve_door_positions`) using `wall_network` and `split_axes`.  
6. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
7. **Cut openings** (`cut_openings`) in `wall_solids` to produce `walls_with_openings`.  
8. **Trace rooms** (`trace_rooms`) to derive `room_boundaries`.  
9. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries`.  
10. **Publish** (`publish`) only when all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `room_boundaries`) are confirmed in the inventory.

## Retrieved Lessons
- **building-floor-plan-model**: Sequential tool application and artifact reuse are critical for assembling the model.  
- **dependency-fp01-r10**: `resolve_door_positions` must precede `cut_openings` to ensure accurate opening placement.  
- **dependency-fp01-r05**: `cut_openings` requires `wall_solids` and `door_positions` as inputs.  

## Execution Checklist
1. **Calibrate east_sheet** if `east_metric` is not already confirmed.  
2. **Calibrate west_sheet** to generate `west_metric`.  
3. **Stitch sheets** to create `assembled_plan` using `east_metric` and `source_sheets`.  
4. **Extract wall axes** to produce `wall_axes`.  
5. **Split intersections** to generate `split_axes`.  
6. **Weld endpoints** to form `wall_network`.  
7. **Resolve door positions** using `wall_network` and `split_axes`.  
8. **Extrude walls** to generate `wall_solids`.  
9. **Cut openings** in `wall_solids` to produce `walls_with_openings`.  
10. **Trace rooms** to derive `room_boundaries`.  
11. **Build floor slabs** using `room_boundaries`.  
12. **Publish** only when all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `room_boundaries`) are confirmed in the inventory.  

## Cautions
- **Limited work units**: Prioritize essential steps (e.g., calibrate sheets, stitch, resolve doors) to avoid exceeding resource limits.  
- **No redundant processing**: Do not reprocess completed tools (e.g., `extrude_walls` after `wall_solids` is already in inventory).  
- **Order dependency**: `resolve_door_positions` must occur before `cut_openings` to ensure accurate openings.  
- **Inventory reuse**: Leverage starting stock (`source_sheets`, `split_axes`, `wall_axes`) without redundant calibration.  

Current observations and environment feedback always override this skill.