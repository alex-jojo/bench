# Assemble Floor and Wall Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floor slabs, walls, and scheduled door openings by sequentially applying tools, reusing intermediate artifacts, and finalizing with publication when all components are confirmed.

## Possible Strategies
1. **Calibrate fragments** (`calibrate_east_sheet`, `calibrate_west_sheet`) to generate `east_metric`, `west_metric`.  
2. **Stitch fragments** (`stitch_sheets`) to create `assembled_plan`.  
3. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to produce `wall_axes`, `split_axes`.  
4. **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
5. **Resolve door positions** (`resolve_door_positions`) using `wall_network` and `split_axes`.  
6. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
7. **Cut openings** (`cut_openings`) in `wall_solids` to produce `walls_with_openings`.  
8. **Trace rooms** (`trace_rooms`) to derive `room_boundaries`.  
9. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries`.  
10. **Publish** (`publish`) only when all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `room_boundaries`) are confirmed in the inventory.

## Retrieved Lessons
- **building-floor-plan-model**: Sequential tool application and artifact reuse are critical for assembling the model.  
- **dependency-fp01-r05**: `cut_openings` must follow `resolve_door_positions` and `extrude_walls` to ensure accurate openings.  
- **dependency-fp01-r09**: The order of processing (extrude → resolve → cut → trace → build → publish) is validated by the trajectory.  
- **dependency-fp01-r11**: `walls_with_openings` is the final deliverable, requiring explicit use of `cut_openings`.  

## Execution Checklist
- **Calibrate east and west sheets**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`.  
- **Stitch fragments**: Apply `stitch_sheets` to create `assembled_plan`.  
- **Extract and split axes**: Run `extract_wall_axes` and `split_intersections` to produce `wall_axes` and `split_axes`.  
- **Weld endpoints**: Use `weld_endpoints` to form `wall_network`.  
- **Resolve door positions**: Execute `resolve_door_positions` with `wall_network` and `split_axes`.  
- **Extrude walls**: Apply `extrude_walls` to generate `wall_solids`.  
- **Cut openings**: Use `cut_openings` on `wall_solids` to produce `walls_with_openings`.  
- **Trace rooms**: Run `trace_rooms` to derive `room_boundaries`.  
- **Build floor slabs**: Use `build_floor_slabs` with `room_boundaries`.  
- **Publish**: Only call `publish` when `walls_with_openings`, `floor_slabs`, `door_positions`, and `room_boundaries` are confirmed in the inventory.  

## Cautions
- **Avoid repeating completed processing**: Reusing already confirmed outputs (e.g., `wall_solids`) without `cut_openings` voids the candidate.  
- **Check input availability**: Ensure `wall_network`, `split_axes`, and `room_boundaries` are present before proceeding.  
- **Monitor resources**: Track work units and remaining calls to avoid exceeding limits.  
- **Order dependency**: `cut_openings` must follow `resolve_door_positions` and `extrude_walls` to ensure accurate openings.  
- **Finalize only when complete**: `publish` is valid only when all required artifacts are confirmed in the inventory.  

Current observations and environment feedback always override this skill.