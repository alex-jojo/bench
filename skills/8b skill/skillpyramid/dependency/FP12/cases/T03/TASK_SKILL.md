# Generate Floor Slabs from Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using validated wall network data and room boundaries, ensuring accurate placement with resolved door positions.

## Possible Strategies
1. Trace enclosed rooms from the existing wall network
2. Resolve door positions using wall geometry
3. Construct floor slabs for each identified room using room boundaries and door positions

## Retrieved Lessons
- Use `trace_rooms` to derive room boundaries from the available `wall_network`
- Resolve door positions using `resolve_door_positions` with wall geometry
- Construct floor slabs via `build_floor_slabs` after validating room boundaries and door positions

## Execution Checklist
- Confirm `wall_network` is available from starting stock
- Execute `trace_rooms` to produce `room_boundaries`
- Verify `room_boundaries` appears in `available_outputs`
- Execute `resolve_door_positions` using `wall_network` for door placement
- Confirm `door_positions` appears in `available_outputs`
- Execute `build_floor_slabs` with `room_boundaries` and validated wall geometry
- Verify `floor_slabs` appears in `available_outputs`
- Use `inspect` to confirm all required outputs are present
- Execute `publish` to submit the deliverable

## Cautions
- Ensure `wall_network` is available before tracing rooms
- Validate `room_boundaries` exists before resolving door positions
- Confirm `door_positions` are resolved before slab construction
- Do not proceed if any required output is missing from `available_outputs`
- Monitor remaining work units and calls carefully

Current observations and environment feedback always override this skill.