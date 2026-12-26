---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **a (Main lighting)**: Always enabled.
- **b (Door occupancy sign)**: Enabled when `large_meeting` is true.
- **c (Projector)**: Required for `presentation` or `training`.
- **d (Video conferencing terminal)**: Required if `remote_attendees` is true.
- **e (Lectern amplification)**: Required for `presentation` or `large_meeting`.
- **f (Shared whiteboard link)**: Required if `breakout_groups` or `training` is true.
- **x (Background music)**: Required for `large_meeting`.
- **y (Decorative lights)**: Never enabled unless explicitly requested, and excluded in `training` with `remote_attendees` true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **a** (Main lighting) first for basic illumination.
2. Check `large_meeting`: enable **b** (Door occupancy sign) if true.
3. Check `remote_attendees`: enable **d** (Video conferencing terminal) if true.
4. Check `presentation` or `training`: enable **c** (Projector) and **f** (Shared whiteboard link) if true.
5. Check `breakout_groups`: ensure **f** is enabled.
6. Check `large_meeting`: enable **e** (Lectern amplification) and **x** (Background music) if true.
7. Never enable **y** unless explicitly requested. Verify all conditions against the five attributes before enabling any device. Confirm room readiness with `ready()`.
