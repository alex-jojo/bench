# Device Setup for Large Training with Breakout and Remote

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a large training session with breakout groups and remote attendees, ensuring all required equipment is activated and the room is ready.

## Possible Strategies
1. **Identify required devices** based on the booking attributes: training, presentation, remote_attendees, large_meeting, and breakout_groups.
2. **Apply venue-specific policies** to determine which devices are needed.
3. **Enable devices** one at a time using `enable_device(device)`.
4. **Confirm readiness** by calling `ready()` after all required devices are enabled.

## Retrieved Lessons
- **Training and presentation** require a projector (c) and lectern amplification (e).
- **Remote attendees** necessitate a video conferencing terminal (d).
- **Large meetings** require main lighting (a) and door occupancy sign (b).
- **Breakout groups** require a shared whiteboard link (f).

## Execution Checklist
1. **Enable Main lighting (a)** for large meetings and breakout groups.
2. **Enable Door occupancy sign (b)** for large meetings.
3. **Enable Projector (c)** for presentation and training.
4. **Enable Video conferencing terminal (d)** for remote attendees.
5. **Enable Shared whiteboard link (f)** for breakout groups.
6. **Enable Lectern amplification (e)** for training.
7. Call `ready()` to confirm the room is ready.

## Cautions
- Ensure each device is required by at least one attribute.
- Avoid enabling devices not explicitly required by attributes or policy.
- Confirm the final on-list includes exactly the required devices.
- Do not assume device requirements based on names alone.
- Check that all devices are enabled before calling `ready()`.