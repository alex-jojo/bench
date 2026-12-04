# Room Floor Slab Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for enclosed rooms using calibrated drawing fragments and wall network data.

## Possible Strategies
Follow a structured workflow: calibrate drawing fragments, assemble a plan, process wall axes into a network, trace room boundaries, then generate floor slabs. This sequence ensures dependencies are met before executing `build_floor_slabs`.

## Retrieved Lessons
- **dependency-fp04-r15**: Confirmed that `build_floor_slabs` must be executed after `trace_rooms` produces `room_boundaries`. Failed publication in R15 showed `floor_slabs` were missing despite completing earlier steps.
- **building-complete-model-workflow**: Highlights sequential phases including calibration, wall network generation, and room tracing as prerequisites for floor slab construction.
- **dependency-fp04-r18**: Emphasizes that post-room tracing, `build_floor_slabs` must be executed to satisfy deliverables, even if wall openings are not required.

## Execution Checklist
1. **Calibrate drawing fragments**:
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
   - Use `stitch_sheets` to register fragments into `assembled_plan`.

2. **Extract and process wall axes**:
   - Use `extract_wall_axes` to get `wall_axes`.
   - Use `split_intersections` to produce `split_axes`.
   - Use `weld_endpoints` to join endpoints into `wall_network`.

3. **Trace enclosed rooms**:
   - Use `trace_rooms` to identify `room_boundaries` from the wall network.

4. **Generate floor slabs**:
   - Use `build_floor_slabs` to create `floor_slabs` using `room_boundaries`.

5. **Verify inventory**:
   - Confirm `floor_slabs` is present before using `publish`.

## Cautions
- All processing steps are single-use. Repeating operations with missing inputs voids the candidate.
- Ensure `room_boundaries` are available before invoking `build_floor_slabs`.
- Avoid assuming `floor_slabs` can be derived from intermediate steps like `wall_network` without explicit tool use.
- Do not skip calibration or wall network steps, as they are prerequisites for room boundary identification.

Current observations and environment feedback always override this skill.