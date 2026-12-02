# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs (`floor_slabs`) for every enclosed room by ensuring room boundaries are defined and required outputs are confirmed before submission.

## Possible Strategies
1. Verify room boundaries exist using `trace_rooms` (requires `wall_network` from starting_stock)
2. Generate floor slabs via `build_floor_slabs` (requires `room_boundaries`)
3. Confirm `floor_slabs` is in inventory
4. Submit via `publish` only when deliverable is complete

## Retrieved Lessons
- **floor-plan-assembly-publication-workflow**: Confirms `publish` requires `floor_slabs` and `walls_with_openings` in inventory (though latter is not needed here)
- **dependency-fp01-r10**: Highlights need to avoid redundant processing (e.g., `split_axes` already in starting_stock)
- **dependency-fp01-r12**: Emphasizes room boundary definition precedes slab generation

## Execution Checklist
1. **Inspect inventory** to confirm `wall_network` is present (from starting_stock)
2. **Run `trace_rooms`** if `room_boundaries` is missing (requires `wall_network`)
3. **Execute `build_floor_slabs`** when `room_boundaries` is confirmed
4. **Verify `floor_slabs`** appears in inventory (inspect again if needed)
5. **Use `publish`** only when `floor_slabs` is confirmed in inventory

## Cautions
- Do not re-run `weld_endpoints` or `split_intersections` as `wall_network` is already in starting_stock
- Ensure `room_boundaries` exists before calling `build_floor_slabs`
- Monitor work_units (12 available) to avoid exhaustion during processing
- Do not submit until `floor_slabs` is explicitly in inventory

Current observations and environment feedback always override this skill.