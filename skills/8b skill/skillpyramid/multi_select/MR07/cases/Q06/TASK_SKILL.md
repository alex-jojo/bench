# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on breakout groups and remote attendees attributes to ensure the room is ready for the booking.

## Possible Strategies
1. **Identify Required Devices**: Based on the attributes `breakout_groups = true` and `remote_attendees = true`, determine the necessary devices using the provided reference material.
2. **Enable Devices Sequentially**: Use the `enable_device(device)` tool to activate each required device one at a time.
3. **Confirm Readiness**: Call the `ready()` function to confirm the room is configured correctly.

## Retrieved Lessons
- **Video Conferencing Terminal (d)**: Required for remote attendees (`remote_attendees = true`) as confirmed by historical records and trajectory R05.
- **Shared Whiteboard Link (f)**: Required for breakout groups (`breakout_groups = true`) as indicated by the device-requirements-for-training-with-breakout-groups skill.
- **Main Lighting (a)**: Always required for all bookings, as it was enabled in successful trajectories and confirmed as necessary.

## Execution Checklist
- **Check Attributes**: Confirm `breakout_groups = true` and `remote_attendees = true`.
- **Enable Video Conferencing Terminal (d)**: Use `enable_device("d")` to support remote attendees.
- **Enable Shared Whiteboard Link (f)**: Use `enable_device("f")` to facilitate breakout groups.
- **Enable Main Lighting (a)**: Use `enable_device("a")` to ensure the room is adequately lit.
- **Call ready()**: Execute `ready()` to confirm the room is configured correctly.

## Cautions
- **Avoid Extra Devices**: Do not enable devices not explicitly required by the attributes (e.g., projector `c`, lectern amplification `e`, door occupancy sign `b`).
- **Fixed Policy**: The venue uses a fixed setup policy; ensure all decisions align with this policy.
- **No Training**: Since `training = false`, avoid enabling devices specific to training sessions unless explicitly required by other attributes.

Current observations and environment feedback always override this skill.