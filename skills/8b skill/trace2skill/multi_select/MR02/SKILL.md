---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **a (Main lighting)**: Enable if `large_meeting=true` or `breakout_groups=true`
- **b (Door occupancy sign)**: Enable if `large_meeting=true` or `breakout_groups=true`
- **c (Projector)**: Enable if `presentation=true`
- **d (Video conferencing terminal)**: Enable if `remote_attendees=true` or `training=true`
- **e (Lectern amplification)**: Enable if `presentation=true`
- **f (Shared whiteboard link)**: Enable if `training=true` or `breakout_groups=true`
- **x (Background music)**: Always enabled as part of standard setup unless `training=true` and `presentation=false`.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` attributes.
2. Enable devices in this priority order: 1. Presentation (enable `c` and `e`), 2. Large_meeting (enable `a` and `b`), 3. Training (enable `d` for remote_attendees, `f` for breakout_groups).
3. Confirm final on-list matches required devices based on exact attribute conditions before calling `ready()`.
