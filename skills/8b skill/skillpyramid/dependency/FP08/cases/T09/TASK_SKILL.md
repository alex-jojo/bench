# Complete Model Assembly with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with integrated floor slabs, walls, and scheduled door openings from fragmented drawings, ensuring all required outputs are present before submission.

## Possible Strategies
1. **Calibrate Fragments**: Ensure assembled_plan is calibrated using `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` if necessary.  
2. **Construct Walls**: Build wall footprints (`build_wall_footprints`), extrude them into full-height solids (`extrude_walls`), and trace room boundaries (`trace_rooms`).  
3. **Integrate Floors**: Construct floor slabs (`build_floor_slabs`) based on room boundaries.  
4. **Resolve Openings**: Locate door positions (`resolve_door_positions`) and cut openings in walls (`cut_openings`).  
5. **Finalize**: Verify all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present before publishing.

## Retrieved Lessons
- **Sequential Dependency**: `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` (from dependency-fp08-r16).  
- **Prerequisites**: `wall_solids` (from `extrude_walls`) is required for `trace_rooms`; `door_positions` (from `resolve_door_positions`) is required for `cut_openings`.  
- **Validation**: `publish` succeeds only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory (from complete-model-assembly-workflow).  

## Execution Checklist
1. **Inspect Inventory**: Confirm `assembled_plan` and `source_sheets` are available.  
2. **Calibrate Sheets**: Use `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` if `metric_mosaic` or `assembled_plan` is not yet calibrated.  
3. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints`.  
4. **Extrude Walls**: Run `extrude_walls` to create `wall_solids` from `wall_footprints` and `wall_network`.  
5. **Trace Rooms**: Use `trace_rooms` on `wall_solids` to produce `room_boundaries`.  
6. **Build Floors**: Run `build_floor_slabs` using `room_boundaries` and `wall_footprints`.  
7. **Resolve Doors**: Execute `resolve_door_positions` to determine door placements.  
8. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions`.  
9. **Verify Outputs**: Ensure `floor_slabs`, `walls_with_openings`, and `room_boundaries` are in inventory.  
10. **Publish**: Use `publish` to deliver the `complete_model` once all prerequisites are met.  

## Cautions
- **Missing Prerequisites**: Skipping `extrude_walls` or `resolve_door_positions` will prevent successful `publish`.  
- **Order Sensitivity**: Reordering steps (e.g., building floors before walls) may cause conflicts.  
- **Calibration Dependency**: If `assembled_plan` is incomplete, calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) must be executed first.  
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding limits during processing.  

Current observations and environment feedback always override this skill.