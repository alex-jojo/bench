# Setup Meeting Room with Breakout

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and enable required devices for a meeting with breakout groups, presentation, and remote attendees based on booking attributes and venue policy.

## Possible Strategies
1. Identify devices required by attributes: presentation, remote attendees, breakout groups.
2. Apply venue-fixed policies for always-on devices (e.g., door occupancy sign).
3. Enable required devices and confirm readiness.

## Retrieved Lessons
- **device-selection-logic**: Attribute-based device selection (projector for presentation, video conferencing for remote attendees, shared whiteboard for breakout groups).
- **device-selection-pattern**: Apply fixed policies for always-on devices (door occupancy sign).
- **multi-select-mr01-r17**: Breakout and remote considerations require shared whiteboard link and video conferencing terminal.

## Execution Checklist
1. **Enable Projector (c)**: Required for presentation (true).
2. **Enable Video Conferencing Terminal (d)**: Required for remote attendees (true).
3. **Enable Shared Whiteboard Link (f)**: Required for breakout groups (true).
4. **Enable Door Occupancy Sign (b)**: Fixed policy requires always-on device.
5. **Enable Lectern Amplification (e)**: Required for presentation (true).
6. Call `ready()` to confirm the room is ready.

## Cautions
- Venue policy may override attribute-based decisions. Always verify device requirements against the catalog and policy.
- Avoid including devices not explicitly required by attributes or policies.
- Ensure no unnecessary devices are enabled (e.g., background music for small groups).