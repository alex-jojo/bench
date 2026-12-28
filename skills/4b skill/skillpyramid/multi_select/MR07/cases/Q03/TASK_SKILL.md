# Setup Meeting Room with Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup Based on Meeting Attributes. Enable devices required for a meeting with breakout groups and presentation needs, following the venue's fixed setup policy.

## Possible Strategies
1. Identify devices required for presentation (projector, lectern amplification).
2. Determine devices needed for breakout groups (shared whiteboard link).
3. Apply fixed setup policy for always-required devices (main lighting).
4. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- Always enable main lighting (a) as a fixed setup device.
- Enable shared whiteboard link (f) for breakout groups.
- Use projector (c) and lectern amplification (e) for presentation.
- Avoid enabling video conferencing terminal (d) since remote_attendees is false.

## Execution Checklist
1. Enable main lighting (a) as a fixed setup device.
2. Enable projector (c) for presentation.
3. Enable lectern amplification (e) for presentation.
4. Enable shared whiteboard link (f) for breakout groups.
5. Call ready() after all required devices are enabled.

## Cautions
- Do not assume remote_attendees requires video conferencing terminal (d) when it is false.
- Fixed setup devices like main lighting (a) are always required.
- Ensure no unnecessary devices (e.g., door occupancy sign b, background music x, decorative lights y) are enabled.
- Confirm the on-list contains exactly the required devices before calling ready().