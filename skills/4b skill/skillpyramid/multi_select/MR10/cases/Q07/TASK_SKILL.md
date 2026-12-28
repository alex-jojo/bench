# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training. Determine and enable required devices for a training session based on venue policy and attribute checks.

## Possible Strategies
Evaluate devices based on training status and other attributes to identify required equipment. Check training status, assess device requirements per attribute, enable necessary devices.

## Retrieved Lessons
- **Main lighting (a)** is always required for any event.
- **Door occupancy sign (b)** is required for in-person events to indicate room status.
- **Projector (c)** is required for presentation (true), but in this case, presentation is false.
- **Video conferencing terminal (d)** is for remote attendees (false), so not required.
- **Lectern amplification (e)** is for presentation (false), so not required.
- **Shared whiteboard link (f)** is for breakout groups (false), so not required.
- **Background music (x)** and **Decorative lights (y)** are not required based on the attributes.

## Execution Checklist
1. **Enable Main lighting (a)**: Always required for any meeting.
2. **Enable Door occupancy sign (b)**: Required for in-person events to indicate room status.
3. **Confirm room readiness**: Call `ready()` after enabling the required devices.

## Cautions
- Policy may differ from expectations; always verify device requirements against attributes.
- Ensure no unnecessary devices are enabled. Only a and b are required here.
- The final on-list must contain exactly the required devices to succeed.