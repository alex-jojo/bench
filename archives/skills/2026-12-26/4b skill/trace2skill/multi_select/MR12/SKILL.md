---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Attribute-to-Device Mappings
- Always enable `a` (Main lighting) and `b` (Door occupancy sign) per venue policy
- Enable `d` (Video conferencing terminal) when `remote_attendees` is true
- Enable `f` (Shared whiteboard link) when `breakout_groups` is true
- Enable `c` (Projector) and `e` (Lectern amplification) when `presentation` is true
- Enable `a` and `b` when `large_meeting` is true
- Enable `x` (Background music) when `breakout_groups` is true and no other device is required
- Disable `y` (Decorative lights) unless ambient music is requested

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all attributes (remote_attendees, breakout_groups, large_meeting, presentation)
2. Enable devices in this order: `d` → `c` → `a` → `b` → `f` → `x`
3. Confirm the on-list matches required devices before calling ready()
4. Ensure main lighting (`a`) is always on as observed in successful runs
