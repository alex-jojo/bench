# Deliver Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct walls with all scheduled openings cut by sequentially processing architectural elements, ensuring all prerequisites are met before final publication.

## Possible Strategies
1. **Wall Network Formation**: Use `split_intersections` and `weld_endpoints` to create a coherent wall network from available axes.
2. **Wall Footprint Construction**: Build wall footprints from source sheets using `build_wall_footprints`.
3. **Extrusion**: Generate full-height wall solids with `extrude_walls`.
4. **Room Boundaries**: Trace rooms to define spatial relationships using `trace_rooms`.
5. **Door Positioning**: Resolve door positions using wall network and room boundaries with `resolve_door_positions`.
6. **Opening Integration**: Cut openings in wall solids based on resolved door positions with `cut_openings`.
7. **Final Validation**: Confirm all required outputs are present before publishing.

## Retrieved Lessons
- **Sequential Processing**: Steps must execute in strict order (split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings) to ensure dependencies are met.
- **Calibration Dependency**: The presence of `west_metric` in starting stock implies prior calibration (e.g., `calibrate_west_sheet`) is complete.
- **Extrusion Requirement**: `cut_openings` requires wall_solids produced by `extrude_walls`, not raw wall footprints.
- **Door Position Prerequisite**: `resolve_door_positions` depends on both `wall_network` and `room_boundaries`.

## Execution Checklist
1. **Check Initial Inventory**: Confirm `source_sheets` and `west_metric` are available (starting stock).  
2. **Form Wall Network**:  
   - Use `split_intersections` on wall axes (if available) → `split_axes`.  
   - Apply `weld_endpoints` to join coincident endpoints → `wall_network`.  
3. **Build Wall Footprints**:  
   - Execute `build_wall_footprints` using `source_sheets` → `wall_footprints`.  
4. **Extrude Walls**:  
   - Run `extrude_walls` on `wall_footprints` → `wall_solids`.  
5. **Trace Rooms**:  
   - Use `trace_rooms` to identify room boundaries → `room_boundaries`.  
6. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` with `wall_network` and `room_boundaries` → `door_positions`.  
7. **Cut Openings**:  
   - Apply `cut_openings` to `wall_solids` using `door_positions` → `walls_with_openings`.  
8. **Final Validation**:  
   - Inspect inventory with `inspect` to confirm `walls_with_openings` is present.  
   - Use `publish` only when `walls_with_openings` is confirmed in `available_outputs`.

## Cautions
- **Missing Inputs**: Skipping any prerequisite step (e.g., omitting `split_intersections`) voids the candidate.  
- **Single-Use Tools**: Repeating completed steps (e.g., re-calibrating `west_metric`) ends the order.  
- **Resource Limits**: Monitor remaining calls and work units; 14 calls and 12 work units are available.  
- **Calibration Dependency**: If `assembled_plan` is missing, `stitch_sheets` or `calibrate_mosaic` may be required.  
- **Order Sensitivity**: `resolve_door_positions` and `cut_openings` must follow extrusion and network formation.  

Current observations and environment feedback always override this skill.