# Wall Openings Cutting Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To generate walls_with_openings by extruding walls from available wall axes and cutting scheduled openings using door positions derived from axis intersections.

## Possible Strategies
1. **Generate Wall Solids**: Use wall_axes to extrude walls into full-height solids.
2. **Resolve Door Positions**: Extract door openings from wall_network and split_axes.
3. **Cut Openings**: Modify wall_solids with door positions to produce walls_with_openings.
4. **Publish**: Confirm all artifacts are in inventory before finalizing.

## Retrieved Lessons
- **Use wall_axes for extrusion** (dependency-fp08-r13): Wall axes are critical for defining wall boundaries.
- **Leverage split_axes for axis processing** (dependency-fp08-r16): Split axes refine intersections for accurate door positioning.
- **Follow sequential processing** (floor-plan-sequential-construction): Ensure steps are executed in order to avoid voided operations.

## Execution Checklist
1. **Weld Endpoints** (weld_endpoints): Join wall axes and split_axes to create wall_network.  
   - Requires: wall_axes, split_axes.  
   - Output: wall_network.  

2. **Resolve Door Positions** (resolve_door_positions): Locate openings in model coordinates using wall_network and split_axes.  
   - Requires: wall_network, split_axes.  
   - Output: door_positions.  

3. **Extrude Walls** (extrude_walls): Generate full-height wall_solids from wall_axes.  
   - Requires: wall_axes.  
   - Output: wall_solids.  

4. **Cut Openings** (cut_openings): Modify wall_solids with door_positions to produce walls_with_openings.  
   - Requires: wall_solids, door_positions.  
   - Output: walls_with_openings.  

5. **Publish** (publish): Confirm walls_with_openings is in inventory and submit the deliverable.  

## Cautions
- **Single-use processing**: Each step can only be applied once. Repeating steps voids the candidate.  
- **Input dependency**: Missing inputs (e.g., wall_network) will prevent subsequent steps.  
- **Order critical**: Steps must follow the sequence to ensure valid outputs.  
- **Resource limits**: Work units and calls are limited; prioritize essential steps.  

Current observations and environment feedback always override this skill.