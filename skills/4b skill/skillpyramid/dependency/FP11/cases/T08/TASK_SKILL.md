# Floor Plan Delivery Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by calibrating drawing fragments, assembling the plan, tracing room boundaries, and executing floor slab construction.

## Possible Strategies
1. **Calibrate fragments**: Align east and west sheets using fragment-specific calibrations.
2. **Stitch fragments**: Combine fragments into a unified plan.
3. **Process axes**: Extract and split wall axes, weld endpoints into a wall network.
4. **Trace rooms**: Identify room boundaries from processed axes.
5. **Build slabs**: Use room boundaries to construct floor slabs.
6. **Validate**: Confirm all required outputs are present before publishing.

## Retrieved Lessons
- **dependency-fp11-r19**: Critical processing steps (build_floor_slabs, extrude_walls) must be completed to deliver floor slabs.
- **floor-plan-construction-pattern-workflow**: Sequential calibration, axis processing, and wall construction are required.
- **dependency-fp11-r02**: Floor slabs depend on room boundaries and wall network.

## Execution Checklist
1. **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.
2. **Stitch sheets**: Apply `stitch_sheets` to create `assembled_plan`.
3. **Extract and split axes**: Run `extract_wall_axes` and `split_intersections` to process wall axes.
4. **Weld endpoints**: Use `weld_endpoints` to form `wall_network`.
5. **Trace rooms**: Execute `trace_rooms` to generate `room_boundaries`.
6. **Build slabs**: Call `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.
7. **Validate**: Confirm `floor_slabs` is in `available_outputs`.
8. **Publish**: Use `publish` only when all artifacts (floor_slabs, walls_with_openings, door_positions) are confirmed.

## Cautions
- Avoid repeating calibrations or missing critical steps (e.g., `build_floor_slabs`).
- Ensure room boundaries are traced before slab construction.
- Use `inspect` to verify inventory state before proceeding.
- Do not skip `weld_endpoints` or `split_intersections` as they are prerequisites for room tracing.
- Final `publish` is only valid when all required outputs are confirmed in the inventory.