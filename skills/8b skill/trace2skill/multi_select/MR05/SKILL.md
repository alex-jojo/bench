---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Conditions
- **Main lighting (a)**: Always enabled as default.
- **Door occupancy sign (b)**: Required if `remote_attendees` = true.
- **Projector (c)**: Required if `presentation` = true or `large_meeting` = true.
- **Video conferencing terminal (d)**: Required if `remote_attendees` = true or `large_meeting` = true.
- **Shared whiteboard link (f)**: Required if `training` = true and `breakout_groups` = true.
- **Lectern amplification (e)**: Required if `training` = true and `presentation` = true.
- **Background music (x)**: Never required; explicitly disabled by reward system.
- **Decorative lights (y)**: Never required unless explicitly mentioned in the task description.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.
2. Enable devices based on:
   - **Main lighting (a)**: Always enabled first.
   - **Door occupancy sign (b)**: If `remote_attendees` = true.
   - **Projector (c)**: If `presentation` or `large_meeting` = true.
   - **Video conferencing terminal (d)**: If `remote_attendees` or `large_meeting` = true.
   - **Shared whiteboard link (f)**: If `training` and `breakout_groups` = true.
   - **Lectern amplification (e)**: If `training` and `presentation` = true.
3. Verify reward signals align with device requirements before adding to the on-list.
4. Confirm final on-list contains exactly the required devices before calling ready().

### Critical Warnings:
- Zero reward for enabling 'f' or 'y' indicates these devices are never required.
- 'x' (Background music) must never be enabled under any condition.
- Prioritize device enablement strictly based on the five attributes in the fact definitions.
