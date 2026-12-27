# Setup Meeting Room for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for an in-person presentation meeting with no remote attendees, training, large group, or breakout groups.

## Possible Strategies
1. Identify devices required by the "presentation" attribute and fixed policies.
2. Enable the door occupancy sign (b) as per fixed policy.
3. Enable projector (c) and lectern amplification (e) for presentation needs.
4. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **Fixed Policy**: Always enable `b (Door occupancy sign)`.
- **Presentation Requirement**: Enable `c (Projector)` and `e (Lectern amplification)` for presentation.
- **Exclude Unnecessary Devices**: Do not enable `a (Main lighting)`, `d (Video conferencing terminal)`, `f (Shared whiteboard link)`, `x (Background music)`, or `y (Decorative lights)` as they are not required by the current attributes.

## Execution Checklist
1. **Enable Door Occupancy Sign (b)**: Required by fixed policy.
2. **Enable Projector (c)**: Required for presentation.
3. **Enable Lectern Amplification (e)**: Required for presentation audio support.
4. **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Only enable devices explicitly required by attributes or fixed policies.
- Do not include devices like `a`, `d`, `f`, `x`, or `y` unless explicitly needed.
- Ensure the final on-list contains exactly the required devices (b, c, e) to avoid failure.

Current observations and environment feedback always override this skill.