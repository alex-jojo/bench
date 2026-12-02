# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform sequential structural modeling to generate walls_with_openings by extruding walls, resolving door positions, and cutting scheduled openings.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from wall_axes and wall_network.  
2. **Resolve Door Positions**: Identify scheduled openings in model coordinates using wall_solids.  
3. **Cut Openings**: Modify walls_solids to include scheduled openings based on door_positions.  

## Retrieved Lessons
- **extrude_walls**: Produces wall_solids (prerequisite for cut_openings).  
- **resolve_door_positions**: Generates door_positions (required input for cut_openings).  
- **cut_openings**: Directly produces walls_with_openings when provided with wall_solids and door_positions.  

## Execution Checklist
1. **Confirm wall_solids availability**: Use `extrude_walls` if not already present in the inventory.  
2. **Resolve door positions**: Execute `resolve_door_positions` to generate door_positions.  
3. **Cut openings**: Apply `cut_openings` with wall_solids and door_positions to produce walls_with_openings.  
4. **Publish result**: Call `publish` only when walls_with_openings is confirmed in the inventory.  

## Cautions
- **Dependency order**: Ensure `extrude_walls` runs before `cut_openings`.  
- **Input validation**: Verify `wall_solids` and `door_positions` exist before attempting `cut_openings`.  
- **Single-use processing**: Do not reuse `cut_openings` or other tools beyond their specified output.  
- **Inventory checks**: Always confirm required outputs (e.g., `walls_with_openings`) are present before publication.  

Current observations and environment feedback always override this skill.