# Floor-Plan Floor Slab Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by calibrating fragments, assembling the plan, tracing room boundaries, and executing the final build operation.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare the east and west fragments for alignment.
2. **Assemble Plan**: Stitch the calibrated fragments into a unified plan using `stitch_sheets`.
3. **Trace Rooms**: Extract room boundaries with `trace_rooms` to define the spatial layout.
4. **Build Floor Slabs**: Apply `build_floor_slabs` to generate the required output.
5. **Publish**: Confirm all artifacts are available and execute `publish` to finalize the deliverable.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of calibrating fragments, assembling, tracing rooms, and building slabs to ensure dependencies are met.
- **Resource Management**: Use `calibrate_east_sheet` and `calibrate_west_sheet` first to avoid redundant calibrations if fragments are already aligned.
- **Final Validation**: `publish` is only valid after `floor_slabs` is confirmed in `available_outputs`.

## Execution Checklist
1. **Calibrate East and West Sheets**:
   - Use `calibrate_east_sheet` to produce `east_metric`.
   - Use `calibrate_west_sheet` to produce `west_metric`.
   - Ensure these outputs are confirmed in `available_outputs`.

2. **Stitch Fragments**:
   - Use `stitch_sheets` to produce `assembled_plan`.
   - Confirm `assembled_plan` is in `available_outputs`.

3. **Trace Room Boundaries**:
   - Use `trace_rooms` to produce `room_boundaries`.
   - Verify `room_boundaries` is confirmed in `available_outputs`.

4. **Build Floor Slabs**:
   - Use `build_floor_slabs` to produce `floor_slabs`.
   - Ensure `floor_slabs` is confirmed in `available_outputs`.

5. **Publish Final Output**:
   - Use `publish` only after all required outputs (`floor_slabs`) are confirmed.
   - Confirm `publish` succeeds and ends the work order.

## Cautions
- **Order Dependency**: Do not skip steps (e.g., calibrating fragments or tracing rooms) as they are prerequisites for subsequent operations.
- **Resource Constraints**: Monitor `work_units` and `remaining_calls` to avoid exceeding limits.
- **Redundancy**: Avoid reusing completed operations (e.g., `calibrate_east_sheet` after `east_metric` is already confirmed).
- **Final Validation**: Always check `available_outputs` before calling `publish` to ensure all artifacts are present.