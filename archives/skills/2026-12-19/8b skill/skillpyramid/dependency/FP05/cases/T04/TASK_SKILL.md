# Wall Openings Creation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall_network into solids, resolving door positions using network geometry, then cutting openings from wall solids using door positions.

## Possible Strategies
1. **Extrude Walls**: Convert existing wall_network into wall_solids using `extrude_walls`  
2. **Resolve Door Positions**: Use wall_network to determine door placements via `resolve_door_positions`  
3. **Cut Openings**: Apply resolved door positions to wall_solids with `cut_openings`

## Retrieved Lessons
- **Extrusion Requirement** (dependency-fp05-r19): wall_solids are mandatory prerequisite for cutting openings  
- **Network Dependency** (floor-plan-model-assembly): wall_network must exist before door positioning  
- **Sequencing** (dependency-fp05-r14): door resolution must precede opening cuts  

## Execution Checklist
1. **Confirm wall_network availability** (already in starting_stock)  
2. **Execute `extrude_walls`** to produce wall_solids  
3. **Run `resolve_door_positions`** using wall_network  
4. **Perform `cut_openings`** with wall_solids and door_positions  
5. **Verify walls_with_openings** in inventory before publishing  

## Cautions
- Requires wall_network as prerequisite; missing wall_solids will block opening cuts  
- Cannot reuse `split_intersections`/`weld_endpoints` if wall_network is already complete  
- Ensure all steps use unique outputs; repeating operations voids the candidate  

Current observations and environment feedback always override this skill.