# Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled plan and metric fragments as the required output.

## Possible Strategies
1. Confirm `floor_slabs` is not already available in inventory
2. Execute `build_floor_slabs` to generate required output
3. Submit the deliverable using `publish` when all requirements are met

## Retrieved Lessons
- **dependency-fp09-r02**: Requires calibrated fragments and assembled plan for coordinate alignment
- **dependency-fp09-r06**: Explicit construction of `floor_slabs` is mandatory for task completion
- **dependency-fp09-r11**: `trace_rooms` produces `room_boundaries` needed for floor slab construction
- **dependency-fp09-r16**: Sequential dependency chain ensures wall networks are resolved before floor slabs

## Execution Checklist
1. **Inspect inventory** to confirm `floor_slabs` is not already present
2. **Execute `build_floor_slabs`** (requires `room_boundaries` from `trace_rooms`):
   - `trace_rooms` → `room_boundaries` → `build_floor_slabs`
3. **Verify** `floor_slabs` is in inventory
4. **Publish** deliverable using `publish` tool

## Cautions
- Assumes `room_boundaries` are derived from `assembled_plan` (not explicitly verified)
- No alternative paths tested for deriving room boundaries
- Single-use operation: Repeating `build_floor_slabs` voids the candidate
- Requires `room_boundaries` as input, which must be generated through `trace_rooms`

Current observations and environment feedback always override this skill.