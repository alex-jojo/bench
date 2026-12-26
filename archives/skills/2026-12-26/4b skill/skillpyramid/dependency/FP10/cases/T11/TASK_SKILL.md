# Build Floor Slabs for Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using room boundary data derived from the assembled plan.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify room boundaries from the assembled plan.
2. **Build Floor Slabs**: Apply `build_floor_slabs` to generate floor slabs based on room boundary data.
3. **Verify Inventory**: Confirm `floor_slabs` is present in the inventory before submission.

## Retrieved Lessons
- **Sequential Processing**: Follow the hierarchy of wall axes → wall network → room boundaries → floor slabs (from `sequential-floor-plan-construction`).
- **Dependency Management**: Ensure `trace_rooms` is executed before `build_floor_slabs` (from `dependency-fp10-r11`).
- **Starting Stock Utilization**: Leverage `assembled_plan` as input for room boundary tracing (from `dependency-fp10-r14`).

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm available outputs. If `room_boundaries` are missing, execute `trace_rooms`.
2. **Trace Rooms**: Run `trace_rooms` to extract room boundaries from the assembled plan.
3. **Build Floor Slabs**: Execute `build_floor_slabs` using the confirmed `room_boundaries` output.
4. **Verify Completion**: Ensure `floor_slabs` is in the inventory and meets specifications before using `publish`.

## Cautions
- **Resource Constraints**: Monitor work units (start with 12) and calls (start with 14) to avoid exceeding limits.
- **Dependency Chains**: Missing `room_boundaries` or `wall_network` voids the candidate; ensure prior steps are completed.
- **Single-Use Processing**: Do not repeat `build_floor_slabs` or other steps once executed.
- **Inventory Validation**: `publish` is only allowed when all required outputs (`floor_slabs`) are confirmed.

Current observations and environment feedback always override this skill.