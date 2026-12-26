# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a complete floor-plan model (`complete_model`) by composing room boundaries, wall solids with door openings, and calibrated drawing fragments.  

## Possible Strategies  
1. **Calibrate drawing fragments**: Ensure both `east_metric` and `west_metric` are available to assemble the plan.  
2. **Generate room boundaries**: Process wall networks via `split_intersections`, `weld_endpoints`, and `trace_rooms`.  
3. **Construct walls**: Use `build_wall_footprints` → `extrude_walls` to generate `wall_solids`, then resolve door positions and cut openings.  
4. **Build floors**: Use `build_floor_slabs` with confirmed `room_boundaries`.  
5. **Final calibration**: Stitch sheets and calibrate the assembled plan to produce `metric_mosaic`.  
6. **Publish**: Confirm presence of `floor_slabs`, `walls_with_openings`, and `metric_mosaic` before submission.  

## Retrieved Lessons  
- **generate-room-boundaries**: Requires `split_intersections`, `weld_endpoints`, and `trace_rooms` to derive `room_boundaries` from wall networks.  
- **dependency-fp11-r18**: Confirms the sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` for `walls_with_openings`.  
- **dependency-fp11-r08**: Validates that `extrude_walls` and `cut_openings` are required for final wall geometry.  
- **dependency-fp11-r14**: Highlights the necessity of `room_boundaries` before floor or wall construction.  

## Execution Checklist  
1. **Calibrate west fragment**: If `west_metric` is missing, run `calibrate_west_sheet` (requires `source_sheets`).  
2. **Stitch drawing fragments**: Use `stitch_sheets` with `east_metric`, `west_metric`, and `source_sheets` to produce `assembled_plan`.  
3. **Generate room boundaries**:  
   - Run `split_intersections` on `wall_axes` (requires `extract_wall_axes` output).  
   - Execute `weld_endpoints` to form continuous wall segments.  
   - Use `trace_rooms` to identify enclosed rooms and produce `room_boundaries`.  
4. **Construct walls with openings**:  
   - Build wall footprints via `build_wall_footprints` (requires `wall_network`).  
   - Extrude walls into solids using `extrude_walls`.  
   - Resolve door positions with `resolve_door_positions` (requires `assembled_plan`).  
   - Cut openings in `wall_solids` using `cut_openings` to produce `walls_with_openings`.  
5. **Build floor slabs**: Run `build_floor_slabs` using `room_boundaries`.  
6. **Calibrate final model**: Use `calibrate_mosaic` on `assembled_plan` to produce `metric_mosaic`.  
7. **Publish**: Confirm `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are in inventory. Use `publish` to submit the `complete_model`.  

## Cautions  
- Avoid repeating operations listed in `episode_completed_operations` (e.g., `build_wall_footprints` if already executed).  
- Ensure `west_metric` is generated before `stitch_sheets` if missing from starting_stock.  
- Do not cut openings (`cut_openings`) before `extrude_walls` completes.  
- Verify `room_boundaries` exist before building floors or walls.  
- If `wall_network` is incomplete, `trace_rooms` may fail; ensure `split_axes` and `weld_endpoints` are completed.  

Current observations and environment feedback always override this skill.