# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for every enclosed room in a building plan using the `assembled_plan` from starting_stock.

## Possible Strategies
1. Use `inspect` to confirm availability of `wall_network` (required for room tracing).
2. If `wall_network` is missing, execute `weld_endpoints` to form continuous wall connections.
3. Run `trace_rooms` to identify room boundaries from the wall network.
4. Execute `build_floor_slabs` to generate floor slabs for each enclosed room.
5. Verify `floor_slabs` in inventory before final submission.

## Retrieved Lessons
- From **dependency-fp02-r05**: `weld_endpoints` must precede `trace_rooms` to ensure wall connectivity before room identification.
- From **dependency-fp02-r11**: `trace_rooms` depends on processed wall axes/networks, which may require `split_intersections` or `extract_wall_axes` if not already in starting_stock.
- From **dependency-fp02-r17**: Reusing `generate-walls-with-openings` is optional unless wall openings are required for the deliverable.

## Execution Checklist
1. **Inspect** available_outputs to confirm presence of `wall_network` (produced by `weld_endpoints` or already in starting_stock).
2. If `wall_network` is missing:
   - Execute `weld_endpoints` to join wall endpoints into a network.
3. Run `trace_rooms` to generate `room_boundaries` from the wall network.
4. Execute `build_floor_slabs` using `room_boundaries` as input.
5. **Inspect** to confirm `floor_slabs` is in confirmed inventory.
6. Use `publish` only when `floor_slabs` is confirmed and no further processing is required.

## Cautions
- Repeating operations like `weld_endpoints` or `build_floor_slabs` will void the candidate.
- `trace_rooms` requires a complete `wall_network`; ensure this is available before execution.
- `publish` must only be used when `floor_slabs` is confirmed in inventory and no remaining calls are needed.
- If `wall_network` is not in starting_stock, `extract_wall_axes` and `split_intersections` may be required prior to `weld_endpoints`.

Current observations and environment feedback always override this skill.