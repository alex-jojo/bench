# Wall Openings Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially processing wall network data, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. Verify wall_network and split_axes are available for axis processing
2. Build wall footprints to create foundational wall geometry
3. Extrude walls into full-height solids
4. Resolve door positions using scheduled openings
5. Cut openings in wall solids using resolved door positions
6. Publish the final deliverable once walls_with_openings is confirmed

## Retrieved Lessons
- **Dependency Chain**: Wall footprints must be extruded into solids before resolving door positions (dependency-fp11-r10)
- **Sequential Processing**: Cut openings requires both wall_solids and door_positions (dependency-fp11-r05)
- **Inventory Validation**: Ensure all required outputs (wall_solids, door_positions) are present before final publication (dependency-fp11-r14)

## Execution Checklist
- **Verify Inventory**: Confirm wall_network and split_axes are available in starting_stock
- **Build Wall Footprints**: Execute `build_wall_footprints` to generate wall_footprints
- **Extrude Walls**: Run `extrude_walls` using wall_footprints to create wall_solids
- **Resolve Door Positions**: Use `resolve_door_positions` with wall_solids to determine door_positions
- **Cut Openings**: Apply `cut_openings` to wall_solids using door_positions to produce walls_with_openings
- **Publish**: Use `publish` when walls_with_openings is confirmed in inventory

## Cautions
- Ensure wall_solids are generated before attempting to resolve door positions
- Avoid redundant processing of existing outputs (wall_network, split_axes)
- Verify all required intermediate outputs (wall_solids, door_positions) are present before final publication
- Monitor remaining_calls to avoid exceeding the 14 call limit

Current observations and environment feedback always override this skill.