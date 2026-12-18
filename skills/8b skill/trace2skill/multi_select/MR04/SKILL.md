---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Conditions
- **Main lighting (a)**: Always required.
- **Door occupancy sign (b)**: Enable if `large_meeting = true` or `remote_attendees = true`.
- **Video conferencing terminal (d)**: Enable if `remote_attendees = true`.
- **Projector (c)**: Enable if `presentation = true`.
- **Lectern amplification (e)**: Enable if `presentation = true` or `training = true`.
- **Shared whiteboard link (f)**: Enable if `breakout_groups = true` or `training = true`.
- **Decorative lights (y)**: Never required unless explicitly stated in the task description.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **a** (Main lighting) immediately.
2. Check `remote_attendees`: enable **d** (Video conferencing terminal) if true.
3. Check `large_meeting`: enable **b** (Door occupancy sign) if true.
4. Check `presentation`: enable **c** (Projector) and **e** (Lectern amplification) if true.
5. Check `breakout_groups` or `training`: enable **f** (Shared whiteboard link) if true.
6. Confirm all devices align with attribute conditions and call `ready()` to validate the on-list.
