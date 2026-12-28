# Setup Meeting for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices for a meeting with remote attendees, ensuring essential equipment is activated based on the booking attributes and venue policy.

## Possible Strategies
1. **Identify remote attendee requirements**: Video conferencing terminal (d) is mandatory for remote access.
2. **Apply venue fixed policies**: Main lighting (a) is always on for general use.
3. **Exclude unnecessary devices**: Projector (c), shared whiteboard link (f), and others are not required based on attributes.

## Retrieved Lessons
- **Video conferencing terminal (d)**: Required for remote attendees (true).
- **Main lighting (a)**: Always on per venue policy, regardless of attributes.
- **Door occupancy sign (b)**: Not required in this scenario as large_meeting and breakout_groups are false.

## Execution Checklist
1. **Enable main lighting (a)**: Always required per venue policy.
2. **Enable video conferencing terminal (d)**: Required for remote attendees.
3. **Call ready()**: Confirm the on-list contains exactly `a` and `d`.

## Cautions
- Avoid assuming devices are required based on names alone. Verify against policy and attributes.
- Do not include devices for breakout groups or unrelated tasks.
- Ensure no unnecessary devices (e.g., b) are enabled.

Current observations and environment feedback always override this skill.