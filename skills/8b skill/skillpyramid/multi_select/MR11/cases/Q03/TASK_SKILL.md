# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentation requirements using attribute-based device activation.

## Possible Strategies
1. Enable main lighting (a) for general room illumination
2. Activate door occupancy sign (b) for in-person attendance tracking
3. Power on projector (c) for presentation needs
4. Enable shared whiteboard link (f) for breakout group collaboration
5. Confirm room readiness with ready()

## Retrieved Lessons
- **Breakout groups (true)** require collaborative tools like shared whiteboard (f)
- **Presentation (true)** necessitates projector (c) activation
- **In-person attendance (remote_attendees = false)** requires door occupancy sign (b)
- **Main lighting (a)** is always required for visibility
- **Lectern amplification (e)** and **decorative lights (y)** are not needed here

## Execution Checklist
1. Enable device `a` (Main lighting) for general illumination
2. Enable device `b` (Door occupancy sign) to indicate in-person attendance
3. Enable device `c` (Projector) for presentation requirements
4. Enable device `f` (Shared whiteboard link) for breakout group collaboration
5. Call `ready()` to confirm room readiness

## Cautions
- Avoid enabling unnecessary devices like background music (x) or decorative lights (y)
- Ensure no extraneous devices are activated
- Verify all required devices are enabled before confirming readiness
- Follow the fixed setup policy strictly based on attribute values

Current observations and environment feedback always override this skill.