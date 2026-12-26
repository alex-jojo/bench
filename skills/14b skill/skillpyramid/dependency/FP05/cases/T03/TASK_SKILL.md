# Room Floor Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs (`floor_slabs`) for enclosed rooms by leveraging pre-existing wall network data and plan analysis.

## Possible Strategies
1. Reuse pre-constructed wall network (`wall_network`) to trace room boundaries
2. Generate floor slabs using validated room boundaries
3. Confirm deliverable completeness and publish

## Retrieved Lessons
- **dependency-fp05-r13**: Emphasizes wall network reuse for slab delivery. Requires `trace_rooms` to generate `room_boundaries` from `wall_network`.
- **wall-network-construction**: Highlights importance of connected wall networks for spatial accuracy. Confirms `wall_network` is available in starting_stock.
- **dependency-fp05-r07**: Shows workflow pattern of tracing rooms before slab construction. Validates `room_boundaries` as prerequisite for `build_floor_slabs`.

## Execution Checklist
1. Confirm `wall_network` is present in starting_stock (already available)
2. Execute `trace_rooms` to generate `room_boundaries` (prerequisite for floor slabs)
3. Execute `build_floor_slabs` using `room_boundaries` to produce required output
4. Verify `floor_slabs` is in confirmed inventory
5. Use `publish` to submit deliverable when all requirements are met

## Cautions
- Ensure `trace_rooms` is executed if `room_boundaries` are not in starting_stock
- Verify `wall_network` integrity before slab construction
- Avoid redundant processing of already completed operations
- Do not assume `room_boundaries` are pre-existing; explicitly generate them

Current observations and environment feedback always override this skill.