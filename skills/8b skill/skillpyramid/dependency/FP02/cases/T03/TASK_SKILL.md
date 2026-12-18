# Build Floor Slabs from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using an existing wall network and room boundaries.

## Possible Strategies
1. Trace rooms to identify boundaries using `trace_rooms` (produces `room_boundaries`)
2. Build floor slabs using `build_floor_slabs` with existing `wall_network` and newly created `room_boundaries`
3. Submit final deliverable via `publish` once `floor_slabs` is confirmed

## Retrieved Lessons
- **dependency-fp02-r05**: Requires `wall_network` (from starting stock) and `room_boundaries` (newly created)
- **dependency-fp02-r11**: `trace_rooms` must precede `build_floor_slabs` in this context
- **dependency-fp02-r08**: `build_floor_slabs` is critical for complete_model deliverables

## Execution Checklist
1. **Check Inventory**: Use `inspect` to confirm `wall_network` is present (from starting stock)
2. **Trace Rooms**: Execute `trace_rooms` if `room_boundaries` not in inventory
3. **Validate Boundaries**: Use `inspect` to verify `room_boundaries` exists
4. **Build Floor Slabs**: Run `build_floor_slabs` with `wall_network` and `room_boundaries` as inputs
5. **Confirm Output**: Use `inspect` to ensure `floor_slabs` is in inventory
6. **Submit Deliverable**: Execute `publish` when all requirements are met

## Cautions
- Requires `wall_network` from starting stock; cannot recreate it
- Must trace rooms before building slabs (no shortcuts)
- Ensure `room_boundaries` is valid before proceeding
- Single-use processing: Cannot repeat steps once completed
- Monitor work units (12 available) and calls (14 remaining)

Current observations and environment feedback always override this skill.