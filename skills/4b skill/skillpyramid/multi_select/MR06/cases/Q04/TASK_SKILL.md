# Setup Meeting Room MR06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for a meeting with breakout groups, presentation, and remote attendees.

## Possible Strategies
1. Identify devices based on attributes: breakout_groups, presentation, remote_attendees.
2. Enable required devices and confirm readiness.

## Retrieved Lessons
- **Breakout groups (true)**: Requires **f (Shared whiteboard link)** for collaborative tools.
- **Presentation (true)**: Requires **c (Projector)** and **e (Lectern amplification)** for visual content delivery.
- **Remote attendees (true)**: Requires **d (Video conferencing terminal)** for remote participation.
- **Main lighting (a)**: Always required for general use in training sessions (fixed setup policy).

## Execution Checklist
1. **Enable Main Lighting (a)**: Always required per fixed setup policy.
2. **Enable Projector (c)**: Required for presentation (true).
3. **Enable Video Conferencing Terminal (d)**: Required for remote attendees (true).
4. **Enable Shared Whiteboard Link (f)**: Required for breakout groups (true).
5. **Confirm Room Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Ensure devices are enabled based on attributes, not assumptions.
- Verify all required devices are on before confirming.
- Door occupancy sign (b) is not explicitly required by the current attributes and is excluded.
- Lectern amplification (e) is included based on presentation, but its necessity is not definitively tied to the attributes.