# Floor-Plan Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural model assembly requiring sequential processing of wall/room components, including axis extraction, intersection splitting, door positioning, and opening cutting.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to generate east_metric and west_metric, then stitch sheets into assembled_plan.
2. **Extract and Split Axes**: Use `extract_wall_axes` and `split_intersections` to define wall boundaries and refine intersections.
3. **Weld Endpoints**: Join coincident endpoints into a wall network (`weld_endpoints`).
4. **Build Wall Footprints**: Use `build_wall_footprints` with wall_axes and split_axes.
5. **Trace Rooms**: Identify room boundaries from wall_network (`trace_rooms`).
6. **Resolve Door Positions**: Locate openings in model coordinates (`resolve_door_positions`).
7. **Cut Openings**: Modify wall_solids with door positions (`cut_openings`).
8. **Build Floors**: Use `build_floor_slabs` with room_boundaries and wall_footprints.
9. **Publish**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) before exporting.

## Retrieved Lessons
- **floor-plan-sequential-construction**: Fixed order workflow for wall/room components.
- **dependency-fp08-r06**: Door openings require explicit `cut_openings` after resolving positions.
- **dependency-fp08-r14**: `cut_openings` depends on `door_positions` and `wall_solids`.

## Execution Checklist
1. **Calibrate East Sheet**: `calibrate_east_sheet` (produces `east_metric`)  
2. **Calibrate West Sheet**: `calibrate_west_sheet` (produces `west_metric`)  
3. **Stitch Sheets**: `stitch_sheets` (produces `assembled_plan`)  
4. **Extract Wall Axes**: `extract_wall_axes` (produces `wall_axes`)  
5. **Split Intersections**: `split_intersections` (produces `split_axes`)  
6. **Weld Endpoints**: `weld_endpoints` (produces `wall_network`)  
7. **Build Wall Footprints**: `build_wall_footprints` (uses `wall_axes` and `split_axes`)  
8. **Trace Rooms**: `trace_rooms` (uses `wall_network` and `split_axes`)  
9. **Resolve Door Positions**: `resolve_door_positions` (produces `door_positions`)  
10. **Cut Openings**: `cut_openings` (uses `door_positions` and `wall_solids`)  
11. **Build Floor Slabs**: `build_floor_slabs` (uses `room_boundaries` and `wall_footprints`)  
12. **Publish**: `publish` (requires `floor_slabs`, `walls_with_openings`, and `complete_model` in inventory)

## Cautions
- **Order Dependency**: Missing any step (e.g., `weld_endpoints` before `build_wall_footprints`) voids the release candidate.  
- **Single-Use Processing**: Reusing tools like `cut_openings` voids the candidate.  
- **Door Positioning**: `resolve_door_positions` must precede `cut_openings`.  
- **Calibration**: If `assembled_plan` or `metric_mosaic` are missing, calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) may be required.  
- **Resource Management**: Track work_units and release_candidates to avoid voiding the candidate.  

Current observations and environment feedback always override this skill.