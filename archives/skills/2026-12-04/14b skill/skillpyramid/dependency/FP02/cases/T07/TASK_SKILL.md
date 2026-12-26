# Extrude Walls and Cut Openings Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `walls_with_openings` by extruding walls and cutting scheduled openings, following a validated sequence of operations.  

## Possible Strategies  
1. **Build wall footprints** to establish foundational wall geometry (if `wall_network` is not already available).  
2. **Extrude walls** to create full-height wall solids (`wall_solids`).  
3. **Resolve door positions** to determine coordinates for openings (`door_positions`).  
4. **Cut openings** in the wall solids to produce `walls_with_openings`.  
5. **Publish** the final output once `walls_with_openings` is confirmed in inventory.  

## Retrieved Lessons  
- **extrude-walls-cut-openings-sequence**: Confirms that `extrude_walls` must precede `resolve_door_positions` and `cut_openings` to ensure geometric validity.  
- **dependency-fp02-r17**: Highlights that `assembled_plan` is foundational for wall operations, and `build_wall_footprints` is required to generate `wall_network` if not already present.  
- **dependency-fp02-r19**: Emphasizes that `walls_with_openings` is the final output and must be confirmed before submission.  

## Execution Checklist  
1. **Check inventory**: Confirm `assembled_plan` is available (from starting_stock).  
2. **Build wall footprints**: If `wall_network` is missing, call `build_wall_footprints` to generate it.  
3. **Extrude walls**: Call `extrude_walls` to produce `wall_solids`.  
4. **Resolve door positions**: Call `resolve_door_positions` to generate `door_positions`.  
5. **Cut openings**: Call `cut_openings` to produce `walls_with_openings`.  
6. **Verify inventory**: Ensure `walls_with_openings` is in the confirmed inventory.  
7. **Publish**: Use `publish` to submit the deliverable.  

## Cautions  
- **Order dependency**: `extrude_walls` must precede `resolve_door_positions` and `cut_openings`. Repeating or reordering these steps voids the candidate.  
- **Single-use processing**: Reusing `wall_solids` from prior processing is invalid.  
- **Inventory checks**: Submit only after confirming `walls_with_openings` is present.  
- **Resource constraints**: Ensure sufficient work units (12 available) to complete all steps.  

Current observations and environment feedback always override this skill.