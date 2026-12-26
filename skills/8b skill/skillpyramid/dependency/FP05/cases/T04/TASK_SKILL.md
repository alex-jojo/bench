# Wall Preparation with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with all scheduled openings cut by resolving door positions and executing the cutting process.

## Possible Strategies
1. Confirm wall_network exists from starting_stock
2. Resolve door positions using resolve_door_positions
3. Extrude walls to generate wall_solids
4. Cut openings with cut_openings tool
5. Verify walls_with_openings is available

## Retrieved Lessons
- **Wall Network Construction**: Use existing wall_network from starting_stock (assembled_plan, split_axes, wall_axes)
- **Door Position Resolution**: Requires wall_network as prerequisite (dependency-fp05-r11)
- **Sequential Processing**: Must follow build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings workflow (dependency-fp05-r14)

## Execution Checklist
- Confirm wall_network is present in inventory
- Execute resolve_door_positions (requires wall_network)
- Run extrude_walls to generate wall_solids
- Perform cut_openings using door_positions and wall_solids
- Verify walls_with_openings is available in inventory
- Use publish to submit final deliverable

## Cautions
- Assumes wall_network is already available in starting_stock
- Requires proper door position calibration
- Cannot repeat completed processing steps
- Must confirm all intermediate outputs before proceeding
- Submission only possible when walls_with_openings is confirmed

Current observations and environment feedback always override this skill.