# Device Setup for No Active Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room when all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, ensuring no devices are on unless required by up to two attributes.

## Possible Strategies
- Check the initial on-list and turn off all devices not required by any attributes.
- Call `ready()` immediately if the initial state matches the target (all devices off).

## Retrieved Lessons
- **device-setup-booking-attributes**: Evaluate attributes to determine device states. If all attributes are false, no devices are required.
- **multi-select-mr11-r02**: When no attributes are true, devices should be off unless explicitly required by two attributes.

## Execution Checklist
1. **Check initial on-list**: Devices `a`, `b`, `d`, `e` are currently on.
2. **Turn off all devices**: Use `set_device(device, false)` for each device in the on-list.
3. **Call `ready()`**: After all devices are off, confirm the room is ready.

## Cautions
- Ensure no devices are left on if no attributes require them.
- If the initial state already has all devices off, call `ready()` immediately.
- Do not assume devices are required by attributes not explicitly stated.