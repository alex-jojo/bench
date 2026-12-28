# Device Setup for Breakout, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To enable devices required for a meeting with breakout groups, presentation, and remote attendees, ensuring compliance with venue policies and attribute-based requirements.

## Possible Strategies
1. Identify devices required for presentation (projector), remote attendees (video conferencing terminal), and breakout groups (shared whiteboard link).
2. Include door occupancy sign as part of the fixed setup policy, even if not explicitly tied to attributes.
3. Confirm readiness by validating the final on-list contains exactly the required devices.

## Retrieved Lessons
- **Projector (c)** is required for presentation (true).
- **Video conferencing terminal (d)** is required for remote attendees (true).
- **Shared whiteboard link (f)** is essential for breakout groups (true).
- **Door occupancy sign (b)** is included as part of the fixed setup policy, even if not explicitly tied to attributes.

## Execution Checklist
1. Enable `b` (door occupancy sign) to comply with fixed setup policy.
2. Enable `c` (projector) for the presentation.
3. Enable `d` (video conferencing terminal) for remote attendees.
4. Enable `f` (shared whiteboard link) for breakout groups.
5. Call `ready()` to confirm the room is ready.

## Cautions
- Avoid enabling devices not explicitly required by attributes or policy (e.g., main lighting `a` or background music `x`).
- Ensure no extra devices are included beyond those necessary for the booking.
- Current observations and environment feedback always override this skill.