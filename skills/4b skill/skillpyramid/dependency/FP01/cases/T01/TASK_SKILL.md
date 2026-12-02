# Complete Model Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by integrating calibrated fragments, resolving spatial relationships, and validating final outputs.

## Possible Strategies
1. Calibrate east and west fragments to establish metric consistency.
2. Stitch fragments into an assembled plan for unified reference.
3. Extract wall axes and split intersections to define wall networks.
4. Weld endpoints to create coherent wall networks.
5. Resolve door positions to map openings to model coordinates.
6. Cut openings in walls to finalize openings.
7. Build floor slabs for enclosed rooms.
8. Validate all artifacts in the inventory before publishing.

## Retrieved Lessons
- **Calibration sequence**: Calibrate east and west sheets first (calibrate_east_sheet, calibrate_west_sheet) to ensure metric consistency.
- **Door position mapping**: Use wall_network (from weld_endpoints) and assembled_plan (from stitch_sheets) to resolve door positions.
- **Opening cutting**: Cut openings (cut_openings) after resolving door positions to generate walls_with_openings.

## Execution Checklist
1. **Calibrate fragments**: 
   - Call `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch fragments**: 
   - Call `stitch_sheets` to produce `assembled_plan`.
3. **Extract and split axes**: 
   - Call `extract_wall_axes` and `split_intersections` to produce `wall_axes` and `split_axes`.
4. **Weld endpoints**: 
   - Call `weld_endpoints` to produce `wall_network`.
5. **Resolve door positions**: 
   - Call `resolve_door_positions` to produce `door_positions` (requires `wall_network` and `assembled_plan`).
6. **Cut openings**: 
   - Call `cut_openings` to produce `walls_with_openings` (requires `door_positions` and `wall_solids`).
7. **Build floor slabs**: 
   - Call `build_floor_slabs` to produce `floor_slabs` (requires `room_boundaries` from `trace_rooms`).
8. **Validate and publish**: 
   - Call `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in the inventory.

## Cautions
- **Order dependencies**: Ensure `cut_openings` is executed after `resolve_door_positions` and `wall_solids` are available.
- **Single-use processing**: Do not repeat completed tools (e.g., `weld_endpoints` already produced `wall_network`).
- **Missing outputs**: If `walls_with_openings` is missing, explicitly call `cut_openings` to generate it.
- **Resource limits**: Track work units and calls to avoid exceeding the 12 work units and 14 calls allowed.
- **Final validation**: `publish` is only permitted when all required artifacts are confirmed in the inventory.

Current observations and environment feedback always override this skill.