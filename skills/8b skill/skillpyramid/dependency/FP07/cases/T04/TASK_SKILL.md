# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the walls with all scheduled openings cut by extruding wall networks, resolving door positions, and cutting openings in sequence.

## Possible Strategies
1. **Extrude Wall Network**: Generate full-height wall solids from the existing wall_network.
2. **Resolve Door Positions**: Use split_axes and wall_axes to determine opening locations.
3. **Cut Openings**: Apply resolved door positions to create walls_with_openings.

## Retrieved Lessons
- **Extrusion Before Cutting**: `extrude_walls` must precede `cut_openings` to ensure wall solids exist (from dependency-fp07-r09).
- **Split Axes Dependency**: `split_axes` and `wall_axes` from starting stock enable door position resolution (from dependency-fp07-r06).
- **Inventory Completeness**: Starting stock includes `wall_network` and `split_axes`, avoiding redundant steps like `split_intersections` or `weld_endpoints` (from dependency-fp07-r19).

## Execution Checklist
- **Check Inventory**: Confirm `wall_network` and `split_axes` are present (starting stock includes both).  
- **Extrude Walls**: Use `extrude_walls` to produce `wall_solids` (required for openings).  
- **Resolve Door Positions**: Apply `resolve_door_positions` to generate `door_positions` using `split_axes` and `wall_axes`.  
- **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`.  
- **Publish**: Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- **Avoid Redundancy**: Skip `split_intersections`/`weld_endpoints` since `wall_network` is already available.  
- **Order Sensitivity**: Repeating `extrude_walls` or `cut_openings` voids the candidate.  
- **Resource Management**: Extruding walls and cutting openings consumes 2 work units (12 available), leaving 10 for contingencies.  
Current observations and environment feedback always override this skill.