# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with scheduled openings by extruding wall networks into solids, resolving door positions, and cutting openings.

## Possible Strategies
1. **Build Wall Footprints**: Generate `wall_footprints` from existing `wall_network` to define wall bases.
2. **Extrude Walls**: Convert `wall_footprints` into full-height `wall_solids`.
3. **Resolve Door Positions**: Use `split_axes` and `wall_network` to determine opening coordinates.
4. **Cut Openings**: Apply `door_positions` to `wall_solids` to produce `walls_with_openings`.
5. **Publish**: Finalize the deliverable once all prerequisites are met.

## Retrieved Lessons
- **dependency-fp10-r18**: `cut_openings` requires `wall_solids` and `door_positions`, validated by trajectory R18.
- **dependency-fp10-r05**: `build_wall_footprints` → `extrude_walls` → `cut_openings` is critical when `wall_network` is present.
- **dependency-fp10-r01**: `resolve_door_positions` depends on `split_axes` and `wall_network` for metric alignment.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_network`, `split_axes`, and `assembled_plan` are available (starting_stock includes these).
2. **Build Wall Footprints**: Use `build_wall_footprints` to generate `wall_footprints` (cost: 1 work unit).
3. **Extrude Walls**: Execute `extrude_walls` with `wall_footprints` to create `wall_solids` (cost: 1 work unit).
4. **Resolve Door Positions**: Run `resolve_door_positions` using `split_axes` and `wall_network` to derive `door_positions` (cost: 1 work unit).
5. **Cut Openings**: Apply `cut_openings` to `wall_solids` and `door_positions` to produce `walls_with_openings` (cost: 1 work unit).
6. **Publish**: Use `publish` only when `walls_with_openings` is confirmed (cost: 0 work units).

## Cautions
- **Order Sensitivity**: Repeating steps or skipping `resolve_door_positions` invalidates the workflow (observed in trajectory R18).
- **Resource Limits**: Ensure `remaining_calls` ≥ 1 before submission; this workflow uses 4 calls.
- **Dependency Checks**: Verify `wall_footprints` and `door_positions` are generated before `cut_openings`.
- **No Calibration Needed**: `metric_mosaic` and `assembled_plan` are reused from starting_stock, avoiding redundant calibration steps.

Current observations and environment feedback always override this skill.