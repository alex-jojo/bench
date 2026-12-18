# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated fragments, structured walls, resolved door openings, traced rooms, and generated floor slabs, ready for publication.

## Possible Strategies
1. Calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`, then stitch them into an assembled plan with `stitch_sheets`.
2. Extract wall axes with `extract_wall_axes`, split intersections via `split_intersections`, and weld endpoints to form a wall network using `weld_endpoints`.
3. Extrude wall footprints into full-height solids with `extrude_walls`, then resolve door positions in wall solids using `resolve_door_positions`.
4. Cut openings in walls with `cut_openings` using resolved door positions, and trace rooms with `trace_rooms` to define boundaries.
5. Build room floor slabs with `build_floor_slabs` after all structural elements are resolved.
6. Verify all required outputs are present before final publication.

## Retrieved Lessons
- **Floor Slabs are Foundational**: `build_floor_slabs` must execute before `publish` to satisfy the `complete_model` deliverable (dependency-fp01-r03).
- **Wall Extrusion is Critical**: `extrude_walls` must precede `cut_openings` and `resolve_door_positions` to generate valid wall solids (dependency-fp01-r08).
- **Sequential Processing Ensures Compatibility**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish` is required (dependency-fp01-r10).
- **Calibration is Prerequisite**: `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` establish a unified coordinate system (dependency-fp01-r19).
- **Layered Workflow**: Calibration → wall network → structural definition → floor slabs → publication (hierarchical-model-completion-workflow).

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare fragments.  
   - Execute `stitch_sheets` to create `assembled_plan`.  
   - *Input Check*: Confirm `source_sheets` exists in starting_stock.  

2. **Define Wall Network**  
   - Run `extract_wall_axes` to generate `wall_axes`.  
   - Use `split_intersections` to create `split_axes`.  
   - Execute `weld_endpoints` to produce `wall_network`.  

3. **Extrude and Prepare Walls**  
   - Build wall footprints with `build_wall_footprints` to generate `wall_footprints`.  
   - Extrude walls into solids using `extrude_walls` to create `wall_solids`.  
   - *Input Check*: Ensure `wall_footprints` and `wall_network` are available.  

4. **Resolve Door Openings**  
   - Locate door positions with `resolve_door_positions` to produce `door_positions`.  
   - Cut openings in walls using `cut_openings` to generate `walls_with_openings`.  
   - *Input Check*: Verify `wall_solids` and `door_positions` exist.  

5. **Trace Rooms and Build Floors**  
   - Trace room boundaries with `trace_rooms` to create `room_boundaries`.  
   - Build floor slabs using `build_floor_slabs` to generate `floor_slabs`.  
   - *Input Check*: Confirm `walls_with_openings` and `room_boundaries` are present.  

6. **Final Validation and Publication**  
   - Inspect inventory with `inspect` to confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` are available.  
   - Execute `publish` to submit the `complete_model`.  
   - *Resource Check*: Ensure remaining work_units ≥ 0 before final step.  

## Cautions
- Requires starting_stock with `source_sheets` for calibration.  
- Strict order of operations: Skipping any phase (e.g., wall extrusion) invalidates the workflow.  
- Limited work_units (12 total) necessitate efficient sequencing.  
- No tool repetition allowed; each operation is single-use.  
- Publication fails if any required output (`floor_slabs`, `walls_with_openings`, `room_boundaries`) is missing.  

Current observations and environment feedback always override this skill.