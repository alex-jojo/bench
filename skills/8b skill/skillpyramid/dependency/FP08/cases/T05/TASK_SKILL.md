# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut by sequentially processing wall axes, resolving door positions, extruding walls, and cutting openings using calibrated fragments.

## Possible Strategies
1. **Form Wall Network**: Use existing `split_axes` and `wall_axes` to weld endpoints (`weld_endpoints`) and create a coherent wall network.
2. **Build Wall Footprints**: Construct wall footprints from `source_sheets` using `build_wall_footprints` to define structural bases.
3. **Extrude Walls**: Generate full-height wall solids (`wall_solids`) by extruding wall footprints and network.
4. **Resolve Door Positions**: Locate openings using `resolve_door_positions` with `metric_mosaic` calibration.
5. **Cut Openings**: Apply resolved door positions to wall solids with `cut_openings` to produce `walls_with_openings`.

## Retrieved Lessons
- **Dependency-fp08-r06**: Prioritize axis splitting and door position resolution for accurate opening placement.
- **Dependency-fp08-r18**: Ensure door openings are explicitly cut after wall extrusion to avoid metric misalignment.
- **Dependency-fp08-r20**: Sequential processing guarantees all prerequisites (walls, doors) are available for final publication.

## Execution Checklist
- **Confirm Inputs**: Ensure `source_sheets`, `split_axes`, `wall_axes`, and `metric_mosaic` are in inventory.
- **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network` from `split_axes` and `wall_axes`.
- **Build Wall Footprints**: Use `build_wall_footprints` on `source_sheets` to generate `wall_footprints`.
- **Extrude Walls**: Run `extrude_walls` with `wall_footprints` and `wall_network` to create `wall_solids`.
- **Resolve Door Positions**: Apply `resolve_door_positions` using `metric_mosaic` to determine opening coordinates.
- **Cut Openings**: Perform `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
- **Publish**: Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- **Missing Wall Footprints**: If `wall_footprints` are absent, build them from `source_sheets` before extrusion.
- **Invalid Calibration**: Ensure `metric_mosaic` is properly aligned to avoid door position errors.
- **Order Dependency**: Skipping `weld_endpoints` or `build_wall_footprints` will invalidate subsequent steps.
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints.

Current observations and environment feedback always override this skill.