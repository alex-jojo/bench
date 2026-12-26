# Room Setup for Training with Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session with a large group based on booking attributes and device requirements.

## Possible Strategies
1. Identify devices required by training and large_meeting attributes.
2. Ensure these devices are on.
3. Turn off all other devices.
4. Call ready().

## Retrieved Lessons
- **Training (true)** requires devices `a`, `c`, and `e` to be on.
- **Large meeting (true)** requires devices `a` and `b` to be on.
- **Breakout groups (false)** and **remote_attendees (false)** imply no need for additional devices.
- Devices not tied to attributes (e.g., `f`, `y`) remain in their initial state unless explicitly required.

## Execution Checklist
1. **Check device `a`**: If off, turn it on (required by training and large_meeting).
2. **Check device `b`**: If off, turn it on (required by large_meeting).
3. **Check device `f`**: If on, turn it off (not required by any attributes).
4. **Check device `y`**: If on, turn it off (not required by any attributes).
5. Call `ready()` once all required devices are on and others are off.

## Cautions
- Ensure no device is left on unnecessarily.
- Verify device catalog alignment with attributes.
- If `ready()` fails, recheck device states against the booking attributes.