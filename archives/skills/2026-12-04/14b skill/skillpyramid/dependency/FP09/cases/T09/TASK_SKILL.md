# Model Completion with Door Openings  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a complete model (`complete_model`) with room floors and walls that include all scheduled door openings by calibrating drawing fragments, assembling the structural base, and executing sequential construction steps.  

## Possible Strategies  
1. **Calibrate drawing fragments** to ensure metric alignment.  
2. **Assemble a unified plan** by stitching fragments and processing wall axes.  
3. **Construct floor slabs** after validating room boundaries.  
4. **Generate wall solids** and cut openings based on door positions.  
5. **Publish** only when all required outputs are confirmed.  

## Retrieved Lessons  
- **dependency-fp09-r03**: Floor slabs must be explicitly built before final publication, even if walls_with_openings are present.  
- **dependency-fp09-r08**: Door positioning (`resolve_door_positions`) must precede wall cutting (`cut_openings`) to ensure openings align with the model.  
- **dependency-fp09-r04**: Extrude walls (`extrude_walls`) before cutting openings to avoid invalid geometry.  

## Execution Checklist  
1. **Calibrate west fragment**: Use `calibrate_west_sheet` to produce `west_metric` (if not already in starting_stock).  
2. **Stitch fragments**: Run `stitch_sheets` to generate `assembled_plan` from `east_metric` and `west_metric`.  
3. **Process wall axes**: Execute `extract_wall_axes` to produce `wall_axes`, then `split_intersections` to create `split_axes`.  
4. **Trace room boundaries**: Use `trace_rooms` to generate `room_boundaries` (required for floor slab construction).  
5. **Build wall footprints**: Run `build_wall_footprints` to create `wall_footprints` (or reuse existing if available).  
6. **Generate wall solids**: Execute `extrude_walls` using `wall_footprints` to produce `wall_solids`.  
7. **Resolve door positions**: Use `resolve_door_positions` to obtain `door_positions` from the plan.  
8. **Cut wall openings**: Run `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
9. **Construct floor slabs**: Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.  
10. **Validate inventory**: Confirm `floor_slabs` and `walls_with_openings` are present.  
11. **Publish model**: Use `publish` to export the `complete_model` deliverable.  

## Cautions  
- **Avoid repeating operations**: Once `floor_slabs` or `walls_with_openings` are confirmed, do not rerun their respective tools.  
- **Verify calibration first**: Ensure `assembled_plan` and `split_axes` are complete before proceeding to wall or floor construction.  
- **Door positions precede cutting**: `resolve_door_positions` must be executed before `cut_openings` to avoid misaligned openings.  
- **Check starting_stock**: If `west_metric` is missing, calibrate_west_sheet is mandatory; otherwise, skip.  

Current observations and environment feedback always override this skill.