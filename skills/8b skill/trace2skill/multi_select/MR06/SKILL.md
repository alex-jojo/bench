---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements by Attribute
- **Main lighting (a)**: Always required
- **Door occupancy sign (b)**: Required if `large_meeting = true` or `remote_attendees = false`
- **Projector (c)**: Required if `presentation = true` or `training = true`
- **Video conferencing terminal (d)**: Required if `remote_attendees = true`
- **Shared whiteboard link (f)**: Required if `training = true` or `breakout_groups = true`
- **Lectern amplification (e)**: Required if `training = true`
- **Background music (x)**: Never required
- **Decorative lights (y)**: Required only if `training = true` or `breakout_groups = true`

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **a (Main lighting)** first
2. If `training = true`, enable **e (Lectern amplification)** and **f (Shared whiteboard link)**
3. If `remote_attendees = true`, enable **d (Video conferencing terminal)**; if `remote_attendees = false`, enable **b (Door occupancy sign)**
4. If `breakout_groups = true`, enable **f (Shared whiteboard link)**
5. If `presentation = true`, enable **c (Projector)**
6. Confirm readiness only after all required devices are enabled and no unnecessary devices are present
