---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Always required for occupied rooms.
- **Door occupancy sign (b)**: Always enabled.
- **Video conferencing terminal (d)**: Mandatory if `remote_attendees` is true.
- **Projector (c)**: Enable if `presentation` is true and `training` is false.
- **Lectern amplification (e)**: Enable if `training` is true.
- **Shared whiteboard link (f)**: Required if `training` is true OR `breakout_groups` is true.
- **Decorative lights (y)**: Enable if `large_meeting` is true OR `breakout_groups` is true.
- **Background music (x)**: Required only for `large_meeting` with `presentation` false.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Always enable **a** (Main lighting) and **b** (Door occupancy sign).
2. Check attributes in this priority order: breakout_groups > remote_attendees > training > large_meeting > presentation.
3. Enable **d** if `remote_attendees` is true.
4. Enable **c** if `presentation` is true and `training` is false.
5. Enable **e** if `training` is true.
6. Enable **f** if `training` or `breakout_groups` is true.
7. Enable **y** if `large_meeting` or `breakout_groups` is true.
8. Enable **x** only if `large_meeting` is true and `presentation` is false.
9. Verify final configuration matches all attribute conditions before calling `ready()`.
