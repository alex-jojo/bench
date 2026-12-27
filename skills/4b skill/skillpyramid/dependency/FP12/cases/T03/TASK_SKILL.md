# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by leveraging room boundaries, door positions, and wall networks.

## Possible Strategies
1. **Identify Room Boundaries**: Use `trace_rooms` to extract room boundaries from the wall network.
2. **Resolve Door Positions**: Use `resolve-door-positions` to determine door placements based on wall axes, room boundaries, and wall networks.
3. **Construct Floor Slabs**: Use `build_floor_slabs` to generate floor slabs using resolved door positions and room boundaries.

## Retrieved Lessons
- **trace_rooms**: Extracts room boundaries from the wall network (required for floor slab construction).
- **resolve-door-positions**: Generates door positions when wall axes, room boundaries, and wall networks are available.
- **build_floor_slabs**: Directly produces the target output `floor_slabs` and is the only tool that generates it.

## Execution Checklist
1. **Check for room_boundaries**: If not available, run `trace_rooms` to extract room boundaries from the wall network.
2. **Check for door_positions**: If not available, run `resolve-door-positions` using `wall_axes`, `room_boundaries`, and `wall_network` (provided in starting stock).
3. **Run build_floor_slabs**: Generate floor slabs using resolved door positions and room boundaries.
4. **Publish**: Confirm `floor_slabs` is in the confirmed inventory before publishing.

## Cautions
- **Dependencies**: Ensure `wall_network` (from starting stock) and `wall_axes` (from starting stock) are available before resolving door positions.
- **Single-Use Processing**: `build_floor_slabs` can only be executed once. Repeating it voids the candidate.
- **No Prior Floor Slabs**: Verify that no prior `floor_slabs` have been generated to avoid conflicts.
- **Resource Constraints**: Use remaining work units efficiently, as resources are limited.

Current observations and environment feedback always override this skill.