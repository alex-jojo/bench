# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and remote participation needs, ensuring exactly the required devices are enabled before confirming readiness.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Activate shared whiteboard link (f) for breakout group collaboration
3. Verify no additional devices are enabled beyond requirements

## Retrieved Lessons
- For remote_attendees = true, video conferencing terminal (d) is required
- For breakout_groups = true, shared whiteboard link (f) is required
- Main lighting (a) and door occupancy sign (b) are not required in this configuration
- Projector (c) and lectern amplification (e) are excluded when presentation = false
- Background music (x) and decorative lights (y) are never required for this setup

## Execution Checklist
- Enable device d (Video conferencing terminal) for remote attendees
- Enable device f (Shared whiteboard link) for breakout groups
- Confirm no other devices are enabled (a, b, c, e, x, y)
- Call ready() to confirm room readiness

## Cautions
- Do not enable devices not explicitly required by attributes
- Verify device requirements through policy rules, not just attribute names
- Avoid including devices that were not rewarded in historical records

Current observations and environment feedback always override this skill.