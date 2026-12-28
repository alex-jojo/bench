# Setup Meeting Room for Training with Remote Attendees, Large Group, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session with remote attendees, large group, and breakout groups by selecting required devices based on venue policy and attributes.

## Possible Strategies
1. Identify devices required for training, remote attendance, large meetings, and breakout groups.
2. Enable devices matching these criteria.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Main lighting (a)** is always required for any meeting (fixed setup policy).
- **Video conferencing terminal (d)** is required for remote attendees (true).
- **Shared whiteboard link (f)** is required for breakout groups (true).
- **Door occupancy sign (b)** is part of the fixed setup but not explicitly tied to the attributes. Its inclusion remains unresolved.
- **Projector (c)** is not required as presentation is false.
- **Lectern amplification (e)** is not required as presentation is false.
- **Background music (x)** and **decorative lights (y)** are not required.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for any meeting per fixed setup policy.
2. **Enable Video conferencing terminal (d)**: Required for remote attendees (true).
3. **Enable Shared whiteboard link (f)**: Required for breakout groups (true).
4. **Call ready()**: Confirm the room is ready after enabling all required devices.

## Cautions
- Assume venue policy overrides common expectations.
- Verify device requirements against exactly two attributes per device.
- The inclusion of **Door occupancy sign (b)** is unresolved and may depend on fixed policy, not attributes.
- Ensure no unnecessary devices are enabled (e.g., projector, lectern amplification).