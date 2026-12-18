# Meeting Room Setup with Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room with breakout groups, presentation support, and remote attendance by enabling the required devices based on the fixed setup policy.

## Possible Strategies
1. Enable **Main lighting (a)** and **Door occupancy sign (b)** as foundational devices for any meeting.
2. Activate **Projector (c)** and **Lectern amplification (e)** for the presentation.
3. Enable **Video conferencing terminal (d)** to accommodate remote attendees.
4. Activate **Shared whiteboard link (f)** to support breakout group collaboration.

## Retrieved Lessons
- **Main lighting (a)** and **Door occupancy sign (b)** are always required for basic room functionality (from `device-requirements-training-remote-breakout` and `device-requirements-training-remote-presentation`).
- **Projector (c)** and **Lectern amplification (e)** are required for presentations (from `device-requirements-training-remote-presentation`).
- **Video conferencing terminal (d)** is essential for remote attendees (from `device-requirements-training-remote-breakout`).
- **Shared whiteboard link (f)** supports breakout groups (from `device-requirements-training-remote-breakout`).

## Execution Checklist
1. **Enable Main lighting (a)** for basic room visibility.
2. **Enable Door occupancy sign (b)** to indicate room status.
3. **Enable Projector (c)** for presentation visuals.
4. **Enable Lectern amplification (e)** for presentation audio.
5. **Enable Video conferencing terminal (d)** for remote access.
6. **Enable Shared whiteboard link (f)** for breakout group collaboration.
7. **Call ready()** to confirm the room is configured correctly.

## Cautions
- Avoid enabling **Background music (x)** or **Decorative lights (y)** as they are not required for this setup.
- Ensure **Main lighting (a)** and **Door occupancy sign (b)** are always enabled, as they are foundational.
- Do not assume device requirements based on attribute names alone; verify through policy relationships.
- This setup applies specifically to meetings with breakout groups, presentations, and remote attendees. Adjustments may be needed for other scenarios.

Current observations and environment feedback always override this skill.