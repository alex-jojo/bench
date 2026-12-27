# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify scheduled door openings in model coordinates using wall axes, room boundaries, and wall network data.

## Possible Strategies
1. Check if `door_positions` is missing from the inventory.
2. If missing, run `trace_rooms` to generate `room_boundaries`.
3. Use `resolve_door_positions` with `wall_axes`, `room_boundaries`, and `wall_network` to generate `door_positions`.
4. Validate `door_positions` presence before publishing.

## Retrieved Lessons
- **trace_rooms**: Generates `room_boundaries` when wall axes and wall network are available.
- **resolve_door_positions**: Requires `wall_axes`, `room_boundaries`, and `wall_network` to locate door openings.
- **publish**: Valid only when all required outputs (`door_positions`) are confirmed.

## Execution Checklist
1. **Inspect** current inventory to confirm `door_positions` is missing.
2. If `door_positions` is missing:
   - **Run** `trace_rooms` to generate `room_boundaries`.
   - **Run** `resolve_door_positions` with `wall_axes`, `room_boundaries`, and `wall_network`.
3. **Inspect** inventory again to confirm `door_positions` is now present.
4. **Publish** the deliverable when all required outputs are confirmed.

## Cautions
- Requires valid `wall_axes`, `room_boundaries`, and `wall_network` inputs.
- Cannot skip `trace_rooms` if `room_boundaries` are needed for `resolve_door_positions`.
- Resource constraints (work units, release candidates) may limit parallel processing.
- Always verify `door_positions` alignment with `metric_mosaic` and `wall_solids` in model coordinates.