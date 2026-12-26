# Room Floor Slab Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `floor_slabs` for enclosed rooms by assembling source sheets, calibrating fragments, processing wall axes into a network, tracing room boundaries, and constructing slabs.

## Possible Strategies
1. Assemble source sheets into a unified plan via calibration and stitching
2. Process wall axes into a connected network
3. Identify enclosed rooms and their boundaries
4. Construct floor slabs based on room boundaries
5. Submit via `publish` when all prerequisites are met

## Retrieved Lessons
- dependency-fp10-r15: Highlights the need for wall network preparation before floor slab generation
- dependency-fp10-r03: Emphasizes the workflow sequence from room identification to slab construction
- dependency-fp10-r06: Shows the dependency chain from wall network preparation to final delivery

## Execution Checklist
1. **Calibrate fragments** (if source sheets are uncalibrated):
   - Use `calibrate_east_sheet` to produce `east_metric`
   - Use `calibrate_west_sheet` to produce `west_metric`
2. **Stitch sheets** using `stitch_sheets` with `east_metric` and `west_metric` to create `assembled_plan`
3. **Extract wall axes** using `extract_wall_axes` to produce `wall_axes`
4. **Process wall axes**:
   - Use `weld_endpoints` on `wall_axes` to create `wall_network`
5. **Trace rooms** using `trace_rooms` with `wall_network` to produce `room_boundaries`
6. **Build floor slabs** using `build_floor_slabs` with `room_boundaries` as input
7. **Verify inventory** contains `floor_slabs`
8. **Publish** using `publish` when all required outputs are confirmed

## Cautions
- Avoid repeating operations that produce listed outputs (e.g., `floor_slabs`)
- Ensure all required inputs (e.g., `room_boundaries`) are available before executing dependent steps
- Verify assembled plan is fully calibrated before tracing rooms
- Single-use operations; repeating steps voids the only candidate
- `publish` requires `floor_slabs` to be confirmed in inventory

Current observations and environment feedback always override this skill.