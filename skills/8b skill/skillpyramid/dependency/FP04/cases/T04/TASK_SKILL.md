# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding wall network into solids, resolving door positions using metric calibration, and cutting openings with resolved positions.

## Possible Strategies
1. Confirm wall_network is available from starting_stock
2. Extrude wall_network into wall_solids
3. Resolve door positions using metric_mosaic and split_axes
4. Cut openings in wall_solids using door_positions
5. Validate all required inputs before publishing

## Retrieved Lessons
- **dependency-fp04-r19**: Establishes cut_openings as final step requiring prior door position resolution
- **dependency-fp04-r08**: Emphasizes resolve_door_positions as prerequisite for cutting openings
- **dependency-fp04-r18**: Highlights dependency validation for critical outputs like walls_with_openings

## Execution Checklist
- Confirm wall_network is in available_outputs
- Execute `extrude_walls` to produce wall_solids
- Verify split_axes and metric_mosaic are available
- Run `resolve_door_positions` to generate door_positions
- Use `cut_openings` with door_positions to create walls_with_openings
- Inspect available_outputs to confirm walls_with_openings is present
- Use `publish` when all required outputs (walls_with_openings, floor_slabs, room_boundaries, assembled_plan) are in inventory

## Cautions
- Assumes wall_network is complete and correctly aligned
- Requires metric_mosaic for accurate door position calibration
- Needs door_positions before executing cut_openings
- Verify all prerequisites are met before each step to avoid voiding the candidate
- Check remaining_calls and work_units before critical operations
- Do not repeat completed processing steps

Current observations and environment feedback always override this skill.