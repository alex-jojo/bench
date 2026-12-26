# Door Position Resolution via Wall Network Integration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by assembling fragmented plans, calibrating spatial relationships, and processing wall geometries through sequential operations.

## Possible Strategies
1. **Assemble Fragments**: Use `stitch_sheets` to combine source_sheets into an assembled_plan.
2. **Calibrate Metrics**: Apply `calibrate_mosaic` to the assembled_plan to create metric_mosaic.
3. **Extract Wall Axes**: Use `extract_wall_axes` on the assembled_plan to generate wall_axes.
4. **Split Intersections**: Process wall_axes with `split_intersections` to create split_axes.
5. **Form Wall Network**: Weld split_axes endpoints using `weld_endpoints` to produce wall_network.
6. **Resolve Positions**: Apply `resolve_door_positions` to the wall_network to generate door_positions.
7. **Submit Output**: Use `publish` to deliver door_positions once all prerequisites are met.

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires a validated wall_network (dependency-fp02-r01).
- **Sequential Calibration**: `calibrate_mosaic` must precede axis extraction to align fragments (dependency-fp02-r01).
- **Intersection Handling**: `split_intersections` is mandatory to resolve conflicting geometries before welding (dependency-fp02-r01).
- **Publication Requirements**: Ensure all prerequisites (wall_network, metric_mosaic) are present before submitting (dependency-fp02-r20).

## Execution Checklist
- **Confirm Assembled Plan**: Use `stitch_sheets` to create assembled_plan from source_sheets.
- **Calibrate Fragments**: Execute `calibrate_mosaic` on assembled_plan to produce metric_mosaic.
- **Extract Wall Axes**: Run `extract_wall_axes` on assembled_plan to generate wall_axes.
- **Split Axes**: Apply `split_intersections` to wall_axes for split_axes output.
- **Weld Endpoints**: Use `weld_endpoints` on split_axes to create wall_network.
- **Resolve Doors**: Call `resolve_door_positions` with wall_network to obtain door_positions.
- **Verify Inventory**: Confirm door_positions is in available_outputs before using `publish`.

## Cautions
- Missing any prior step (e.g., omitting `split_intersections`) will void the wall_network and prevent successful door position resolution.
- Ensure all outputs from `stitch_sheets` through `weld_endpoints` are present before invoking `resolve_door_positions`.
- Do not skip `calibrate_mosaic` as it aligns fragments necessary for accurate axis extraction.

Current observations and environment feedback always override this skill.