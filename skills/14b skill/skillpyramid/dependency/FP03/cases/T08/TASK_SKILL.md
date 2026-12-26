# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-delivery of floor slabs (`floor_slabs`) for every enclosed room in a drawing with source_sheets as starting stock.

## Possible Strategies
1. Calibrate drawing fragments (east/west sheets) and stitch into a common frame.
2. Extract and process wall geometry to form a wall network.
3. Trace room boundaries from the wall network.
4. Generate floor slabs using room boundaries.
5. Submit via publish once output is confirmed.

## Retrieved Lessons
- **trace-rooms-for-room-boundaries**: Room boundaries (`room_boundaries`) are required for `build_floor_slabs` and must be derived from a valid `wall_network`.
- **dependency-fp03-r07**: `build_floor_slabs` must be executed after `room_boundaries` are confirmed, and `room_boundaries` depend on prior wall processing.
- **dependency-fp03-r20**: When starting_stock contains source_sheets, calibration and stitching steps are required to produce `assembled_plan` before wall-axis extraction.

## Execution Checklist
1. **Calibrate drawing fragments**:
   - Execute `calibrate_east_sheet` (requires source_sheets).
   - Execute `calibrate_west_sheet` (requires source_sheets).
   - Confirm `east_metric` and `west_metric` in inventory.

2. **Stitch fragments into a plan**:
   - Execute `stitch_sheets` using `east_metric` and `west_metric`.
   - Confirm `assembled_plan` in inventory.

3. **Extract wall geometry**:
   - Execute `extract_wall_axes` using `assembled_plan`.
   - Confirm `wall_axes` in inventory.

4. **Process wall axes**:
   - Execute `split_intersections` using `wall_axes`.
   - Confirm `split_axes` in inventory.

5. **Form wall network**:
   - Execute `weld_endpoints` using `split_axes`.
   - Confirm `wall_network` in inventory.

6. **Trace room boundaries**:
   - Execute `trace_rooms` using `wall_network`.
   - Confirm `room_boundaries` in inventory.

7. **Generate floor slabs**:
   - Execute `build_floor_slabs` using `room_boundaries`.
   - Confirm `floor_slabs` in inventory.

8. **Submit deliverable**:
   - Execute `publish` once `floor_slabs` is confirmed.

## Cautions
- Avoid reusing or repeating calibration/stitching steps (voids candidate).
- Ensure `wall_network` is valid before tracing rooms (invalid geometry may produce incorrect boundaries).
- Do not skip `trace_rooms`—`build_floor_slabs` depends on `room_boundaries`.
- Submission via `publish` requires zero remaining required operations and confirmed `floor_slabs`.

Current observations and environment feedback always override this skill.