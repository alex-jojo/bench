# Setup Meeting Room for Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a booking with breakout groups and remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required for remote_attendees and breakout_groups.
2. Activate devices not already on based on booking attributes.
3. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr09-r10**: Devices `a`, `c`, `e`, `f` are required for remote_attendees and breakout_groups; `x` must be off.
- **device-setup-policy-based-on-booking-attributes**: Map attributes to devices (e.g., remote_attendees → `a`, `c`, `e`, `f`; breakout_groups → `d`).

## Execution Checklist
1. **Check device x**: It must be off (required by remote_attendees and breakout_groups). If on, turn it off.
2. **Check devices c, e, f**: These are required for remote_attendees and breakout_groups. If off, turn them on.
3. **Check device d**: Required for breakout_groups. If off, turn it on.
4. **Call `ready()`**: Once all required devices are on and others are off.

## Cautions
- Assume device catalog mappings are accurate.
- Avoid over-activating non-required devices.
- If a device is initially correct, do not toggle it unless the policy explicitly requires it.
- Use `ready()` only once when all conditions are met.

Current observations and environment feedback always override this skill.