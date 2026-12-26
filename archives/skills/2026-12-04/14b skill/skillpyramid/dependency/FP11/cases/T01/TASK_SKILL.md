# Floor-Plan Assembly with Door Openings  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model Assembly with Door Integration: Deliver a complete floor-plan model containing room floors (`floor_slabs`) and walls with scheduled door openings (`walls_with_openings`), derived from source sheets in starting_stock.  

## Possible Strategies  
1. **Assemble source sheets** into a unified plan using `stitch_sheets` (requires `east_metric` and `west_metric` from starting_stock).  
2. **Generate room boundaries** via `split_intersections` → `weld_endpoints` → `trace_rooms`.  
3. **Build floor slabs** using `build_floor_slabs` (requires `room_boundaries`).  
4. **Process wall geometry**:  
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`).  
   - Extrude walls into solids (`extrude_walls`).  
5. **Resolve door positions** (`resolve_door_positions`) using the assembled plan.  
6. **Cut openings** in wall solids (`cut_openings`) to produce `walls_with_openings`.  
7. **Verify inventory** for `floor_slabs` and `walls_with_openings` before final `publish`.  

## Retrieved Lessons  
- **dependency-fp11-r18**: Room boundaries must be derived before floor/wall construction.  
- **dependency-fp11-r08**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is the valid sequence for wall openings.  
- **dependency-fp11-r03**: `stitch_sheets` requires `east_metric` and `west_metric` from starting_stock.  
- **generate-room-boundaries**: `split_intersections` and `weld_endpoints` are prerequisites for `trace_rooms`.  
- **dependency-fp11-r04**: `cut_openings` requires `wall_solids` (output of `extrude_walls`).  
- **dependency-fp11-r14**: Final `publish` depends on confirmed `floor_slabs` and `walls_with_openings`.  

## Execution Checklist  
1. **Inspect starting_stock** to confirm `source_sheets`, `east_metric`, and `west_metric` are available.  
2. **Stitch sheets** using `stitch_sheets` to produce `assembled_plan`.  
3. **Extract wall axes** via `extract_wall_axes`.  
4. **Split intersections** using `split_intersections` (output: `split_axes`).  
5. **Weld endpoints** with `weld_endpoints` (output: `wall_network`).  
6. **Trace rooms** using `trace_rooms` (requires `assembled_plan` and `split_axes`).  
7. **Build floor slabs** via `build_floor_slabs` (requires `room_boundaries`).  
8. **Extrude walls** into solids using `extrude_walls` (requires `wall_axes` and `wall_network`).  
9. **Resolve door positions** with `resolve_door_positions` (output: `door_positions`).  
10. **Cut openings** in `wall_solids` using `cut_openings` (requires `door_positions`).  
11. **Confirm inventory** contains `floor_slabs` and `walls_with_openings`.  
12. **Publish** the complete model using `publish` tool.  

## Cautions  
- **Do not reuse** `build_wall_footprints` (it does not contribute to `walls_with_openings`).  
- **Verify `split_axes`** exists before `trace_rooms` or `weld_endpoints`.  
- **Ensure `door_positions`** are resolved before `cut_openings`.  
- **Avoid repeating** operations that produce listed outputs (e.g., `stitch_sheets` cannot be rerun).  
- **Monitor work_units** to prevent premature completion (12 units available).  
- **Fail-safe**: If `assembled_plan` is missing, calibrate fragments via `calibrate_east_sheet`/`calibrate_west_sheet` first.  

Current observations and environment feedback always override this skill.