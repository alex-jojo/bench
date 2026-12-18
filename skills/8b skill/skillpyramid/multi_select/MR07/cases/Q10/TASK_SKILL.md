# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with breakout groups, large attendance, remote participants, and no presentation.

## Possible Strategies
1. Enable main lighting (a) as it's required for all bookings
2. Activate door occupancy sign (b) for large meetings
3. Enable video conferencing terminal (d) for remote attendees
4. Activate lectern amplification (e) for training sessions
5. Enable shared whiteboard link (f) for breakout groups
6. Confirm room readiness with final check

## Retrieved Lessons
- For training sessions with breakout groups and large meetings, devices f (whiteboard link), e (lectern), b (door sign), and a (lighting) are required
- Remote attendees necessitate the video conferencing terminal (d)
- Training sessions require audio/visual support (devices c and e) even without presentations
- Large meetings require door occupancy signs (b)
- Breakout groups require shared whiteboard links (f)

## Execution Checklist
1. Enable device a (Main lighting)
2. Enable device b (Door occupancy sign)
3. Enable device d (Video conferencing terminal)
4. Enable device e (Lectern amplification)
5. Enable device f (Shared whiteboard link)
6. Call ready() to confirm room readiness

## Cautions
- Do not enable devices not explicitly required by attributes
- Verify each device's necessity against policy constraints
- Avoid enabling devices like c (Projector) when presentations are false
- Ensure all required devices are enabled before final confirmation
- Monitor remaining calls (12 available)

Current observations and environment feedback always override this skill.