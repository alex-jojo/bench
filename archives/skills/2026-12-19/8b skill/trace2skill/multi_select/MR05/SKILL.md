---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence. Prioritize:
- **d** for `remote_attendees = true`, `training = true`, or `presentation = true`
- **c** for `presentation = true` and `remote_attendees = false`
- **e** for `training = true`
- **a** and **b** for all active meetings
- **f** for `breakout_groups = true` or `training = true`
- **x** for `large_meeting = true` and `presentation = false`
- **y** only if explicitly requested

### Device Requirements
- **Video conferencing terminal (d)**: Required if `remote_attendees = true`, `training = true`, or `presentation = true`
- **Projector (c)**: Required if `presentation = true` and `remote_attendees = false`
- **Lectern amplification (e)**: Required if `training = true`
- **Shared whiteboard link (f)**: Required if `breakout_groups = true` or `training = true`
- **Main lighting (a)** and **Door occupancy sign (b)**: Always enabled for active meetings
- **Background music (x)**: Required if `large_meeting = true` and `presentation = false`
- **Decorative lights (y)**: Enable only if explicitly requested in the original task

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Enablement Logic
1. Enable **a** (Main lighting) and **b** (Door occupancy sign) by default
2. If `training = true`: enable **e** (Lectern amplification)
3. If `remote_attendees = true` or `presentation = true`: enable **d** (Video conferencing terminal)
4. If `breakout_groups = true`: enable **f** (Shared whiteboard link)
5. If `large_meeting = true` and `presentation = false`: enable **x** (Background music)
6. If `presentation = true` and `remote_attendees = false`: enable **c** (Projector)
7. Verify final on-list matches exactly required devices before calling `ready()`
