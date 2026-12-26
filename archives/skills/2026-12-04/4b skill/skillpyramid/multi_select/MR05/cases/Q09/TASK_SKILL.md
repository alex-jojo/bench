# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with `training: true` and `large_meeting: true`, ensuring devices are set according to the venue's policy and task requirements.

## Possible Strategies
1. Identify required devices based on booking attributes (training, large_meeting, breakout_groups, remote_attendees, presentation).
2. Adjust device states to match policy requirements (on for required devices, off for non-required ones).
3. Confirm readiness using `ready()` after all adjustments.

## Retrieved Lessons
- **Training (true)** requires devices `a`, `b`, `c`, and `e` to be on.
- **Large meeting (true)** requires device `e` to be on.
- **Breakout groups (false)** and **remote attendees (false)** do not require additional devices.
- **Presentation (false)** does not require specific devices.
- Devices `f` and `y` are not required and should be off.

## Execution Checklist
1. Check if device `a` is on. If not, call `set_device('a', true)`.
2. Check if device `b` is on. If not, call `set_device('b', true)`.
3. Check if device `f` is off. If not, call `set_device('f', false)`.
4. Check if device `y` is off. If not, call `set_device('y', false)`.
5. Call `ready()` to confirm the room is ready.

## Cautions
- If environment feedback contradicts expected device states, adjust based on real-time observations.
- Ensure no device is required by more than two attributes (e.g., training + large_meeting).
- Reserve exactly one call to `ready()` to finalize the configuration.
- The initial device states may differ from the policy target, requiring adjustments.