# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates by leveraging existing calibration outputs, stitching fragments, and wall network preparation.

## Possible Strategies
1. Stitch east and west fragments using existing metric calibration.
2. Extract wall axes from the assembled plan.
3. Split axes at intersections to define wall segments.
4. Weld endpoints into a continuous wall network.
5. Extrude walls to full height using defined axes.
6. Cut scheduled openings in walls.
7. Resolve door positions in model coordinates.

## Retrieved Lessons
- **Stitch fragments first**: Use `stitch_sheets` to align east/west metrics before resolving positional data.
- **Wall network sequence**: Follow `split_intersections` → `weld_endpoints` → `extrude_walls` to prepare walls for openings.
- **Avoid redundant steps**: Do not repeat `build_floor_slabs` or `calibrate_mosaic` as they are not required for door positioning.

## Execution Checklist
1. **Stitch sheets**: Use `stitch_sheets` to register east_metric and west_metric into an assembled plan.
2. **Extract wall axes**: Run `extract_wall_axes` on the assembled plan to define wall alignment.
3. **Split intersections**: Execute `split_intersections` to break axes at crossings.
4. **Weld endpoints**: Use `weld_endpoints` to join coincident endpoints into a wall network.
5. **Extrude walls**: Call `extrude_walls` to generate full-height wall solids.
6. **Cut openings**: Run `cut_openings` to create scheduled openings in walls.
7. **Resolve door positions**: Execute `resolve_door_positions` to map openings in model coordinates.

## Cautions
- **Single-use processing**: Do not repeat `stitch_sheets`, `extract_wall_axes`, or `resolve_door_positions` once executed.
- **Input dependency**: Ensure `wall_axes` and `wall_network` are available before calling `resolve_door_positions`.
- **Resource management**: Monitor `work_units` and `remaining_calls` to avoid exceeding limits.
- **Publication readiness**: Only call `publish` when `door_positions` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.