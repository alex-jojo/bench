# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups, large attendance, presentations, remote participants, and training sessions using policy-based device selection.

## Possible Strategies
1. Enable foundational lighting/occupancy devices (a, b) first
2. Activate video conferencing terminal (d) for remote attendees
3. Enable projector (c) for presentations
4. Activate shared whiteboard link (f) for breakout groups
5. Confirm readiness with final check

## Retrieved Lessons
- From device-requirements-training-remote-presentation-breakout: Requires video conferencing terminal (d), projector (c), and shared whiteboard link (f) for training with remote attendees and presentations
- From device-requirements-large-meeting-remote-breakout: Confirms video conferencing terminal (d) and shared whiteboard link (f) are essential for large meetings with breakout groups
- From device-requirements-training-remote-large: Reinforces need for video conferencing terminal (d) and lectern amplification (e) for training sessions
- From device-requirements-breakout-groups: Confirms shared whiteboard link (f) is required for breakout groups

## Execution Checklist
1. Enable main lighting (a) - Required for all meetings
2. Enable door occupancy sign (b) - Required for all meetings
3. Enable video conferencing terminal (d) - Required for remote attendees
4. Enable projector (c) - Required for presentations
5. Enable shared whiteboard link (f) - Required for breakout groups
6. Call ready() to confirm configuration

## Cautions
- Always enable foundational devices (a, b) first
- Video conferencing terminal (d) is required for remote attendees
- Projector (c) is needed for presentations
- Shared whiteboard link (f) is essential for breakout groups
- Avoid enabling decorative lights (y) or background music (x) unless explicitly required
- Ensure all devices are enabled before calling ready()

Current observations and environment feedback always override this skill.