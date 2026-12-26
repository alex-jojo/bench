# Complete skill directory

## File SKILL.md

---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Always enabled for visibility.
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true.
- **Projector (c)**: Required if `presentation` or `training` is true.
- **Shared whiteboard link (f)**: Required if `breakout_groups` is true.
- **Lectern amplification (e)**: Required if `training` and `remote_attendees` are both true.
- **Door occupancy sign (b)**: Required if `large_meeting` or `remote_attendees` is true.
- **Decorative lights (y)**: Required if `large_meeting` is true.

Always verify attributes before enabling devices.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Evaluate `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the request.
2. Enable devices strictly based on the applicability rules above, prioritizing main lighting (a) first.
3. Verify final on-list matches required devices for the facts. Call `ready()` only when confirmed.

See [applicability-evidence.md](references/applicability-evidence.md) for detailed device requirements based on attributes.


## File references/applicability-evidence.md

## Device Applicability Evidence

- **Main lighting (a)**: Always required for visibility.
- **Video conferencing terminal (d)**: Needed for remote attendees (`remote_attendees`: true).
- **Projector (c)**: Required for presentations (`presentation`: true) or training sessions (`training`: true).
- **Shared whiteboard link (f)**: Required for breakout groups (`breakout_groups`: true).
- **Lectern amplification (e)**: Required for training with remote attendees (`training` and `remote_attendees`: true).
- **Door occupancy sign (b)**: Required for large meetings (`large_meeting`: true) or remote attendees.
- **Decorative lights (y)**: Required for large meetings (`large_meeting`: true).

