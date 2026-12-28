# Meeting Room Setup with Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for breakout groups with remote attendees, ensuring essential devices are enabled based on the attributes: remote_attendees (true), breakout_groups (true), and training (false).

## Possible Strategies
1. **Identify remote participation needs**: Enable video conferencing terminal (d) for remote attendees.
2. **Support breakout group collaboration**: Enable shared whiteboard link (f) for collaborative work.
3. **Maintain fixed setup requirements**: Enable main lighting (a) and door occupancy sign (b) as per venue policy.

## Retrieved Lessons
- **Training with breakout groups**: Shared whiteboard link (f) is required for collaborative note-taking.
- **Remote attendees**: Video conferencing terminal (d) is essential for remote participation.
- **Fixed setup policy**: Main lighting (a) and door occupancy sign (b) are always enabled.

## Execution Checklist
1. **Enable main lighting (a)**: Required by venue policy for all meetings.
2. **Enable door occupancy sign (b)**: Part of fixed setup for room availability indication.
3. **Enable video conferencing terminal (d)**: Needed for remote attendees to join the meeting.
4. **Enable shared whiteboard link (f)**: Supports breakout groups for collaborative work.
5. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Avoid enabling devices not directly tied to attributes (e.g., projector, lectern amplification).
- Ensure no unnecessary devices (e.g., background music) are included.
- Verify that all required devices are enabled and no extras are present before calling ready().