# Wall Openings Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by resolving door positions, preparing the wall network, and cutting openings in wall solids.

## Possible Strategies
1. Prepare the wall network using axis extraction, intersection splitting, and endpoint welding.
2. Resolve door positions using room boundaries and wall network data.
3. Extrude wall footprints to create full-height wall solids.
4. Cut openings in wall solids using resolved door positions.

## Retrieved Lessons
- **Dependency-FP07-R14**: Wall-network preparation (split_intersections, weld_endpoints, build_wall_footprints, trace_rooms) is required before door position resolution.
- **Dependency-FP07-R04**: Door positions must be resolved before cutting openings in wall solids.
- **Dependency-FP07-R09**: `cut_openings` must precede `publish` to ensure valid walls_with_openings.

## Execution Checklist
1. **Check Prerequisites**: Confirm `source_sheets` and `west_metric` are available (starting stock).  
2. **Extract Wall Axes**: Execute `extract_wall_axes` to generate `wall_axes`.  
3. **Split Intersections**: Run `split_intersections` to produce `split_axes`.  
4. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network`.  
5. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints`.  
6. **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries`.  
7. **Resolve Door Positions**: Apply `resolve_door_positions` to create `door_positions` using `wall_network` and `room_boundaries`.  
8. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
9. **Cut Openings**: Run `cut_openings` to finalize `walls_with_openings` using `wall_solids` and `door_positions`.  
10. **Publish**: Use `publish` to submit `walls_with_openings` once confirmed in inventory.

## Cautions
- Ensure all wall network preparation steps (steps 2–5) complete successfully before resolving door positions.  
- Verify `wall_solids` and `door_positions` are present before executing `cut_openings`.  
- Avoid redundant processing; each tool is single-use.  
- If `walls_with_openings` is missing, recheck prerequisites and restart from the last confirmed step.  
Current observations and environment feedback always override this skill.