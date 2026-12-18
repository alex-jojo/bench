# Build Floor Slabs from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for every enclosed room by leveraging an existing wall network to identify room boundaries and construct slabs.

## Possible Strategies
1. **Verify Wall Network**: Confirm `wall_network` is available from starting stock.
2. **Trace Rooms**: Use `trace_rooms` to derive `room_boundaries` from the wall network.
3. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` to produce the required deliverable.

## Retrieved Lessons
- **Wall Network Prerequisite** (from `dependency-fp10-r06`): `build_floor_slabs` requires a complete `wall_network` to ensure accurate room identification.
- **Room Boundaries Dependency** (from `dependency-fp10-r15`): `trace_rooms` must precede `build_floor_slabs` to define slab boundaries.
- **Single-Use Enforcement** (from `dependency-fp10-r06`): Repeating `build_floor_slabs` or using it with missing inputs (e.g., no `room_boundaries`) voids the candidate.

## Execution Checklist
- **Confirm Wall Network**: Use `inspect` to verify `wall_network` is in `available_outputs`.  
- **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries`.  
- **Build Floor Slabs**: Run `build_floor_slabs` after confirming `room_boundaries` is available.  
- **Final Validation**: Use `inspect` to ensure `floor_slabs` appears in `available_outputs` before submitting.  
- **Publish**: Use `publish` only when all required outputs (`floor_slabs`) are confirmed.

## Cautions
- **Order Dependency**: `trace_rooms` must complete before `build_floor_slabs`.  
- **No Redundancy**: Avoid repeating `build_floor_slabs` or using it without `room_boundaries`.  
- **Inventory Check**: Ensure `wall_network` is present in starting stock; if missing, this skill cannot proceed.  
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints.  

Current observations and environment feedback always override this skill.