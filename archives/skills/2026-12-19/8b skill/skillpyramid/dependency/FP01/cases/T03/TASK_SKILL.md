# Deliver Room Floors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing wall network and room boundaries.

## Possible Strategies
1. Confirm wall network completeness via `inspect`.
2. Trace rooms to define boundaries if not already present.
3. Build floor slabs using `build_floor_slabs`.
4. Verify output availability before submission.

## Retrieved Lessons
- **floor slab necessity**: `build_floor_slabs` is mandatory for final delivery (dependency-fp01-r03).
- **construction sequence**: `trace_rooms` must precede `build_floor_slabs` to define room boundaries (dependency-fp01-r20).
- **wall network dependency**: Requires pre-existing `wall_network` from welding endpoints (dependency-fp01-r20).

## Execution Checklist
- **Check wall network**: Use `inspect` to confirm `wall_network` is available from starting stock.
- **Trace rooms if needed**: If `room_boundaries` is missing, execute `trace_rooms` to generate it.
- **Build floor slabs**: Run `build_floor_slabs` after ensuring `room_boundaries` exists.
- **Verify output**: Use `inspect` to confirm `floor_slabs` is in inventory.
- **Submit deliverable**: Execute `publish` only when all required outputs are confirmed.

## Cautions
- Assumes `wall_network` is complete; missing walls invalidate the workflow.
- Requires `room_boundaries` for accurate slab placement; omitting this step causes publication failure.
- No calibration steps needed since fragments are already assembled in starting stock.