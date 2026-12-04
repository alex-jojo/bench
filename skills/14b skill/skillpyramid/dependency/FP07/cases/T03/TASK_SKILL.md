# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms using pre-processed wall networks and plan data.

## Possible Strategies
1. Confirm room boundaries are defined via `trace_rooms` if not already present in inventory.
2. Execute `build_floor_slabs` using confirmed room boundaries.
3. Verify deliverable completeness by confirming `floor_slabs` in inventory.
4. Submit final output via `publish` tool.

## Retrieved Lessons
- **dependency-fp07-r13**: Confirmed that `trace_rooms` is required to identify room boundaries before slab generation. Wall network integrity must be validated as it affects slab alignment.
- **dependency-fp07-r18**: Established that `trace_rooms` is necessary when starting from `wall_axes` and `wall_network`. Room boundary identification is a required intermediate step for floor slab generation.
- **dependency-fp07-r01**: Highlighted that slab construction depends on room boundaries derived from wall network processing. Redundant calibration or stitching steps are unnecessary when `assembled_plan` is pre-supplied.

## Execution Checklist
1. **Inspect inventory** to confirm presence of `room_boundaries`. If missing:
   - Execute `trace_rooms` using `wall_network` from starting_stock.
2. **Execute `build_floor_slabs`** to generate required output.
3. **Verify** that `floor_slabs` is in confirmed inventory alongside `assembled_plan` from starting_stock.
4. **Use `publish`** tool only when all required artifacts (`floor_slabs`, `assembled_plan`) are present.

## Cautions
- Do not re-run `weld_endpoints` or `split_intersections` if `wall_network` is already in starting_stock.
- Avoid recalibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) when `assembled_plan` is pre-supplied.
- Ensure `trace_rooms` is executed only once; repeating it voids the candidate.
- Confirm `room_boundaries` explicitly before slab construction to prevent misalignment.

Current observations and environment feedback always override this skill.