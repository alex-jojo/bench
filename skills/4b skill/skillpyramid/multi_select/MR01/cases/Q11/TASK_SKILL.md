# Device Setup for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session with breakout groups, large meeting, presentation, and remote attendees by enabling required devices based on attributes and venue policies.

## Possible Strategies
1. Map each attribute to its required device using the device-selection-logic framework.
2. Enable devices sequentially based on attribute requirements.
3. Confirm readiness after all required devices are enabled.

## Retrieved Lessons
- **Projector (c)** is required for presentation (true) and training (true).
- **Video conferencing terminal (d)** is required for remote attendees (true).
- **Shared whiteboard link (f)** is required for breakout groups (true).
- **Main lighting (a)** and **door occupancy sign (b)** are always-on devices for large meetings.
- **Lectern amplification (e)** is required for presentation (true).
- **Background music (x)** and **decorative lights (y)** are optional and not required here.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings.
2. **Enable Door occupancy sign (b)**: Always-on device for room status.
3. **Enable Projector (c)**: Required for presentation and training.
4. **Enable Video conferencing terminal (d)**: Required for remote attendees.
5. **Enable Lectern amplification (e)**: Required for presentation.
6. **Enable Shared whiteboard link (f)**: Required for breakout groups.
7. **Call ready()**: Confirm the room is ready with all required devices enabled.

## Cautions
- Do not include unnecessary devices like background music (x) or decorative lights (y) unless explicitly required.
- Verify that all required devices (a, b, c, d, e, f) are enabled before calling ready().
- Ensure no device is enabled beyond the required attributes.