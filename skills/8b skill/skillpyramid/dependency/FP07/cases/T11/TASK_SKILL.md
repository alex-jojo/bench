# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using room boundaries and calibration data from the assembled plan.

## Possible Strategies
1. Trace room boundaries from the assembled plan to define slab geometries
2. Build floor slabs using the traced boundaries and existing calibration data
3. Verify floor slabs are complete before final submission

## Retrieved Lessons
- **Room Boundary Dependency**: `trace_rooms` must complete before `build_floor_slabs` (dependency-fp07-r13)
- **Calibration Context**: Starting stock includes pre-calibrated fragments (`east_metric`, `west_metric`) from `stitch_sheets` (dependency-fp07-r01)
- **Submission Requirement**: `floor_slabs` must be confirmed in inventory before using `publish` (dependency-fp07-r02)

## Execution Checklist
1. **Verify Room Boundaries**: Check if `room_boundaries` exists in inventory
   - If missing: Execute `trace_rooms` using `assembled_plan` as input
2. **Construct Floor Slabs**: Run `build_floor_slabs` with `room_boundaries` and calibration data
3. **Confirm Completion**: Use `inspect` to verify `floor_slabs` is in available_outputs
4. **Final Submission**: Execute `publish` when all required outputs are confirmed

## Cautions
- Requires `assembled_plan` and pre-calibrated fragments (`east_metric`, `west_metric`) in starting stock
- Must complete `trace_rooms` before `build_floor_slabs` to avoid missing boundaries
- Ensure no prior failed attempts to build floor slabs (single-use processing rule)
- Monitor remaining calls and work units for resource constraints

Current observations and environment feedback always override this skill.