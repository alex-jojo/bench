# Complete-Model-Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model completion by ensuring both room floors (`floor_slabs`) and walls with openings (`walls_with_openings`) are present for publication.  

## Possible Strategies  
1. Reuse existing workflows for floor slabs and wall openings.  
2. Calibrate and stitch drawing fragments first.  
3. Process wall footprints, resolve door positions, and cut openings sequentially.  
4. Validate inventory before final submission.  

## Retrieved Lessons  
- **dependency-fp03-r19**: Model completion requires both `floor_slabs` and `walls_with_openings` in inventory.  
- **dependency-fp03-r09**: Floor slabs depend on room boundaries (via `trace_rooms`), and wall openings require `resolve_door_positions` before `cut_openings`.  
- **dependency-fp03-r14**: Reuse `calibrate-stitch-process-axes-trace-build` to generate `floor_slabs` and `room_boundaries`.  
- **dependency-fp03-r05**: Use shared calibration workflow (`stitch_sheets`, `calibrate_east_sheet`, `calibrate_west_sheet`) to prepare drawing fragments.  

## Execution Checklist  
1. **Inspect** current inventory to confirm presence of `source_sheets` (starting_stock).  
2. **Stitch_sheets** to register east/west fragments into `assembled_plan`.  
3. **Calibrate_east_sheet** and **calibrate_west_sheet** to produce `east_metric`/`west_metric`.  
4. **Trace_rooms** to generate `room_boundaries` (required for `build_floor_slabs`).  
5. **Build_floor_slabs** (if not already present in inventory).  
6. **Build_wall_footprints** to create wall outlines.  
7. **Extrude_walls** to generate `wall_solids` from footprints.  
8. **Resolve_door_positions** to locate openings in model coordinates.  
9. **Cut_openings** to produce `walls_with_openings` (requires `wall_solids` and `door_positions`).  
10. **Inspect** inventory to confirm presence of `floor_slabs` and `walls_with_openings`.  
11. **Publish** only when both required outputs are confirmed.  

## Cautions  
- Repeating completed operations (e.g., `build_wall_footprints`) voids the candidate.  
- `cut_openings` must follow `resolve_door_positions` and `extrude_walls`.  
- Ensure `work_units` ≥ 1 for processing steps (total ≤ 12).  
- Do not skip `trace_rooms` if `room_boundaries` are not in starting_stock.  
- Validate inventory before `publish`—failure to include `floor_slabs` or `walls_with_openings` results in rejection.  

Current observations and environment feedback always override this skill.