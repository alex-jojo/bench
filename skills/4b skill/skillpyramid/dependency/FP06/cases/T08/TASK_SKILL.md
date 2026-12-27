# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the supplied drawing's source sheets and required tools.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align the east and west fragments.
2. **Stitch Sheets**: Use `stitch_sheets` to assemble the two fragments into a common frame.
3. **Calibrate Mosaic**: Use `calibrate_mosaic` to ensure the assembled plan is metrically consistent.
4. **Trace Rooms**: Use `trace_rooms` to identify room boundaries and ensure slabs are built for each enclosed space.
5. **Build Floor Slabs**: Use `build_floor_slabs` to generate the required output.

## Retrieved Lessons
- **Calibrate Fragments**: Ensure east and west sheets are aligned before stitching (dependency-fp06-r10).
- **Stitch Sheets**: Assemble fragments into a common frame to enable accurate calibration (dependency-fp06-r16).
- **Trace Rooms**: Room boundaries are critical for defining where slabs are built (dependency-fp06-r19).
- **Build Floor Slabs**: This is the only tool that produces `floor_slabs` (dependency-fp06-r19).

## Execution Checklist
1. **Calibrate East and West Sheets**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.
2. **Stitch Sheets**: Use `stitch_sheets` to register fragments in a common frame.
3. **Calibrate Mosaic**: Execute `calibrate_mosaic` to ensure metric consistency.
4. **Trace Rooms**: Run `trace_rooms` to extract room boundaries.
5. **Build Floor Slabs**: Call `build_floor_slabs` to generate the required output.
6. **Publish**: Use `publish` only when `floor_slabs` is confirmed in the inventory.

## Cautions
- **Order Dependency**: Calibrate and stitch fragments before tracing rooms and building slabs.
- **Single-Use Processing**: Do not repeat steps like `calibrate_east_sheet` once completed.
- **Resource Constraints**: Monitor work units and calls to avoid exceeding limits.
- **Missing Outputs**: Ensure `trace_rooms` is completed before `build_floor_slabs` to guarantee room boundaries are defined.

Current observations and environment feedback always override this skill.