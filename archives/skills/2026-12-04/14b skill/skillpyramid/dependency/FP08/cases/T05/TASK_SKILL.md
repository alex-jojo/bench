# Cut Scheduled Wall Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with scheduled openings cut (`walls_with_openings`) by generating wall solids and resolving door positions.

## Possible Strategies
Generate wall solids from existing axes data, resolve door positions, and cut openings in sequence. Leverage pre-existing plan data to minimize redundant operations.

## Retrieved Lessons
- **assemble-complete-floor-plan-model**: Workflow for sequential processing of wall geometry (split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings).
- **dependency-fp08-r05**: Wall openings construction requires resolving door positions after wall geometry is defined.
- **dependency-fp08-r04**: Direct sequence: extrude_walls (to generate wall_solids) → resolve_door_positions → cut_openings.

## Execution Checklist
1. **Ensure Wall Network**: If `wall_network` is not in `available_outputs`, execute `weld_endpoints` using `wall_axes` and `split_axes` to create a connected wall network.
2. **Build Wall Footprints**: Use `build_wall_footprints` to define wall boundaries from the wall network.
3. **Generate Wall Solids**: Execute `extrude_walls` to create `wall_solids` from `wall_footprints`.
4. **Resolve Door Positions**: Run `resolve_door_positions` to locate scheduled openings in model coordinates.
5. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.
6. **Verify and Publish**: Confirm `walls_with_openings` is in inventory, then use `publish` to complete the work order.

## Cautions
- **Order Dependency**: `extrude_walls` must precede `resolve_door_positions` and `cut_openings`. Repeating completed operations or skipping steps permanently voids the candidate.
- **Inventory Checks**: Ensure `wall_network` is generated before `build_wall_footprints` and `extrude_walls`.
- **Resource Constraints**: Monitor work units and calls to avoid exceeding limits (12 work units, 14 calls remaining).
- **Submission Rule**: `publish` is only valid when `walls_with_openings` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.