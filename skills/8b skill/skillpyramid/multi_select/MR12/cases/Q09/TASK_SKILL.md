# Device Setup for Training and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session with a large group by enabling the correct devices based on the booking attributes.

## Possible Strategies
1. Enable **Main lighting (a)** for training sessions.
2. Enable **Door occupancy sign (b)** for large meetings.
3. Enable **Lectern amplification (e)** when both training and large_meeting are true.
4. Confirm room readiness by calling `ready()`.

## Retrieved Lessons
- **device-requirements-for-training-with-remote-attendees-and-large-groups**: Requires `a`, `b`, `e` when `training = true` and `large_meeting = true`, regardless of `remote_attendees`.
- **device-requirements-large-meeting-remote-breakout**: Confirms `a`, `b`, and `e` are required for large meetings with training, even without remote attendees.
- **device-enablement-for-training-with-remote-attendees**: Reinforces that `a` and `b` are always needed for training, while `e` is required for large groups.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for all training sessions.
2. **Enable Door occupancy sign (b)**: Required for large meetings.
3. **Enable Lectern amplification (e)**: Required when both `training` and `large_meeting` are true.
4. **Call `ready()`**: Confirm the on-list contains exactly `a`, `b`, and `e`.

## Cautions
- Avoid enabling **Video conferencing terminal (d)** since `remote_attendees = false`.
- Do not include **Shared whiteboard link (f)** as `breakout_groups = false`.
- Ensure no extra devices are enabled to prevent setup failure.
Current observations and environment feedback always override this skill.