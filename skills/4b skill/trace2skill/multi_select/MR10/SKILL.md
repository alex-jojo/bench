# Complete skill directory

## File SKILL.md

---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Check the five attributes:
- If large_meeting is true, enable a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), and x (Background music) or y (Decorative lights).
- If remote_attendees is true, enable d (Video conferencing terminal).
- If training is true, enable a (Main lighting), c (Projector), d (Video conferencing terminal), and f (Shared whiteboard link).
- If breakout_groups is true, enable f (Shared whiteboard link).
- If presentation is true, enable c (Projector) and e (Lectern amplification).
- Always enable a (Main lighting).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five attributes from the request.
2. Enable devices based on the applicability rules above.
3. Disable all other devices.
4. Confirm readiness with ready() when on-list matches required devices.

- [device-catalog](references/device-catalog.md)


## File references/device-catalog.md

## Device Catalog
- Projector (c): Required for presentations
- Shared whiteboard link (f): Required for breakout groups
- Lectern amplification (e): For speaker support
- Decorative lights (y): For ambiance
- Door occupancy sign (b): For crowd control
- Background music (x): For event atmosphere

