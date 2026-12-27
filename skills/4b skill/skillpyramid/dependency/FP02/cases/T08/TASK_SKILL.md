# Sequential Floor-Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the architectural floor plan by calibrating drawing fragments, assembling the plan, tracing room boundaries, and building floor slabs for every enclosed room.

## Possible Strategies
1. **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare east and west fragments for assembly.
2. **Assemble plan**: Stitch fragments with `stitch_sheets` to create an assembled plan (`assembled_plan`).
3. **Calibrate mosaic**: Use `calibrate_mosaic` to align the assembled plan.
4. **Extract and split axes**: Use `extract_wall_axes` and `split_intersections` to define wall axes.
5. **Weld endpoints**: Use `weld_endpoints` to form a coherent wall network.
6. **Build walls**: Use `build_wall_footprints` and `extrude_walls` to generate wall solids.
7. **Resolve door positions**: Use `resolve_door_positions` to locate openings.
8. **Cut openings**: Use `cut_openings` to create walls_with_openings.
9. **Trace rooms**: Use `trace_rooms` to define room boundaries.
10. **Build floor slabs**: Use `build_floor_slabs` to finalize the plan.

## Retrieved Lessons
- **sequential-floor-wall-construction**: Workflow order for calibration, wall framework, and final assembly.
- **dependency-fp02-r05**: Room boundaries are prerequisites for building floor slabs.
- **dependency-fp02-r02**: `build_floor_slabs` is required to generate `floor_slabs`.

## Execution Checklist
1. **Calibrate fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` if east/west metrics are missing.
2. **Stitch sheets**: Use `stitch_sheets` to create `assembled_plan` if not present in starting stock.
3. **Calibrate mosaic**: Run `calibrate_mosaic` to generate `metric_mosaic`.
4. **Extract axes**: Run `extract_wall_axes` to get `wall_axes`.
5. **Split intersections**: Run `split_intersections` to get `split_axes`.
6. **Weld endpoints**: Run `weld_endpoints` to form `wall_network`.
7. **Build walls**: Run `build_wall_footprints` and `extrude_walls` to get `wall_solids`.
8. **Resolve doors**: Run `resolve_door_positions` to get `door_positions`.
9. **Cut openings**: Run `cut_openings` to get `walls_with_openings`.
10. **Trace rooms**: Run `trace_rooms` to get `room_boundaries`.
11. **Build slabs**: Run `build_floor_slabs` to get `floor_slabs`.
12. **Publish**: Use `publish` only when `floor_slabs` and all required artifacts are confirmed.

## Cautions
- Avoid repeating calibrations or wall construction steps once completed.
- Ensure `room_boundaries` are traced before building floor slabs.
- Verify that `walls_with_openings` and `door_positions` are present before finalizing slabs.
- Do not skip `calibrate_mosaic` if the assembled plan is not already calibrated.
- Check that `assembled_plan` is available from starting stock before proceeding with calibration.