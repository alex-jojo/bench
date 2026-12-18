# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting room setup based on attributes like presentation, breakout groups, and attendance type.

## Possible Strategies
1. Enable main lighting (a) as it is always required.
2. Check for presentation (true) to enable projector (c) and lectern amplification (e).
3. Enable shared whiteboard link (f) for breakout groups (true).
4. Include door occupancy sign (b) for in-person attendance (remote_attendees false).
5. Confirm readiness after enabling all required devices.

## Retrieved Lessons
- **Main lighting (a)** is always required for room readiness.
- **Projector (c)** and **lectern amplification (e)** are required for presentations (true).
- **Shared whiteboard link (f)** is required for breakout groups (true).
- **Door occupancy sign (b)** is required for in-person meetings (remote_attendees false).
- **Video conferencing terminal (d)** and **decorative lights (y)** are not required in this configuration.

## Execution Checklist
1. **Enable main lighting (a)** to ensure basic room illumination.
2. **Enable projector (c)** for the presentation.
3. **Enable lectern amplification (e)** to support presentation audio.
4. **Enable shared whiteboard link (f)** to facilitate breakout group collaboration.
5. **Enable door occupancy sign (b)** to indicate in-person attendance.
6. Call **ready()** to confirm the room is properly configured.

## Cautions
- Avoid enabling unnecessary devices like video conferencing terminal (d) or decorative lights (y) as they are not required for this setup.
- Prioritize devices based on the presence of presentation and breakout groups.
- Ensure all required devices are enabled before confirming readiness to avoid setup failures.

Current observations and environment feedback always override this skill.