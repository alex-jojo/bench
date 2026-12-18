# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room with the correct devices based on meeting attributes: training, remote attendees, breakout groups, and large meeting size.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Enable lectern amplification (e) for training and large meetings
3. Enable main lighting (a) for training sessions
4. Enable door occupancy sign (b) for large meetings
5. Enable shared whiteboard link (f) for breakout groups
6. Confirm room readiness with ready()

## Retrieved Lessons
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (device-requirements-for-training-with-remote-attendees-and-large-groups)
- **Lectern amplification (e)** is required when both `training` and `large_meeting` are true (device-requirements-for-training-with-remote-attendees-and-large-groups)
- **Main lighting (a)** is required for `training` sessions (device-requirements-for-training-with-remote-attendees-and-large-groups)
- **Door occupancy sign (b)** is required for `large_meeting` scenarios (device-requirements-for-training-with-remote-attendees-and-large-groups)
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (device-requirements-large-meeting-remote-breakout)

## Execution Checklist
1. Enable "d" (Video conferencing terminal) for remote attendees
2. Enable "e" (Lectern amplification) for training + large meeting
3. Enable "a" (Main lighting) for training
4. Enable "b" (Door occupancy sign) for large meeting
5. Enable "f" (Shared whiteboard link) for breakout groups
6. Call `ready()` to confirm device setup

## Cautions
- Ensure all required devices are enabled before confirming readiness
- Do not enable devices not specified by the fixed setup policy
- Verify each device's necessity against the meeting attributes
- The order of enabling devices does not affect the final configuration

Current observations and environment feedback always override this skill.