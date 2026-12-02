# Setup Meeting Room for Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes: breakout groups, presentation, and remote attendees. Ensure required devices are on, others are off, and confirm readiness.

## Possible Strategies
1. **Identify required devices** based on booking attributes (breakout_groups, presentation, remote_attendees).
2. **Set devices to correct state** using `set_device(device, on)`.
3. **Confirm readiness** by calling `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr10-r16**: Presentation (true) and remote_attendees (true) require devices a, b, c, d to be on.
- **multi-select-mr10-r05**: Breakout_groups (true) and remote_attendees (true) require devices d, f to be on and device c to be off.
- **multi-select-mr10-r15**: Training (false) and large_meeting (false) exclude devices x and f from being on.

## Execution Checklist
1. **Check device c**: If on, turn it off (required by breakout_groups).
2. **Call ready()**: Confirm all required devices are on (a, b, d, f) and others are off.

## Cautions
- Device catalog not provided; rely solely on given facts.
- If initial state matches target, call ready immediately.
- Ensure no conflicting attributes override device requirements (e.g., breakout_groups overrides presentation for device c).
- Only use `set_device` for devices explicitly required by attributes.
- Verify final on-list matches target state before calling `ready()`.