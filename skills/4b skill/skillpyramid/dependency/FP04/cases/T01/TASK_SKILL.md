# Sequential Wall/Door Modeling Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provide a structured sequence for building models involving wall construction, room tracing, door positioning, and opening cutting to generate a complete model with all scheduled door openings.

## Possible Strategies
1. **Generate Floor Slabs**: Start with `build_floor_slabs` to create the base floor structure.
2. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids from base structures.
3. **Extract Wall Axes**: Apply `extract_wall_axes` to define structural boundaries and resolve axis intersections.
4. **Calibrate Fragments**: Calibrate east and west sheets using `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.
5. **Stitch Sheets**: Combine fragments with `stitch_sheets` to form the assembled plan.
6. **Trace Rooms**: Identify room boundaries with `trace_rooms` to establish spatial context.
7. **Resolve Door Positions**: Locate door openings in model coordinates using `resolve_door_positions`.
8. **Cut Openings**: Modify walls to incorporate door positions with `cut_openings`.
9. **Final Calibration**: Calibrate the assembled drawing with `calibrate_mosaic` to ensure metric alignment.
10. **Publish**: Confirm all artifacts (floor_slabs, wall_solids, door_positions, walls_with_openings, assembled_plan) are in inventory.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` to ensure dependencies are met.
- **Fragment Calibration**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments before stitching.
- **Final Assembly**: Apply `stitch_sheets` and `calibrate_mosaic` to ensure the assembled plan meets metric requirements.

## Execution Checklist
1. **Check Inventory**: Confirm `source_sheets` are available (starting stock).
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.
3. **Extrude Walls**: Run `extrude_walls` to produce `wall_solids`.
4. **Extract Axes**: Use `extract_wall_axes` to generate `wall_axes`.
5. **Calibrate Fragments**: Perform `calibrate_east_sheet` and `calibrate_west_sheet` for `east_metric` and `west_metric`.
6. **Stitch Sheets**: Apply `stitch_sheets` to create `assembled_plan`.
7. **Trace Rooms**: Execute `trace_rooms` to get `room_boundaries`.
8. **Resolve Doors**: Run `resolve_door_positions` to produce `door_positions`.
9. **Cut Openings**: Use `cut_openings` to generate `walls_with_openings`.
10. **Calibrate Mosaic**: Apply `calibrate_mosaic` to ensure metric alignment.
11. **Publish**: Use `publish` only when all required outputs (`floor_slabs`, `wall_solids`, `door_positions`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

## Cautions
- **Single-Use Processing**: Each step (e.g., `extrude_walls`) can only be executed once. Repeating steps voids the candidate.
- **Order Dependency**: Skipping `trace_rooms` before `resolve_door_positions` or `cut_openings` invalidates the sequence.
- **Inventory Verification**: Ensure all required outputs are present before publishing. Missing outputs (e.g., `assembled_plan`) prevent successful submission.
- **Calibration Checks**: If `publish` fails, verify that `calibrate_mosaic` or `stitch_sheets` were completed to resolve alignment issues.
- **Work Unit Management**: Track remaining work units (initially 12) to avoid exceeding limits during processing.