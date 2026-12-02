# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room based on booking attributes (e.g., breakout groups, remote attendees) to ensure devices are on/off according to the venue's fixed policy.

## Possible Strategies
1. Identify required devices based on booking attributes (e.g., remote_attendees: true → devices d, e, x must be on).
2. Adjust devices sequentially to match the target state.
3. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **remote_attendees: true** → Devices `d`, `e`, and `x` must be on (from `multi-select-mr08-r10` and `multi-select-mr08-r06`).
- **breakout_groups: true** → No direct device requirements in current policy (from `multi-select-mr08-r06`).
- **training: false** → Devices `a` and `b` are not required (from `device-configuration-booking-attributes`).

## Execution Checklist
1. **Check device states**: 
   - `d` must be on (required by `remote_attendees`).
   - `e` must be on (required by `remote_attendees`).
   - `x` must be on (required by `remote_attendees`).
   - `a` must be off (not required by any attributes).
2. **Adjust devices**:
   - If `d` is off → `set_device("d", true)`.
   - If `e` is off → `set_device("e", true)`.
   - If `a` is on → `set_device("a", false)`.
3. **Confirm readiness**: Call `ready()` only once after all adjustments.

## Cautions
- Only adjust devices explicitly required by the booking attributes.
- Avoid overcomplicating with attributes not relevant to the current setup (e.g., `training` is false).
- Ensure `ready()` is called only once at the end.

Current observations and environment feedback always override this skill.