# Floor-Plan Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing wall/room data and sequential processing steps.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` with `wall_axes` and `split_axes` (from starting stock) to define room boundaries.
2. **Build Wall Footprints**: Use `build_wall_footprints` with `wall_network` and `wall_axes` to create wall footprints.
3. **Generate Floor Slabs**: Use `build_floor_slabs` with room boundaries and wall footprints to produce the final output.
4. **Publish**: Confirm `floor_slabs` is available and call `publish`.

## Retrieved Lessons
- **dependency-fp08-r12**: Requires `weld_endpoints` first to generate `wall_network`, but it is already in starting stock. `trace_rooms` and `build_wall_footprints` are critical for room-boundary tracing.
- **floor-plan-sequential-construction**: Emphasizes the order of processing (axes → intersections → walls → rooms → slabs).

## Execution Checklist
1. **Check Inputs**: Ensure `wall_axes`, `split_axes`, and `wall_network` are available (confirmed in starting stock).
2. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` using `wall_axes` and `split_axes`.
3. **Build Wall Footprints**: Run `build_wall_footprints` with `wall_network` and `wall_axes` to create `wall_footprints`.
4. **Build Floor Slabs**: Run `build_floor_slabs` with `room_boundaries` and `wall_footprints` to produce `floor_slabs`.
5. **Publish**: Call `publish` only when `floor_slabs` is confirmed in `available_outputs`.

## Cautions
- Avoid reapplying `trace_rooms` or `build_wall_footprints` if their outputs are already in the inventory.
- Ensure `wall_network` is correctly utilized for accurate room boundary tracing.
- Single-use processing: Do not repeat steps once completed.
- If `room_boundaries` or `wall_footprints` are missing, re-run the preceding steps to regenerate them.