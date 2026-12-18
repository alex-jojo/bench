# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups, large attendance, presentations, remote participants, and training sessions by applying the fixed setup policy.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Activate door occupancy sign (b) for large meetings
3. Enable shared whiteboard link (f) for breakout groups
4. Activate main lighting (a) for large meetings
5. Enable lectern amplification (e) for training sessions
6. Confirm readiness with final ready() call

## Retrieved Lessons
- Video conferencing terminal (d) is required for remote attendees (device-configuration-for-training-with-remote-attendees-and-breakout-groups)
- Door occupancy sign (b) is always required (device-configuration-for-training-with-remote-attendees-and-breakout-groups)
- Shared whiteboard link (f) is required for breakout groups (device-requirements-training-breakout-large)
- Main lighting (a) is required for large meetings (device-requirements-for-training-with-remote-attendees-and-large-groups)
- Lectern amplification (e) is required for training sessions (device-requirements-for-training-with-remote-attendees-and-large-groups)

## Execution Checklist
1. Enable device d (Video Conferencing Terminal) for remote attendees
2. Enable device b (Door Occupancy Sign) as it's always required
3. Enable device f (Shared Whiteboard Link) for breakout groups
4. Enable device a (Main Lighting) for large meetings
5. Enable device e (Lectern Amplification) for training sessions
6. Call ready() to confirm room readiness

## Cautions
- Do not enable projector (c) when video conferencing terminal (d) is active
- Background music (x) and decorative lights (y) are not required for this configuration
- Verify all devices are enabled before confirming readiness
- The policy allows devices to be required by up to two attributes

Current observations and environment feedback always override this skill.