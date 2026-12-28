# Device Allocation Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a meeting based on attributes such as presentation, remote attendees, and breakout groups.

## Possible Strategies
1. **Presentation (true)**: Enable projector (c) and lectern amplification (e) for audio-visual support.
2. **Remote attendees (true)**: Enable video conferencing terminal (d) for remote participation.
3. **Breakout groups (true)**: Enable shared whiteboard link (f) for collaborative work in smaller groups.
4. **Fixed setup policy**: Always enable main lighting (a) and door occupancy sign (b) as part of the venue's standard setup.

## Retrieved Lessons
- **Presentation**: Requires projector (c) and amplification (e) for audio-visual support.
- **Remote attendees**: Requires video conferencing terminal (d) for remote participation.
- **Breakout groups**: Requires shared whiteboard link (f) for collaboration.
- **Fixed setup**: Always enables main lighting (a) and door occupancy sign (b).

## Execution Checklist
1. **Enable main lighting (a)**: Always required for any meeting.
2. **Enable door occupancy sign (b)**: Part of the fixed setup policy.
3. **Enable video conferencing terminal (d)**: Required for remote attendees.
4. **Enable shared whiteboard link (f)**: Required for breakout groups.
5. **Enable projector (c)**: Required for presentation.
6. **Enable lectern amplification (e)**: Required for presentation.

## Cautions
- Attributes may not directly map to device names; verify based on policy and context.
- Ensure no extra devices are enabled that aren't mandated by the attributes.
- The fixed setup policy may override individual attribute rules.
- Always confirm the final on-list matches the required devices before calling `ready()`.