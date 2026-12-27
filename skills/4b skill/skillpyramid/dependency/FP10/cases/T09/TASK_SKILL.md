# Floor Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A higher-level pattern for composing lower-level skills to build complete architectural floor plans through sequential calibration, spatial definition, and finalization.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_mosaic` or fragment-specific tools (`calibrate_east_sheet`, `calibrate_west_sheet`) to align fragments in a common frame.  
2. **Extract Axes**: Generate wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to define spatial relationships.  
3. **Build Wall Network**: Weld endpoints (`weld_endpoints`) to connect wall segments, then trace rooms (`trace_rooms`) to identify boundaries.  
4. **Resolve Door Positions**: Use `resolve_door_positions` to locate scheduled openings in model coordinates.  
5. **Cut Openings**: Apply `cut_openings` to finalize wall details with door openings.  
6. **Construct Walls and Floors**: Build floor slabs (`build_floor_slabs`), construct wall footprints (`build_wall_footprints`), and extrude walls (`extrude_walls`).  
7. **Publish**: Validate all outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) before final submission.

## Retrieved Lessons
- **floor-plan-model-construction**: Sequential calibration, axis extraction, wall network formation, and final assembly are critical for model completeness.  
- **dependency-fp10-r19**: The sequence `build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish` successfully constructs the `complete_model`.  
- **dependency-fp10-r10**: Key dependencies include `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` to define wall relationships.  
2. **Split Intersections**: Apply `split_intersections` to refine axis intersections.  
3. **Weld Endpoints**: Execute `weld_endpoints` to connect wall segments.  
4. **Trace Rooms**: Run `trace_rooms` to identify room boundaries.  
5. **Resolve Door Positions**: Call `resolve_door_positions` to map door openings.  
6. **Cut Openings**: Use `cut_openings` to finalize wall details.  
7. **Build Floors**: Execute `build_floor_slabs` for floor slabs.  
8. **Construct Walls**: Apply `build_wall_footprints` and `extrude_walls` for full-height walls.  
9. **Publish**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `complete_model` are confirmed in `available_outputs`.  

## Cautions
- **No Repeats**: Avoid reusing completed processing (e.g., `calibrate_east_sheet` if already used).  
- **Door Order**: Resolve door positions (`resolve_door_positions`) before cutting openings (`cut_openings`).  
- **Inventory Check**: Ensure all required outputs (`door_positions`, `wall_solids`, `room_boundaries`) are present before publishing.  

Current observations and environment feedback always override this skill.