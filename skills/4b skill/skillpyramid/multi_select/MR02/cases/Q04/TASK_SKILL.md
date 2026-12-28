# Setup Meeting Room with Breakout

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Meeting Rooms with breakout groups, presentation, and remote attendees.

## Possible Strategies
Evaluate devices based on breakout_groups, presentation, and remote_attendees attributes. Enable required devices and confirm readiness.

## Retrieved Lessons
- **Breakout groups (true)** require **Shared whiteboard link (f)** for collaboration.
- **Presentation (true)** necessitates **Projector (c)** for visual display.
- **Remote attendees (true)** demand **Video conferencing terminal (d)** for remote participation.
- **Fixed setup policy** mandates **Main lighting (a)** and **Door occupancy sign (b)** for all meetings.

## Execution Checklist
1. **Enable Main lighting (a)**: Required by fixed setup policy for all meetings.
2. **Enable Door occupancy sign (b)**: Standard for room availability signaling.
3. **Enable Projector (c)**: Required for presentation.
4. **Enable Video conferencing terminal (d)**: Needed for remote attendees.
5. **Enable Shared whiteboard link (f)**: Required for breakout groups.
6. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Avoid assuming device requirements based on names alone. Verify against all five attributes.
- Ensure no extra devices are enabled beyond the required set.
- The fixed setup policy may require devices like a and b even if not explicitly tied to attributes.