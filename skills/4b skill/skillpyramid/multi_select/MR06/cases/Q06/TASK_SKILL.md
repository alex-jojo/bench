# Meeting Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices based on booking attributes (breakout_groups, remote_attendees) and confirm readiness.

## Possible Strategies
1. Identify required devices based on booking attributes (breakout_groups and remote_attendees).
2. Adjust devices using `set_device` to match the target states.
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Breakout groups (true)**: Devices a, b, f are required to be on.
- **Remote attendees (true)**: Devices d is required to be on.
- **x** is not required and should be turned off.

## Execution Checklist
1. Check current on-list: ["a", "x"].
2. Turn off device x using `set_device("x", false)`.
3. Turn on devices b, d, f if they are not already on.
4. Verify all required devices are on and non-essential devices are off.
5. Call `ready()` once all devices are correctly configured.

## Cautions
- Ensure that only devices required by the attributes are turned on.
- If a device is already in the correct state, do not toggle it.
- Always confirm the final on-list matches the policy requirements before calling `ready()`.