# Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Integrate architectural elements (floors, walls, doors) into a unified model through sequential structural, spatial, and calibration processes, ensuring all required outputs are confirmed before publication.

## Possible Strategies
1. Calibrate east/west fragments using `calibrate_east_sheet` and `calibrate_west_sheet` to establish metric alignment.  
2. Stitch fragments into a common frame with `stitch_sheets` to create `assembled_plan`.  
3. Build structural components:  
   - Use `build_floor_slabs` to generate floor slabs.  
   - Use `extrude_walls` to create full-height wall solids.  
4. Resolve door openings:  
   - Apply `resolve_door_positions` to map scheduled openings.  
   - Execute `cut_openings` to modify walls with door placements.  
5. Finalize with `publish` only after all required artifacts are confirmed.  

## Retrieved Lessons
- **complete-model-construction**: Workflow structure for sequential integration.  
- **dependency-fp06-r03**: Necessity of `build_floor_slabs` for floor integration.  
- **dependency-fp06-r16**: Valid sequence of `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.  

## Execution Checklist
1. **Calibrate Fragments**:  
   - Run `calibrate_east_sheet` (produces `east_metric`) if fragments are misaligned.  
   - Run `calibrate_west_sheet` (produces `west_metric`) if needed.  

2. **Stitch Sheets**:  
   - Use `stitch_sheets` to register fragments into `assembled_plan`.  

3. **Build Structural Components**:  
   - Run `build_floor_slabs` (produces `floor_slabs`) to create floor structures.  
   - Run `extrude_walls` (produces `wall_solids`) to generate wall solids.  

4. **Resolve Door Openings**:  
   - Use `resolve_door_positions` (produces `door_positions`) to locate openings.  
   - Execute `cut_openings` (produces `walls_with_openings`) to modify walls.  

5. **Trace Rooms**:  
   - Run `trace_rooms` (produces `room_boundaries`) to identify room boundaries.  

6. **Finalize**:  
   - Confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are in `available_outputs`.  
   - Use `publish` to export `complete_model`.  

## Cautions
- **Single-use processing**: Do not repeat steps like `calibrate_east_sheet` or `build_floor_slabs` once completed.  
- **Resource limits**: Track work units (starting at 12) to avoid exceeding capacity.  
- **Missing outputs**: `floor_slabs` is critical for `complete_model` validation; omitting it invalidates submission.  
- **Order dependency**: `cut_openings` requires `resolve_door_positions` and `extrude_walls` to be completed first.  
- **Calibration**: If `metric_mosaic` is already in starting_stock, avoid redundant calibration steps.  

Current observations and environment feedback always override this skill.