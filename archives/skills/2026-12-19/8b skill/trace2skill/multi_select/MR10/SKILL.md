---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device-attribute mappings
- **Main lighting (a)**: Always required.
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true or `training` is true.
- **Projector (c)**: Required if `presentation` is true. Enable only if `d` is also on.
- **Shared whiteboard link (f)**: Required if `breakout_groups` or `training` is true.
- **Lectern amplification (e)**: Required if `training` is true.
- **Door occupancy sign (b)**: Required if `large_meeting` is true.
- **Decorative lights (y)**: Required if `large_meeting` is true.
- **Background music (x)**: Never required. Do not enable.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check attributes in this order: `training`, `large_meeting`, `remote_attendees`, `presentation`, `breakout_groups`.
2. Enable devices strictly based on the mappings above:
   - For `training`: Enable `d`, `b`, `a`. Add `f` if `presentation` is true. Enable `e` if `presentation` is true.
   - For `large_meeting`: Enable `b`, `y`, and `a`. Enable `d` if `remote_attendees` is true.
   - For `remote_attendees`: Enable `d`. Enable `c` only if `d` is already on.
   - For `presentation`: Enable `c` and `d` (if not already on). Enable `e` if `training` is true.
   - For `breakout_groups`: Enable `f` and ensure `c` is only on if `d` is also on.
3. Confirm the on-list contains **only** devices required by the attributes and task type. Call `ready()` after final verification.
