# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and venue policy, ensuring only required devices are enabled.

## Possible Strategies
1. Enable **Main lighting (a)** and **Door occupancy sign (b)** for large meetings.
2. Avoid enabling devices not tied to explicit attributes (e.g., projector, video conferencing terminal).
3. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **Main lighting (a)** and **Door occupancy sign (b)** are required for large meetings (large_meeting = true).
- **Projector (c)**, **Video conferencing terminal (d)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)** are excluded due to false attributes (presentation, remote_attendees, training, breakout_groups).
- **Background music (x)** and **Decorative lights (y)** are not required as they lack explicit attribute ties.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings.
2. **Enable Door occupancy sign (b)**: Required for large meetings.
3. **Call ready()**: Confirm room readiness after enabling all required devices.

## Cautions
- Do not enable devices not explicitly tied to attributes (e.g., avoid enabling projector for non-presentation meetings).
- Verify all attributes even for large meetings.
- Track remaining calls for enable_device operations.

Current observations and environment feedback always override this skill.