# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using the `build_floor_slabs` tool, following the required sequence of operations.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify room boundaries from the supplied drawing.
2. **Construct Floor Slabs**: Once room boundaries are established, invoke `build_floor_slabs` to generate the required output.
3. **Final Submission**: Confirm `floor_slabs` is in the inventory and use `publish` to deliver the work order.

## Retrieved Lessons
- **Explicit Construction**: `floor_slabs` must be explicitly built using `build_floor_slabs` (dependency-fp09-r02, dependency-fp09-r13).
- **Sequential Dependency**: `trace_rooms` produces `room_boundaries`, which is a direct input for `build_floor_slabs` (dependency-fp09-r11).
- **Critical Output**: `floor_slabs` is a mandatory deliverable; its absence invalidates the submission (dependency-fp09-r06).

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm `room_boundaries` is available. If not:
   - Execute `trace_rooms` to generate `room_boundaries`.
2. **Build Floor Slabs**: Invoke `build_floor_slabs` using `room_boundaries` as input.
3. **Verify Output**: Confirm `floor_slabs` is in the inventory via `inspect`.
4. **Submit Deliverable**: Use `publish` to export `floor_slabs` once all requirements are met.

## Cautions
- **Calibration Assumption**: Assumes source sheets are already calibrated (starting_stock contains `source_sheets`). If not, calibrate fragments first (`calibrate_east_sheet`, `calibrate_west_sheet`).
- **No Shortcuts**: Skipping `trace_rooms` or wall-processing steps (e.g., `extract_wall_axes`, `weld_endpoints`) may invalidate room boundaries.
- **Single Submission**: `publish` is irreversible; ensure all required outputs (`floor_slabs`) are present before invoking.

Current observations and environment feedback always override this skill.