# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated drawings, resolved door positions, and full wall/floor structures to meet the required deliverable.

## Possible Strategies
1. **Calibration First**: Use `calibrate_mosaic` on `assembled_plan` to create metric alignment.  
2. **Wall Network Construction**: Extract axes, split intersections, weld endpoints, and build wall footprints to form a coherent wall network.  
3. **Extrusion and Room Tracing**: Extrude walls into solids, trace rooms to define boundaries, and resolve door positions relative to rooms.  
4. **Final Integration**: Cut door openings in walls, build floor slabs, and verify all required outputs before publication.  

## Retrieved Lessons
- **Critical Outputs**: `floor_slabs` and `walls_with_openings` are mandatory for `publish` (from dependency-fp04-r18).  
- **Calibration Dependency**: `calibrate_mosaic` must precede `trace_rooms` to align the plan (from dependency-fp04-r01).  
- **Sequential Processing**: `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` is required (from dependency-fp04-r12).  

## Execution Checklist
- **Step 1**: Use `calibrate_mosaic` on `assembled_plan` to produce `metric_mosaic` (required for alignment).  
- **Step 2**: Extract wall axes via `extract_wall_axes` to generate `wall_axes`.  
- **Step 3**: Split axes at intersections using `split_intersections` to create `split_axes`.  
- **Step 4**: Weld endpoints into a network with `weld_endpoints` to form `wall_network`.  
- **Step 5**: Build wall footprints with `build_wall_footprints` to generate `wall_footprints`.  
- **Step 6**: Extrude walls into full-height solids using `extrude_walls` to produce `wall_solids`.  
- **Step 7**: Trace rooms to identify boundaries with `trace_rooms`, yielding `room_boundaries`.  
- **Step 8**: Resolve door positions relative to rooms using `resolve_door_positions` to create `door_positions`.  
- **Step 9**: Cut openings in walls with `cut_openings` using `door_positions` and `wall_solids` to generate `walls_with_openings`.  
- **Step 10**: Build floor slabs with `build_floor_slabs` to produce `floor_slabs`.  
- **Step 11**: Verify all required outputs (`walls_with_openings`, `floor_slabs`, `assembled_plan`) are present.  
- **Step 12**: Use `publish` to export the complete model only if all components are confirmed in inventory.  

## Cautions
- Missing `floor_slabs` or `walls_with_openings` will invalidate the model (dependency-fp04-r18).  
- Calibration (`calibrate_mosaic`) must precede room tracing (`trace_rooms`) for accurate alignment (dependency-fp04-r01).  
- Do not reorder `resolve_door_positions` before `trace_rooms` or `extrude_walls` (dependency-fp04-r12).  
- Reuse only outputs from starting_stock (`assembled_plan`, `source_sheets`) and previously completed steps.  

Current observations and environment feedback always override this skill.