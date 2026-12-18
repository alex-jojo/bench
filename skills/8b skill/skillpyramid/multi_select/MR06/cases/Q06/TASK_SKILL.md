# Setup Meeting Room with Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and remote attendees, ensuring all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Identify Active Attributes**: Confirm `remote_attendees` and `breakout_groups` are true.
2. **Apply Fixed Setup Policy**: Enable devices based on the attributes without assuming device names match attributes.
3. **Enable Devices Sequentially**: Use `enable_device` for each required device.
4. **Confirm Readiness**: Call `ready()` to finalize the setup.

## Retrieved Lessons
- **Video Conferencing Terminal (d)**: Required for `remote_attendees = true` (confirmed by trajectory R05 and R15).
- **Shared Whiteboard Link (f)**: Required for `breakout_groups = true` (confirmed by trajectory R05 and R15).
- **Main Lighting (a)**: Always required for room readiness (confirmed by multiple trajectories).
- **Door Occupancy Sign (b)**: Not required here as `large_meeting = false` and `training = false`.

## Execution Checklist
1. **Check Attributes**: Ensure `remote_attendees` and `breakout_groups` are true.
2. **Enable Devices**:
   - Call `enable_device("a")` for Main Lighting.
   - Call `enable_device("d")` for Video Conferencing Terminal.
   - Call `enable_device("f")` for Shared Whiteboard Link.
3. **Confirm Readiness**: Call `ready()` to finalize the setup.

## Cautions
- **Avoid Unnecessary Devices**: Do not enable devices not tied to active attributes (e.g., `b`, `e`, `x`, `y`).
- **Policy Compliance**: Follow the fixed setup policy strictly; device names may not directly correlate to attributes.
- **No Training or Large Meetings**: Since `training = false` and `large_meeting = false`, exclude devices specific to those scenarios.

Current observations and environment feedback always override this skill.