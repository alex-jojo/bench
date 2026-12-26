---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **a (Main lighting)**: Always enabled as baseline equipment.
- **b (Door occupancy sign)**: Required if `large_meeting` is true.
- **d (Video conferencing terminal)**: Required if `remote_attendees` is true or `large_meeting` is true.
- **c (Projector)**: Required if `presentation` or `training` is true.
- **f (Shared whiteboard link)**: Required if `breakout_groups` is true or `training` is true.
- **e (Lectern amplification)**: Required if `training` is true.
- **x (Background music)**: Required if `large_meeting` is true and `training` is false.
- **y (Decorative lights)**: Required if `large_meeting` or `breakout_groups` is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **a (Main lighting)** first as baseline equipment.
2. Check `large_meeting`: enable **b (Door occupancy sign)** if true.
3. Check `remote_attendees`: enable **d (Video conferencing terminal)** if true.
4. Check `presentation` or `training`: enable **c (Projector)** if true.
5. Check `breakout_groups`: enable **f (Shared whiteboard link)** if true.
6. Check `training`: enable **e (Lectern amplification)** if true.
7. Confirm `large_meeting` or `breakout_groups` is true: enable **x (Background music)** if `training` is false and **y (Decorative lights)** if applicable.
8. Call `ready()` only after all required devices are enabled.
