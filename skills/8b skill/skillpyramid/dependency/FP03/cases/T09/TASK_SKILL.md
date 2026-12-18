# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with integrated floor slabs, extruded walls, and door openings using the provided drawing fragments and structural tools.

## Possible Strategies
1. **Sheet Assembly & Calibration**: 
   - Use `stitch_sheets` to combine east/west fragments into `assembled_plan`
   - Skip calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) as `east_metric` is already in starting stock

2. **Structural Foundation**: 
   - Build wall footprints (`build_wall_footprints`) → extrude to full-height solids (`extrude_walls` → `wall_solids`)
   - Create floor slabs (`build_floor_slabs`) after structural elements are defined

3. **Opening Integration**: 
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) for network
   - Trace room boundaries (`trace_rooms`) to define spatial relationships
   - Resolve door positions (`resolve_door_positions`) using network and boundaries
   - Cut openings in wall solids (`cut_openings`) to produce `walls_with_openings`

4. **Finalization**: 
   - Verify all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) are present
   - Use `publish` to export the complete model

## Retrieved Lessons
- **Dependency Chain**: `build_wall_footprints → extrude_walls → cut_openings` is critical for wall solids with openings (from dependency-fp03-r16)
- **Door Position Requirements**: `resolve_door_positions` needs `assembled_plan`, `wall_network`, and `room_boundaries` (from dependency-fp03-r03)
- **Sequence Constraints**: `trace_rooms` must precede `resolve_door_positions` to define spatial relationships (from dependency-fp03-r11)
- **Publish Validation**: Requires all structural elements (`floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present (from dependency-fp03-r19)

## Execution Checklist
- [ ] Confirm `assembled_plan` exists (from `stitch_sheets`)  
- [ ] Execute `build_wall_footprints` → produces `wall_footprints`  
- [ ] Run `extrude_walls` → generates `wall_solids`  
- [ ] Perform `extract_wall_axes` → creates `wall_axes`  
- [ ] Apply `split_intersections` → produces `split_axes`  
- [ ] Use `weld_endpoints` → forms `wall_network`  
- [ ] Run `trace_rooms` → generates `room_boundaries`  
- [ ] Execute `resolve_door_positions` → produces `door_positions`  
- [ ] Apply `cut_openings` → creates `walls_with_openings`  
- [ ] Confirm `build_floor_slabs` produces `floor_slabs`  
- [ ] Verify all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present  
- [ ] Use `publish` to finalize `complete_model`

## Cautions
- Missing `assembled_plan` or `wall_network` will block door position resolution  
- Repeating any step (e.g., `resolve_door_positions`) after successful execution voids the model  
- Insufficient work units (currently 12) may block critical operations like extrusion or publishing  
- Calibration steps (`calibrate_mosaic`) are optional here due to existing `east_metric` in starting stock  

Current observations and environment feedback always override this skill.