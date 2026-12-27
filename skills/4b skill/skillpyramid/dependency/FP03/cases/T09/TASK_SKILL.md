# Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a calibrated assembly workflow to generate a complete model of rooms with scheduled door openings, leveraging existing metrics and fragments.

## Possible Strategies
1. **Calibrate fragments**: Use `calibrate_west_sheet` to produce `west_metric` (since `east_metric` is already in starting_stock).
2. **Assemble plan**: Stitch `east_metric` and `west_metric` into `assembled_plan` using `stitch_sheets`.
3. **Build foundations**: Generate `floor_slabs` and `wall_solids`.
4. **Extract axes**: Use `extract_wall_axes` and `split_intersections` to define wall alignment.
5. **Resolve openings**: Apply `resolve_door_positions` to locate door openings.
6. **Finalize model**: Cut openings and publish the complete model.

## Retrieved Lessons
- **dependency-fp03-r18**: Validated sequence of operations for door coordination and model completion.
- **resolve-door-positions**: Requires `wall_axes` and `split_axes` for precise door placement.
- **stitch_sheets**: Integrates fragments into a unified plan when `east_metric` and `west_metric` are available.

## Execution Checklist
1. **Calibrate West Sheet**: Run `calibrate_west_sheet` to produce `west_metric` (required for stitching).
2. **Stitch Sheets**: Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`.
3. **Build Floors**: Execute `build_floor_slabs` to generate `floor_slabs`.
4. **Extrude Walls**: Run `extrude_walls` to create `wall_solids`.
5. **Extract Axes**: Apply `extract_wall_axes` to get `wall_axes`.
6. **Split Intersections**: Use `split_intersections` to produce `split_axes`.
7. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.
8. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`.
9. **Resolve Doors**: Apply `resolve_door_positions` using `wall_axes` and `split_axes` to get `door_positions`.
10. **Cut Openings**: Use `cut_openings` to create `walls_with_openings`.
11. **Publish**: Confirm all required outputs (`floor_slabs`, `wall_solids`, `door_positions`, `walls_with_openings`) are in inventory before calling `publish`.

## Cautions
- **Single-use tools**: Do not repeat steps like `calibrate_west_sheet` or `resolve_door_positions` once completed.
- **Order dependency**: `split_intersections` and `wall_axes` must be available before `resolve_door_positions`.
- **Inventory check**: Verify all required outputs are confirmed in the inventory before publishing to avoid voiding the candidate.
- **Starting stock**: `east_metric` is pre-validated; only `west_metric` needs calibration.