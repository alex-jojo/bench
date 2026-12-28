# Device Setup for Breakout and Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and enable devices required for a meeting with breakout groups and remote attendees, adhering to venue policies and booking attributes.

## Possible Strategies
1. Identify devices needed for remote attendees (video conferencing terminal).
2. Identify devices needed for breakout groups (shared whiteboard link).
3. Apply venue-specific policies to ensure no device is required by more than two attributes.

## Retrieved Lessons
- **Remote attendees** require the **video conferencing terminal (d)**.
- **Breakout groups** require the **shared whiteboard link (f)**.
- The **door occupancy sign (b)** is required for breakout groups, even if large_meeting is false.
- The **projector (c)** is not required if presentation is false.

## Execution Checklist
1. **Enable video conferencing terminal (d)** for remote attendees.
2. **Enable shared whiteboard link (f)** for breakout groups.
3. **Enable door occupancy sign (b)** for breakout groups.
4. Confirm readiness by calling `ready()` after enabling all required devices.

## Cautions
- Avoid enabling devices not explicitly required by attributes or policy.
- Ensure no extra devices are included beyond those necessary for the booking.
- The policy may require the door occupancy sign (b) for breakout groups regardless of large_meeting status.

Current observations and environment feedback always override this skill.