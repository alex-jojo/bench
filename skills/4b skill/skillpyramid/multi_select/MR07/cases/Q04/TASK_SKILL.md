# Setup Meeting Room with Breakout and Remote

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provision required devices for a meeting with breakout groups and remote attendees, ensuring alignment with booking attributes and venue policy.

## Possible Strategies
1. Identify devices required for presentation, remote attendees, and breakout groups.
2. Enable devices according to the venue's fixed setup policy and attribute-based requirements.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- Always enable main lighting (a) and door occupancy sign (b) as fixed setup devices.
- Breakout groups require shared whiteboard link (f).
- Presentation requires projector (c) and lectern amplification (e).
- Remote attendees require video conferencing terminal (d).

## Execution Checklist
1. Enable `a` (Main lighting) - always required by venue policy.
2. Enable `b` (Door occupancy sign) - fixed setup device.
3. Enable `c` (Projector) - required for presentation.
4. Enable `d` (Video conferencing terminal) - required for remote attendees.
5. Enable `e` (Lectern amplification) - required for presentation.
6. Enable `f` (Shared whiteboard link) - required for breakout groups.
7. Call `ready()` to confirm the room is ready.

## Cautions
- Do not enable background music (x) or decorative lights (y) unless explicitly required by policy.
- Verify that all required devices (a, b, c, d, e, f) are enabled before calling `ready()`.
- The final on-list must contain exactly these devices; no extras or omissions.

Current observations and environment feedback always override this skill.