# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings by sequentially processing spatial data, wall structures, and calibration artifacts.

## Possible Strategies
1. **Wall Preparation**: Extrude wall footprints into 3D solids using `extrude_walls` to create `wall_solids`.  
2. **Door Integration**: Resolve door positions using `resolve_door_positions` (requires `wall_network` and `room_boundaries`) before cutting openings.  
3. **Opening Creation**: Use `cut_openings` to generate `walls_with_openings` with precise door placements.  
4. **Floor Construction**: Trace room boundaries via `trace_rooms` to define floor slab geometry, then build slabs with `build_floor_slabs`.  
5. **Calibration**: Verify `assembled_plan` alignment via `stitch_sheets` and calibrate fragments if metric alignment is incomplete.  
6. **Final Assembly**: Publish `complete_model` only after validating all dependencies (`walls_with_openings`, `floor_slabs`, `room_boundaries`).

## Retrieved Lessons
- **Sequential Dependency Management**: `extrude_walls → resolve_door_positions → cut_openings` ensures wall solids are ready for openings (from `sequential-processing-complete-model-assembly`).  
- **Wall-Door Synergy**: `resolve_door_positions` requires both `wall_network` and `room_boundaries` for accurate opening placement (from `dependency-fp07-r12`).  
- **Openings Workflow**: `split_intersections → weld_endpoints → extrude_walls → trace_rooms → cut_openings` forms a validated path for openings (from `dependency-fp07-r06`).  
- **Calibration Priority**: If `assembled_plan` lacks metric alignment, use `calibrate_east_sheet`/`calibrate_west_sheet` before `stitch_sheets` (from `dependency-fp07-r16`).  

## Execution Checklist
- **Verify Inputs**: Confirm `assembled_plan`, `door_positions`, `wall_network`, and `room_boundaries` are in inventory.  
- **Extrude Walls**: Run `extrude_walls` to produce `wall_solids` (required for `cut_openings`).  
- **Resolve Doors**: Execute `resolve_door_positions` after `wall_network` and `room_boundaries` are confirmed.  
- **Cut Openings**: Use `cut_openings` with `door_positions` and `wall_solids` to generate `walls_with_openings`.  
- **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries` before `build_floor_slabs`.  
- **Build Floors**: Execute `build_floor_slabs` using `room_boundaries` for slab geometry.  
- **Calibrate Plan**: If `metric_mosaic` is missing, use `calibrate_mosaic` after `stitch_sheets` aligns fragments.  
- **Publish Model**: Only call `publish` when `walls_with_openings`, `floor_slabs`, and `room_boundaries` are confirmed in inventory.  

## Cautions
- **Single-Use Rule**: Repeating steps like `extrude_walls` or `resolve_door_positions` voids the candidate.  
- **Calibration Dependency**: Skip `calibrate_east_sheet`/`calibrate_west_sheet` if `assembled_plan` is already metric-aligned.  
- **Resource Limits**: Monitor work_units (12 available) for operations like `extrude_walls` (1 unit) and `cut_openings` (1 unit).  
- **Order Sensitivity**: `trace_rooms` must precede `build_floor_slabs`; reverse order invalidates `floor_slabs`.  

Current observations and environment feedback always override this skill.