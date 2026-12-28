# Setup Meeting Room for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices for a training session with remote attendees, large meeting, and breakout groups based on booking attributes and venue policies.

## Possible Strategies
1. Identify devices required by attributes: remote_attendees, breakout_groups, large_meeting, and training.
2. Apply venue-fixed policies for always-on devices (e.g., door occupancy sign).
3. Exclude devices not explicitly required by attributes (e.g., lectern amplification without presentation).

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for remote attendees.
- **Shared whiteboard link (f)** is required for breakout groups.
- **Main lighting (a)** is required for large meetings.
- **Door occupancy sign (b)** is universally required per venue policy.
- **Background music (x)** is required for remote attendees.
- **Projector (c)** is not required in this scenario due to no presentation.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings.
2. **Enable Door occupancy sign (b)**: Always-on per venue policy.
3. **Enable Video conferencing terminal (d)**: Required for remote attendees.
4. **Enable Shared whiteboard link (f)**: Required for breakout groups.
5. **Enable Background music (x)**: Required for remote attendees.
6. **Call ready()**: Confirm room is ready with exact required devices.

## Cautions
- Do not include devices not explicitly required by attributes (e.g., lecturer amplification without presentation).
- Verify alignment with venue-fixed policies for always-on devices.
- Ensure no unnecessary devices are enabled (e.g., background music for small groups).
- Follow the example trajectory from multi-select-mr01-r17 to avoid including extra devices like lectern amplification.