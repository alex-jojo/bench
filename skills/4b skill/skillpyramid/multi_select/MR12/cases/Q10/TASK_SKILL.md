# Device Allocation Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a training session with breakout groups, large meeting, and remote attendees by applying attribute-driven rules to a fixed setup policy.

## Possible Strategies
1. **Training (true)**: Enable projector (c) and lectern amplification (e) if presentation is true. However, since presentation is false, only consider training-specific devices.
2. **Remote attendees (true)**: Enable video conferencing terminal (d).
3. **Large meeting (true)**: Enable main lighting (a).
4. **Breakout groups (true)**: Enable shared whiteboard link (f).

## Retrieved Lessons
- **Always required devices**: Main lighting (a) and door occupancy sign (b) are always on per venue policy.
- **Remote attendees**: Video conferencing terminal (d) is required for remote participation.
- **Breakout groups**: Shared whiteboard link (f) supports collaborative work in smaller groups.
- **Training**: Projector (c) is typically required, but not explicitly mandated here due to no presentation.

## Execution Checklist
1. **Enable main lighting (a)**: Always required for any meeting.
2. **Enable door occupancy sign (b)**: Always required per venue policy.
3. **Enable video conferencing terminal (d)**: Required for remote attendees.
4. **Enable shared whiteboard link (f)**: Required for breakout groups.
5. **Confirm readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Policy takes precedence over individual attribute rules. Always-on devices (a, b) must be included.
- Breakout groups and large meetings may require additional infrastructure.
- If presentation is false, avoid enabling devices tied to presentations (e.g., projector, amplification).
- Ensure no extra devices are enabled that aren't mandated by attributes or policy.

Current observations and environment feedback always override this skill.