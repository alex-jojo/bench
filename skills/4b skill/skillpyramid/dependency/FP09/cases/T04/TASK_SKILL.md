# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To generate walls with all scheduled openings cut, producing the required output `walls_with_openings` using available resources and starting stock.

## Possible Strategies
1. **Extrude Walls**: Use the existing `wall_network` (from starting stock) to generate `wall_solids`.
2. **Resolve Door Positions**: Locate scheduled openings in model coordinates using `wall_network`.
3. **Cut Openings**: Apply the resolved door positions to the `wall_solids` to create `walls_with_openings`.
4. **Publish**: Confirm all required outputs are in the inventory and submit the final deliverable.

## Retrieved Lessons
- **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate wall solids.
- **Resolve Door Positions**: `resolve_door_positions` is critical to align openings with walls.
- **Check Starting Stock**: `wall_network` and `wall_axes` are available, eliminating the need for prior calibration steps.
- **Sequential Dependency**: `resolve_door_positions` requires `wall_network`, which is already in the inventory.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_network` is available (from starting stock) to proceed with `extrude_walls`.
2. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` (produces: `wall_solids`).
3. **Resolve Door Positions**: Execute `resolve_door_positions` to determine opening locations (produces: `door_positions`).
4. **Cut Openings**: Use `cut_openings` on `wall_solids` and `door_positions` to create `walls_with_openings` (produces: `walls_with_openings`).
5. **Publish**: Verify `walls_with_openings` is in the inventory and use `publish` to end the order.

## Cautions
- **Order Matters**: `extrude_walls` must occur before `resolve_door_positions` and `cut_openings`.
- **Resource Limits**: Each processing step consumes 1 work unit; ensure remaining calls and work units suffice.
- **Inventory Check**: Only proceed to `cut_openings` if `wall_solids` and `door_positions` are confirmed.
- **No Repeats**: Once a processing step is completed, it cannot be repeated. Missing intermediate outputs (e.g., `wall_solids`) invalidate the final deliverable.

Current observations and environment feedback always override this skill.