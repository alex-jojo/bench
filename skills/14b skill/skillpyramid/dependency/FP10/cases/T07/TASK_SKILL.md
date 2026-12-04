# Wall Openings Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate walls with scheduled openings (`walls_with_openings`) from an assembled floor plan (`assembled_plan`) by following a validated sequence of operations.  

## Possible Strategies  
1. Construct wall footprints from the assembled plan.  
2. Extrude wall footprints into full-height solids.  
3. Resolve door positions in model coordinates.  
4. Cut openings in the wall solids to produce `walls_with_openings`.  
5. Confirm output completeness and publish.  

## Retrieved Lessons  
- **wall-component-assembly-sequence**: Confirms the critical sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` for generating `walls_with_openings`.  
- **dependency-fp10-r17**: Validates that `cut_openings` must be executed after `extrude_walls` and `resolve_door_positions` to ensure proper alignment of openings.  

## Execution Checklist  
1. **Inspect inventory** to confirm presence of `assembled_plan` and absence of `walls_with_openings`.  
2. **Build wall footprints** (`build_wall_footprints`) if `wall_footprints` is not already in inventory.  
3. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
4. **Resolve door positions** (`resolve_door_positions`) to obtain `door_positions`.  
5. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
6. **Inspect inventory** to confirm `walls_with_openings` is present.  
7. **Publish** (`publish`) when all required outputs are confirmed.  

## Cautions  
- Avoid repeating operations like `build_wall_footprints` if `wall_footprints` is already in inventory.  
- Ensure `extrude_walls` completes successfully before calling `cut_openings`.  
- Verify `door_positions` are resolved before cutting openings to prevent misalignment.  
- If `wall_network` or `wall_axes` are required for `extrude_walls` but missing, use `inspect` to identify gaps.  

Current observations and environment feedback always override this skill.