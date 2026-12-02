# Complete Wall Model with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct walls with all scheduled openings cut by extruding wall network into solids, resolving door positions using split axes, and applying openings.

## Possible Strategies
1. Extrude wall_network to create wall_solids (requires `extrude_walls`)
2. Resolve door positions using split_axes to generate door_positions (requires `resolve_door_positions`)
3. Cut openings in wall_solids using door_positions to produce walls_with_openings (requires `cut_openings`)
4. Submit final deliverable via `publish` when all prerequisites are met

## Retrieved Lessons
- **Wall Extrusion Dependency**: `extrude_walls` must precede `cut_openings` as wall_solids are required for opening operations (dependency-fp11-r09)
- **Door Position Prerequisites**: `resolve_door_positions` requires split_axes and wall_network from starting stock (dependency-fp11-r12)
- **Inventory Validation**: Confirm wall_network and split_axes are present before initiating door position resolution (dependency-fp11-r18)

## Execution Checklist
- **Confirm Inventory**: Verify wall_network and split_axes are in available_outputs
- **Extrude Walls**: Execute `extrude_walls` to produce wall_solids (consumes 1 work unit)
- **Resolve Positions**: Run `resolve_door_positions` to generate door_positions (no work units required)
- **Cut Openings**: Apply `cut_openings` with wall_solids and door_positions to create walls_with_openings (consumes 1 work unit)
- **Submit Deliverable**: Use `publish` when walls_with_openings is in inventory and work units remain (minimum 1 work unit required)

## Cautions
- **Dependency Criticality**: Missing wall_network or split_axes will invalidate door positioning and opening cuts
- **Work Unit Limits**: Extrusion and opening cuts consume work units - ensure 2 units remain for final submission
- **Order Sensitivity**: Repeating steps or altering sequence (e.g., cutting before extrusion) will void the candidate
- **Submission Check**: Always inspect available_outputs before publishing to confirm walls_with_openings is present

Current observations and environment feedback always override this skill.