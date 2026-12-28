# Setup Meeting Room for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a session with breakout groups and presentation requirements, ensuring all necessary devices are enabled and the room is ready.

## Possible Strategies
1. Identify devices required for presentation (projector, whiteboard, amplification).
2. Determine devices needed for breakout groups (video conferencing terminal).
3. Enable all identified devices and confirm room readiness.

## Retrieved Lessons
- **Breakout groups** may require a video conferencing terminal for splitting into smaller groups.
- **Presentation** typically requires a projector, whiteboard, and amplification.
- Use attribute-based mapping to determine device requirements.

## Execution Checklist
- Enable **Projector (c)** for presentation.
- Enable **Shared whiteboard link (f)** for presentation.
- Enable **Lectern amplification (e)** for presentation.
- Enable **Video conferencing terminal (d)** for breakout groups.
- Call `ready()` to confirm the room is ready.

## Cautions
- Do not assume devices are required based on names alone; rely on attribute-based policy.
- Ensure all required devices are enabled and no unnecessary devices are turned on.
- The venue's fixed setup policy may differ from everyday expectations.