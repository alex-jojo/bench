# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with calibrated drawings, resolved door positions, and constructed walls/floors, ensuring all scheduled openings are incorporated.

## Possible Strategies
1. Verify assembled_plan and door_positions are available from starting stock.
2. Extrude wall_footprints to create wall_solids (required for door openings).
3. Cut openings in walls using door_positions to produce walls_with_openings.
4. Build floor_slabs from room_boundaries to complete the model.
5. Confirm all required outputs are present before final submission.

## Retrieved Lessons
- **dependency-fp11-r18**: Requires sequential calibration, wall network, and openings. Uses `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish`.
- **dependency-fp11-r14**: Emphasizes room boundaries and wall network construction. Uses `trace_rooms` before building walls/floors.
- **dependency-fp11-r12**: Door positions depend on wall network for accurate openings. Requires `split_intersections` and `weld_endpoints` to create `wall_network`.

## Execution Checklist
- **Confirm Inventory**: Ensure `assembled_plan`, `door_positions`, `wall_network`, `room_boundaries`, and `wall_footprints` are present.  
- **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
- **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions` to create `walls_with_openings`.  
- **Build Floors**: Execute `build_floor_slabs` to produce `floor_slabs` from `room_boundaries`.  
- **Final Validation**: Confirm `floor_slabs` and `walls_with_openings` are in inventory.  
- **Submit Model**: Use `publish` to deliver `complete_model` when all artifacts are available.

## Cautions
- **Dependency Assumptions**: Assumes `wall_network` is already available from starting stock; no need to re-extract axes or split intersections.  
- **Order Sensitivity**: `extrude_walls` must precede `cut_openings` to ensure wall_solids exist for openings.  
- **Resource Limits**: Monitor work_units (12 available) and remaining_calls (14) to avoid exceeding limits during processing.  
- **Inventory Checks**: Always verify outputs like `wall_solids` and `floor_slabs` before proceeding to next steps.  

Current observations and environment feedback always override this skill.