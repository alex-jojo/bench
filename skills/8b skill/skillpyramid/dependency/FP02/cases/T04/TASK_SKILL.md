# Wall Openings Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Standardize the creation of walls with openings through a validated sequence of operations.

## Possible Strategies
1. Use split_axes to resolve door positions
2. Extrude wall_network into full-height wall_solids
3. Cut openings in wall_solids using resolved door positions
4. Validate all outputs before publication

## Retrieved Lessons
- **resolve_door_positions**: Requires split_axes for coordinate alignment
- **extrude_walls**: Needs wall_network as input for solid generation
- **cut_openings**: Depends on both wall_solids and door_positions
- **publish**: Only valid when walls_with_openings is confirmed

## Execution Checklist
- Confirm split_axes is available for door positioning
- Execute resolve_door_positions to get door_positions
- Verify wall_network is present for extrusion
- Run extrude_walls to create wall_solids
- Check wall_solids and door_positions are valid
- Perform cut_openings to produce walls_with_openings
- Inspect available_outputs to confirm walls_with_openings
- Use publish when all required outputs are confirmed

## Cautions
- Ensure wall_network is properly formed before extrusion
- Monitor work_units for extrusion (costs 1 unit) and cutting (costs 1 unit)
- Verify split_axes is present for accurate door positioning
- Do not skip door position resolution - it's prerequisite for cutting
- Confirm all intermediate outputs (wall_solids, door_positions) are valid before final step

Current observations and environment feedback always override this skill.