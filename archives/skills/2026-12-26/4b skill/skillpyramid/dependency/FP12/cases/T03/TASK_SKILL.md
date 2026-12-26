# Build Floor Slabs for Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using available wall network data and room boundaries.

## Possible Strategies
1. Confirm the availability of wall network data from starting_stock.
2. Trace room boundaries to derive room_boundaries.
3. Use room_boundaries and wall_network to execute build_floor_slabs.
4. Verify floor_slabs output and publish the deliverable.

## Retrieved Lessons
- **sequential-floor-plan-construction**: Sequential processing of wall axes to floor slabs.
- **dependency-fp12-r03**: Requires room_boundaries and wall_network for floor slab generation.
- **dependency-fp12-r15**: Valid sequence of weld_endpoints, trace_rooms, and build_floor_slabs.

## Execution Checklist
1. **Confirm wall_network availability**: Check starting_stock for `wall_network` (present).
2. **Trace room boundaries**: Use `trace_rooms` to generate `room_boundaries`.
3. **Build floor slabs**: Execute `build_floor_slabs` with `room_boundaries` and `wall_network`.
4. **Verify floor_slabs**: Ensure `floor_slabs` is in confirmed inventory.
5. **Publish deliverable**: Use `publish` when all required outputs (`floor_slabs`) are confirmed.

## Cautions
- Ensure `wall_network` is not missing; avoid redundant calibrations since starting_stock includes necessary inputs.
- If `room_boundaries` are not present, trace_rooms must be executed first.
- Only use `build_floor_slabs` after confirming room boundaries and wall network.
- Publish only when all artifacts (`floor_slabs`) are confirmed in the inventory.