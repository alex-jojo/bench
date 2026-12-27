# Sequential Integration of Structural and Spatial Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Unify sequential wall and room processing to assemble a complete floor-plan model through structured architectural workflows. The goal is to integrate structural elements (walls, floors) with spatial organization (rooms, door openings) using available outputs and tools.

## Possible Strategies
1. **Leverage existing wall network**: Use `wall_network` from starting_stock to extrude walls and generate full-height wall solids.  
2. **Integrate door openings**: Apply `door_positions` to cut scheduled openings in walls.  
3. **Build floor slabs**: Use `room_boundaries` to define room floors.  
4. **Confirm final output**: Ensure all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed before publishing.  

## Retrieved Lessons
- **construct-floor-plan-model**: Emphasizes sequential integration of wall network → room boundaries → floor slabs → door openings.  
- **dependency-fp08-r13**: Confirms that `weld_endpoints` and `wall_network` are prerequisites for wall-related operations.  
- **dependency-fp08-r20**: Validates that `build_floor_slabs` and `cut_openings` are critical for final model assembly.  

## Execution Checklist
1. **Extrude walls**: Use `extrude_walls` with `wall_network` to generate `wall_solids`.  
2. **Cut door openings**: Apply `cut_openings` with `door_positions` to create `walls_with_openings`.  
3. **Build floor slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`.  
4. **Publish model**: Call `publish` only after confirming `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in the inventory.  

## Cautions
- **Avoid redundant steps**: Do not re-run `weld_endpoints` or `split_intersections` if already in starting_stock.  
- **Input availability**: Ensure `room_boundaries` and `door_positions` are resolved before cutting openings.  
- **Resource constraints**: Use `work_units` efficiently; leftover units do not affect validity.  
- **Publication trigger**: `publish` is valid only when all required artifacts are confirmed.  

Current observations and environment feedback always override this skill.