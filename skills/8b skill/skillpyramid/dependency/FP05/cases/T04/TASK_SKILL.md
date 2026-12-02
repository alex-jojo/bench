# Wall Openings Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from an existing network, resolving door positions, and cutting openings in the wall solids.

## Possible Strategies
1. Verify wall_network availability (already in starting stock)
2. Extrude walls to create wall_solids
3. Resolve door positions using wall_network
4. Cut openings in wall_solids using door_positions
5. Confirm walls_with_openings completion

## Retrieved Lessons
- **Extrude Walls First**: Must extrude walls (`extrude_walls`) before cutting openings (dependency-fp05-r04)
- **Door Position Dependency**: Requires wall_network for resolving door positions (dependency-fp05-r01)
- **Sequential Processing**: Must follow build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings order (dependency-fp05-r06)

## Execution Checklist
1. **Verify wall_network** is available (already in starting stock)
2. **Extrude walls** using `extrude_walls` (requires wall_network as input)
3. **Resolve door positions** using `resolve_door_positions` (requires wall_network)
4. **Cut openings** using `cut_openings` (requires wall_solids and door_positions)
5. **Inspect inventory** with `inspect` to confirm walls_with_openings is present
6. **Publish** deliverable using `publish` when all requirements met

## Cautions
- Do not skip extrusion step (wall_solids is prerequisite for cut_openings)
- Ensure door_positions are resolved before cutting openings
- Verify all required outputs are present before submission
- Avoid redundant processing of completed operations

Current observations and environment feedback always override this skill.