# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with calibrated drawings, extruded walls, and scheduled door openings, ensuring all required outputs are available for submission.

## Possible Strategies
1. **Assemble source sheets** using `stitch_sheets` to create an aligned plan.
2. **Calibrate fragments** with `calibrate_east_sheet` and `calibrate_west_sheet` for metric alignment.
3. **Extract and split wall axes** using `extract_wall_axes` and `split_intersections` to prepare for wall network creation.
4. **Weld wall endpoints** with `weld_endpoints` to form a continuous wall network.
5. **Extrude 2D footprints** into 3D wall solids using `extrude_walls`.
6. **Resolve door positions** relative to wall solids using `resolve_door_positions`.
7. **Cut openings** in walls using `cut_openings` with resolved door positions.
8. **Build room floor slabs** with `build_floor_slabs` after wall processing is complete.

## Retrieved Lessons
- **Sequential dependencies**: `build_floor_slabs` must precede `extrude_walls` and `cut_openings` (dependency-fp04-r16).  
- **Critical prerequisites**: `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (dependency-fp04-r17).  
- **Wall network foundation**: `weld_endpoints` must precede wall extrusion to ensure structural coherence (dependency-fp04-r10).  
- **Room alignment**: `trace_rooms` must occur before `build_floor_slabs` to ensure floor slabs match room boundaries (dependency-fp04-r12).  

## Execution Checklist
1. **Stitch sheets**: Use `stitch_sheets` to assemble source_sheets into `assembled_plan`.  
   - *Check*: Confirm `assembled_plan` is in available_outputs.  
2. **Calibrate fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - *Check*: Validate metric calibration outputs are present.  
3. **Extract wall axes**: Execute `extract_wall_axes` to generate `wall_axes`.  
   - *Check*: Ensure `wall_axes` is available.  
4. **Split axes**: Use `split_intersections` to create `split_axes` for junction handling.  
   - *Check*: Confirm `split_axes` is in inventory.  
5. **Weld endpoints**: Run `weld_endpoints` to produce `wall_network`.  
   - *Check*: Verify `wall_network` exists.  
6. **Build wall footprints**: Use `build_wall_footprints` to generate `wall_footprints`.  
   - *Check*: Confirm `wall_footprints` is available.  
7. **Extrude walls**: Execute `extrude_walls` to create `wall_solids`.  
   - *Check*: Ensure `wall_solids` is present.  
8. **Resolve door positions**: Run `resolve_door_positions` to produce `door_positions`.  
   - *Check*: Validate `door_positions` is in inventory.  
9. **Cut openings**: Use `cut_openings` to generate `walls_with_openings`.  
   - *Check*: Confirm `walls_with_openings` is available.  
10. **Build floor slabs**: Execute `build_floor_slabs` to create `floor_slabs`.  
    - *Check*: Ensure `floor_slabs` is present.  
11. **Publish**: Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed.  

## Cautions
- **No repeating steps**: Reusing completed operations (e.g., re-calibrating fragments) voids the candidate.  
- **Prerequisite validation**: Missing inputs (e.g., `wall_solids` for `cut_openings`) cause failure.  
- **Order dependency**: Wall extrusion must precede door positioning and opening cuts.  
- **Inventory completeness**: Submission requires all outputs from the starting stock and intermediate steps.  
- **Calibration requirement**: Both east and west fragments must be calibrated before assembling.  

Current observations and environment feedback always override this skill.