# Wall Openings Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially processing wall solids and door positions using existing architectural fragments and network data.

## Possible Strategies
1. Build wall footprints from the existing wall_network
2. Extrude walls into full-height solids
3. Resolve door positions using split_axes and wall_network
4. Cut openings in wall solids using resolved door positions
5. Publish the final walls_with_openings deliverable

## Retrieved Lessons
- **floor-plan-construction-workflow**: Modular processing sequence with strict dependency ordering
- **dependency-fp10-r18**: Requires build_wall_footprints → extrude_walls → cut_openings sequence
- **dependency-fp10-r01**: resolve_door_positions depends on wall_network and split_axes
- **dependency-fp10-r19**: Wall solids must precede door position resolution and openings

## Execution Checklist
1. **Verify wall_network availability** (already in starting_stock)
2. **Execute build_wall_footprints** (input: wall_network) → produces wall_footprints
3. **Execute extrude_walls** (input: wall_footprints) → produces wall_solids
4. **Execute resolve_door_positions** (inputs: split_axes, wall_network) → produces door_positions
5. **Execute cut_openings** (inputs: wall_solids, door_positions) → produces walls_with_openings
6. **Execute publish** (requires walls_with_openings in inventory)

## Cautions
- Work units must suffice for all operations (4 units required)
- Cannot omit build_wall_footprints or resolve_door_positions
- Starting_stock must include wall_network and split_axes
- Ensure all intermediate outputs are present before proceeding
- Submission requires walls_with_openings as the sole deliverable

Current observations and environment feedback always override this skill.