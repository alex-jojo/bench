# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings based on attributes like training, breakout groups, large meeting, and presentation, following a fixed venue policy.

## Possible Strategies
1. Evaluate the attributes: training, breakout_groups, large_meeting, and presentation.
2. Enable devices based on the fixed venue policy and attribute combinations.
3. Confirm room readiness with the final check.

## Retrieved Lessons
- **device-requirements-training-breakout-large**: Enables Main Lighting (a), Lectern Amplification (e), Shared Whiteboard Link (f), and Door Occupancy Sign (b) for training, breakout groups, and large meetings.
- **device-configuration-for-training-with-remote-attendees-and-breakout-groups**: Ensures Door Occupancy Sign (b) and Shared Whiteboard Link (f) are enabled for breakout groups.
- **device-requirements-for-training-with-remote-attendees-and-large-groups**: Confirms Main Lighting (a) and Door Occupancy Sign (b) are required for large meetings.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings (`large_meeting = true`).
2. **Enable Door Occupancy Sign (b)**: Required for large meetings (`large_meeting = true`).
3. **Enable Lectern Amplification (e)**: Required for training sessions (`training = true`).
4. **Enable Shared Whiteboard Link (f)**: Required for breakout groups (`breakout_groups = true`).
5. **Exclude Projector (c) and Background Music (x)**: Not required based on attribute combinations.
6. **Confirm Room Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Do not assume device requirements based on attribute names.
- Follow the fixed venue policy over common expectations.
- Verify all required devices are enabled before final confirmation.
- Ensure no unnecessary devices (c, x) are included.

Current observations and environment feedback always override this skill.