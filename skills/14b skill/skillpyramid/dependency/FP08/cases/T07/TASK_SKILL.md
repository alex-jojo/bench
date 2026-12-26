# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut from an assembled plan using pre-existing wall network and room boundary definitions

## Possible Strategies
1. Reuse wall network generation to establish structural framework
2. Build wall footprints from network
3. Extrude walls to full height
4. Resolve door positions in model coordinates
5. Cut openings in wall solids
6. Submit final deliverable when inventory is complete

## Retrieved Lessons
- From dependency-fp08-r05: Requires wall_network to generate wall_footprints before extruding walls
- From dependency-fp08-r03: Must verify wall_solids exists before cutting openings
- From dependency-fp08-r10: Requires resolving door positions before executing cut_openings

## Execution Checklist
1. [reuse skill: wall-network-and-room-boundary-generation] to establish wall_network and room_boundaries
2. Build wall footprints using wall_network (build_wall_footprints)
3. Extrude walls to full height (extrude_walls) to generate wall_solids
4. Resolve door positions in model coordinates (resolve_door_positions)
5. Cut scheduled openings in wall_solids (cut_openings)
6. Confirm presence of walls_with_openings in inventory
7. Export deliverable and end work order (publish)

## Cautions
- Never reprocess completed operations (e.g., re-extruding walls if wall_solids already exists)
- Ensure wall_solids is generated before resolving door positions
- Verify door_positions are resolved before cutting openings
- Only submit when walls_with_openings is confirmed in inventory

Current observations and environment feedback always override this skill.