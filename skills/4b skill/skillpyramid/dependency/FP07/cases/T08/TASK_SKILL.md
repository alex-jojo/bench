# Floor-Plan Floor-Slab Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the calibration of drawing fragments, assembly of plan components, tracing of room boundaries, and construction of floor slabs for all enclosed rooms.

## Possible Strategies
1. **Assemble Fragments**: Stitch east and west sheets into a unified plan using `stitch_sheets`.
2. **Calibrate Fragments**: Align east and west fragments with `calibrate_east_sheet` and `calibrate_west_sheet`.
3. **Extract Wall Axes**: Identify wall axes across the plan with `extract_wall_axes`.
4. **Split Intersections**: Process wall axes at crossings with `split_intersections`.
5. **Weld Endpoints**: Join coincident endpoints into a continuous wall network with `weld_endpoints`.
6. **Trace Rooms**: Identify room boundaries from the wall network with `trace_rooms`.
7. **Build Slabs**: Generate floor slabs from traced room boundaries using `build_floor_slabs`.
8. **Publish**: Export the final deliverable via `publish` when all artifacts are confirmed.

## Retrieved Lessons
- **Sequence Calibration/Assembly**: Follow `stitch_sheets` → `calibrate_east_sheet`/`calibrate_west_sheet` to align fragments.
- **Room Boundary Alignment**: `trace_rooms` requires prior wall network construction (via `weld_endpoints`).
- **Single-Use Processing**: Avoid repeating calibration or wall-axis steps to prevent voiding the candidate.

## Execution Checklist
1. **Confirm Starting Stock**: Ensure `source_sheets` are available for stitching.
2. **Stitch Fragments**: Run `stitch_sheets` to create `assembled_plan`.
3. **Calibrate Sheets**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` for metric alignment.
4. **Extract Axes**: Use `extract_wall_axes` to generate `wall_axes`.
5. **Split Intersections**: Run `split_intersections` to produce `split_axes`.
6. **Weld Endpoints**: Apply `weld_endpoints` to form `wall_network`.
7. **Trace Rooms**: Call `trace_rooms` to obtain `room_boundaries`.
8. **Build Slabs**: Use `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`.
9. **Publish**: Execute `publish` only when `floor_slabs` and all required artifacts are confirmed in `available_outputs`.

## Cautions
- **Avoid Redundancy**: Do not re-run `calibrate_east_sheet` or `calibrate_west_sheet` if `east_metric`/`west_metric` are already in inventory.
- **Order Dependency**: `trace_rooms` must precede `build_floor_slabs`; missing `room_boundaries` voids the candidate.
- **Resource Management**: Monitor work units and calls to ensure sufficient resources for all steps.
- **Final Validation**: `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed.

Current observations and environment feedback always override this skill.