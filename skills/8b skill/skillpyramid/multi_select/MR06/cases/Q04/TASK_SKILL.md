# Device Setup for Meeting Room with Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices required for a meeting room setup based on the attributes: breakout groups, presentation, remote attendees, and confirm room readiness.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Main lighting (a)**: Always required for any meeting.
   - **Projector (c)**: Required for presentations (`presentation = true`).
   - **Video conferencing terminal (d)**: Required for remote attendees (`remote_attendees = true`).
   - **Shared whiteboard link (f)**: Required for breakout groups (`breakout_groups = true`).
   - **Door occupancy sign (b)**: Required for large meetings (`large_meeting = true`), but excluded here as `large_meeting = false`.

2. **Enable Devices Sequentially**: Use `enable_device(device)` for each required device once.

3. **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Retrieved Lessons
- **Main lighting (a)** is always required, as confirmed by multiple trajectories (e.g., R05, R11).
- **Projector (c)** and **video conferencing terminal (d)** are required for `presentation = true` and `remote_attendees = true`, respectively.
- **Shared whiteboard link (f)** is required for `breakout_groups = true`.
- **Door occupancy sign (b)** is excluded here due to `large_meeting = false`, even though it was included in some scenarios.

## Execution Checklist
1. **Enable Main Lighting (a)**: `enable_device("a")`
2. **Enable Projector (c)**: `enable_device("c")`
3. **Enable Video Conferencing Terminal (d)**: `enable_device("d")`
4. **Enable Shared Whiteboard Link (f)**: `enable_device("f")`
5. **Confirm Readiness**: `ready()`

## Cautions
- **Avoid Enabling Unnecessary Devices**: Ensure `background music (x)` and `decorative lights (y)` are not enabled as they are not required for this setup.
- **Policy Overrides Assumptions**: Do not assume devices are required based on their names; follow the policy's fixed setup rules.
- **Training-Specific Devices**: Exclude devices like `lectern amplification (e)` since `training = false`.

Current observations and environment feedback always override this skill.