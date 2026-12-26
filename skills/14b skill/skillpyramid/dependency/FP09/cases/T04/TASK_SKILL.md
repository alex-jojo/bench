# Wall Model with Openings Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural modeling to deliver `walls_with_openings` by resolving door positions, extruding walls, and cutting openings.

## Possible Strategies
1. Resolve door positions from the wall network.
2. Extrude walls into full-height solids.
3. Cut openings using resolved door positions.
4. Publish final deliverable when all artifacts are confirmed.

## Retrieved Lessons
- **dependency-fp09-r05**: Confirmed that `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.
- **dependency-fp09-r14**: Validated that `split_intersections` and `weld_endpoints` are prerequisites for `wall_network`, which is already in starting_stock.
- **model-assembly-structural-workflow**: Emphasized sequential dependencies (e.g., `extrude_walls` must follow `wall_network` resolution).

## Execution Checklist
1. **Check for door_positions**: If not in inventory, call `resolve_door_positions` to locate scheduled openings in model coordinates.
2. **Generate wall_solids**: If not in inventory, call `extrude_walls` using the pre-existing `wall_network` from starting_stock.
3. **Cut openings**: Call `cut_openings` to apply door positions to wall_solids, producing `walls_with_openings`.
4. **Publish**: Confirm `walls_with_openings` is in inventory and call `publish` to end the work order.

## Cautions
- Do not repeat operations already in starting_stock (e.g., skip `weld_endpoints` if `wall_network` is preloaded).
- Ensure `door_positions` is generated before `cut_openings` to avoid misaligned openings.
- Verify `wall_solids` is confirmed before cutting to prevent invalid operations.
- Maintain work_units budget (12 units available) for critical steps like `extrude_walls` and `cut_openings`.

Current observations and environment feedback always override this skill.