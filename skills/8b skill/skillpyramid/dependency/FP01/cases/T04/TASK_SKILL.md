# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall networks into solids, resolving door positions from split axes, and cutting openings.

## Possible Strategies
1. Extrude wall_network to create wall_solids
2. Resolve door positions using split_axes data
3. Cut openings in wall_solids using resolved door positions

## Retrieved Lessons
- **dependency-fp01-r14**: Use split_axes for door positioning and ensure wall_network is available
- **dependency-fp01-r18**: Validate that wall_network and split_axes are prerequisites for door resolution and opening cuts
- **complete-model-assembly-workflow**: Follow sequential processing for model completeness while avoiding redundant steps

## Execution Checklist
1. **Confirm Inputs**: Ensure `wall_network` and `split_axes` are in inventory (already present in starting stock)
2. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` from `wall_network`
3. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions` using `split_axes`
4. **Cut Openings**: Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
5. **Publish**: Use `publish` when all required outputs are confirmed in inventory

## Cautions
- Requires `wall_network` and `split_axes` in starting stock (already provided)
- Work units must cover 3 processing steps (extrude_walls, resolve_door_positions, cut_openings)
- Do not skip `extrude_walls` as wall_solids are required for opening cuts
- Verify `door_positions` is generated before attempting `cut_openings`

Current observations and environment feedback always override this skill.