# Device Setup for Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a meeting with breakout groups and a presentation based on booking attributes and venue policy.

## Possible Strategies
1. Identify devices required for presentation (projector, lectern amplification).
2. Identify devices required for breakout groups (shared whiteboard link).
3. Enable devices based on attributes and fixed setup policy.
4. Confirm readiness after enabling all required devices.

## Retrieved Lessons
- **Breakout groups (true)**: Shared whiteboard link (`f`) is required for collaborative work in smaller groups.
- **Presentation (true)**: Projector (`c`) and lectern amplification (`e`) are needed for audio-visual support.
- **Fixed setup policy**: Main lighting (`a`) and door occupancy sign (`b`) are always required for any event.
- **Training (false)**: No projector or whiteboard link is required unless explicitly stated.
- **Remote attendees (false)**: Video conferencing terminal (`d`) is not needed.

## Execution Checklist
1. **Enable Main lighting (a)**: Always required for any meeting.
2. **Enable Door occupancy sign (b)**: Always required for room status indication.
3. **Enable Projector (c)**: Required for presentation.
4. **Enable Lectern amplification (e)**: Required for audio support in presentations.
5. **Enable Shared whiteboard link (f)**: Required for breakout groups.
6. Call `ready()` after all devices are enabled.

## Cautions
- Only enable devices explicitly required by breakout groups and presentation attributes.
- Avoid assuming devices are needed for other attributes (e.g., training, large meetings).
- Ensure the final on-list contains exactly the required devices; no extra devices are allowed.
- The fixed setup policy may require always-on devices (e.g., main lighting, door sign), but these should not be enabled unless explicitly mandated by the policy or attributes.
- If the final on-list includes unnecessary devices, the booking will fail.