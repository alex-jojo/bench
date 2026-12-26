# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for all enclosed rooms by tracing room boundaries and constructing slabs from source sheets.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify enclosed rooms from source sheets.
2. **Build Wall Footprints**: Construct wall footprints to establish structural framework.
3. **Construct Floor Slabs**: Generate floor slabs using traced room boundaries.
4. **Verify Completion**: Confirm `floor_slabs` availability before final submission.

## Retrieved Lessons
- **Room Boundary Dependency**: `trace_rooms` must complete before `build_floor_slabs` (dependency-fp07-r13).
- **Wall Footprint Requirement**: `build_wall_footprints` is a prerequisite for slab construction (dependency-fp07-r01).
- **Publication Sequence**: `floor_slabs` must exist in inventory before using `publish` (dependency-fp07-r02).

## Execution Checklist
1. **Confirm Source Sheets**: Use `inspect` to verify `source_sheets` are in starting_stock.
2. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries`.
3. **Build Wall Footprints**: Run `build_wall_footprints` to generate `wall_footprints`.
4. **Construct Floor Slabs**: Call `build_floor_slabs` after `room_boundaries` and `wall_footprints` are available.
5. **Verify Slabs**: Use `inspect` to confirm `floor_slabs` is in available_outputs.
6. **Publish Deliverable**: Execute `publish` only when `floor_slabs` is confirmed.

## Cautions
- **Missing Source Sheets**: Workflow fails if `source_sheets` are absent from starting_stock.
- **Unordered Steps**: Skipping `trace_rooms` or `build_wall_footprints` prevents `build_floor_slabs` from completing.
- **Premature Submission**: Publishing without verifying `floor_slabs` in inventory will fail.