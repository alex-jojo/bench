# Generate Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for enclosed rooms in a floor plan using preprocessed wall network data.

## Possible Strategies
1. Confirm `wall_network` is available from starting_stock.
2. Use `trace_rooms` to identify room boundaries if not already present.
3. Execute `build_floor_slabs` to produce required output.
4. Submit via `publish` when inventory is complete.

## Retrieved Lessons
- **assemble-complete-floor-plan-model**: Emphasizes sequential processing of wall geometry and floor slabs.
- **dependency-fp08-r12**: Confirms `trace_rooms` is necessary to define room enclosures before slab generation.
- **dependency-fp08-r08**: Explicitly states `build_floor_slabs` is required for `floor_slabs`.

## Execution Checklist
1. **Verify Wall Network**: Confirm `wall_network` is in starting_stock (already present).
2. **Check Room Boundaries**: If `room_boundaries` is missing, run `trace_rooms` to define enclosed rooms.
3. **Generate Floor Slabs**: Execute `build_floor_slabs` using confirmed room boundaries.
4. **Submit Deliverable**: Use `publish` only when `floor_slabs` is confirmed in inventory.

## Cautions
- Ensure `trace_rooms` completes before `build_floor_slabs` to define room enclosures.
- Avoid repeating operations already in starting_stock (e.g., `wall_network`).
- Verify `room_boundaries` is present in inventory before calling `build_floor_slabs`.

Current observations and environment feedback always override this skill.