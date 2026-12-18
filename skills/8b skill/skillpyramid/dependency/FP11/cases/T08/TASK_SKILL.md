# Floor Slab Construction for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using source sheets, ensuring structural completeness before submission.

## Possible Strategies
1. Process source sheets into an assembled plan via calibration and stitching
2. Extract and refine wall data through axes, intersections, and network formation
3. Trace room boundaries from the wall network
4. Build floor slabs using traced room boundaries
5. Verify completion before submission

## Retrieved Lessons
- **Room boundaries are required for floor slabs** (dependency-fp11-r01): `room_boundaries` must be generated via `trace_rooms` when not present in starting stock
- **Sequential wall processing is critical** (dependency-fp11-r13): `weld_endpoints → trace_rooms → build_floor_slabs` sequence ensures proper dependencies
- **Complete structural elements before publication** (dependency-fp11-r19): Floor slabs are mandatory for model completion; missing outputs cause publication failure

## Execution Checklist
1. **Assemble Plan** - Use `stitch_sheets` to register source sheets in a common frame (produces `assembled_plan`)
2. **Calibrate Fragments** - Run `calibrate_east_sheet` and `calibrate_west_sheet` to create metric references (`east_metric`, `west_metric`)
3. **Extract Wall Axes** - Execute `extract_wall_axes` to identify wall lines across the plan (`wall_axes`)
4. **Process Intersections** - Apply `split_intersections` to divide axes at crossings (`split_axes`)
5. **Form Wall Network** - Use `weld_endpoints` to join coincident endpoints into a continuous wall network (`wall_network`)
6. **Trace Rooms** - Run `trace_rooms` to identify enclosed spaces and their boundaries (`room_boundaries`)
7. **Build Floor Slabs** - Execute `build_floor_slabs` using room boundaries to create floor slabs (`floor_slabs`)
8. **Verify Completion** - Inspect inventory to confirm `floor_slabs` is present
9. **Submit Deliverable** - Use `publish` to export the completed floor slabs

## Cautions
- Ensure all wall processing steps (axes → intersections → network) complete before tracing rooms
- Verify `room_boundaries` is available before attempting `build_floor_slabs`
- Do not skip calibration steps even if fragments appear aligned
- Monitor work units: 12 units required for full workflow
- Submission fails if any structural elements (walls, openings, slabs) are missing

Current observations and environment feedback always override this skill.