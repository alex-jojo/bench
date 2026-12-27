---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Always on**: `a` (Main lighting), `b` (Door occupancy sign)
- **Training session**: Enable `c` (Projector), `e` (Lectern amplification), `f` (Shared whiteboard link)
- **Presentation**: Enable `c` (Projector), `f` (Shared whiteboard link)
- **Remote attendees**: Enable `d` (Video conferencing terminal)
- **Breakout groups**: Enable `f` (Shared whiteboard link), `x` (Background music)
- **Large meeting**: Enable `a` (Main lighting), `x` (Background music)
- **Exclude**: `b` (Door occupancy sign), `x` (Background music), `y` (Decorative lights) when training is false and presentation is false.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Always enable `a` (Main lighting) and `b` (Door occupancy sign)
2. Check if `training` is true → enable `c`, `e`, `f`
3. Check if `presentation` is true → enable `c`, `f`
4. Check if `remote_attendees` is true → enable `d`
5. Check if `breakout_groups` is true → enable `f`, `x`
6. Check if `large_meeting` is true and `breakout_groups` is false → enable `x`
7. Disable all other devices not listed above
8. Verify all enabled devices match the task attributes before calling ready().
