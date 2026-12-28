# Setup Meeting Room for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a meeting with breakout groups, presentation, and remote attendees. Ensure the room is ready with exactly the required devices.

## Possible Strategies
1. Identify devices required based on the attributes: breakout groups, presentation, and remote attendees.
2. Enable each required device one at a time.
3. Confirm room readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Main lighting (a)** is always required for any meeting.
- **Door occupancy sign (b)** is required for in-person events to indicate room status.
- **Video conferencing terminal (d)** is required for remote attendees.
- **Projector (c)** is required for a presentation.
- **Lectern amplification (e)** is required for a presentation.
- **Shared whiteboard link (f)** is required for breakout groups.

## Execution Checklist
1. **Enable Main lighting (a)**: Always required for any meeting.
2. **Enable Door occupancy sign (b)**: Required for in-person events.
3. **Enable Video conferencing terminal (d)**: Required for remote attendees.
4. **Enable Projector (c)**: Required for the presentation.
5. **Enable Lectern amplification (e)**: Required for the presentation.
6. **Enable Shared whiteboard link (f)**: Required for breakout groups.
7. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Avoid assuming device requirements based on names. Confirm devices are needed per attributes, not just presence.
- Ensure the on-list contains exactly the required devices after enabling. Missing or extra devices cause failure.
- The venue's fixed setup policy may differ from intuitive expectations. Always base decisions on the provided attributes and historical records.