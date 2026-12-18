# Device Requirements for Training with All Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session with all attributes active: presentation, remote attendees, large meeting, breakout groups, and training. The goal is to enable the correct devices and confirm the room is ready.

## Possible Strategies
1. Enable **Video conferencing terminal (d)** for remote attendees.
2. Enable **Main lighting (a)** for training sessions.
3. Enable **Projector (c)** for presentations.
4. Enable **Lectern amplification (e)** for training and large meetings.
5. Enable **Door occupancy sign (b)** for large meetings.
6. Enable **Shared whiteboard link (f)** for breakout groups.
7. Confirm all devices are enabled with `ready()`.

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for remote attendees (retrieved from `device-requirements-for-training-with-remote-attendees-and-large-groups`).
- **Main lighting (a)** is required for training sessions (retrieved from `device-requirements-for-training-with-remote-attendees-and-large-groups`).
- **Projector (c)** is required for presentations (retrieved from `device-requirements-for-training-with-remote-attendees-presentation`).
- **Lectern amplification (e)** is required for training and large meetings (retrieved from `device-requirements-for-training-with-remote-attendees-and-large-groups`).
- **Door occupancy sign (b)** is required for large meetings (retrieved from `device-requirements-for-large-meetings-with-remote-attendees`).
- **Shared whiteboard link (f)** is required for breakout groups (retrieved from `device-requirements-for-training-with-remote-attendees-and-large-groups`).

## Execution Checklist
1. **Enable Video conferencing terminal (d)**: Required for remote attendees.
2. **Enable Main lighting (a)**: Required for training sessions.
3. **Enable Projector (c)**: Required for presentations.
4. **Enable Lectern amplification (e)**: Required for training and large meetings.
5. **Enable Door occupancy sign (b)**: Required for large meetings.
6. **Enable Shared whiteboard link (f)**: Required for breakout groups.
7. **Call `ready()`**: Confirm all devices are enabled and the room is ready.

## Cautions
- Ensure all devices are enabled explicitly; do not assume based on attribute names.
- Verify the final on-list contains exactly the required devices (`a`, `b`, `c`, `d`, `e`, `f`) after calling `ready()`.
- Avoid enabling unnecessary devices to prevent failure due to extra devices.