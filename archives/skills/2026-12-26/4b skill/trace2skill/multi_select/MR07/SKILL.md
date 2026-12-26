---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Always enable per fixed setup policy
- **Background music (x)**: Always enable per fixed setup policy
- **Projector (c)**: Enable if `presentation` is true or `training` is true
- **Lectern amplification (e)**: Enable if `training` is true and `breakout_groups` is true
- **Shared whiteboard link (f)**: Enable if `training` is true or `breakout_groups` is true
- **Video conferencing terminal (d)**: Enable if `remote_attendees` is true or `breakout_groups` is true
- **Door occupancy sign (b)**: Enable if `large_meeting` is true or `remote_attendees` is true
- **Decorative lights (y)**: Exclude unless explicitly required by attributes (e.g., `presentation` or `training`)

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all devices are off
2. Check `remote_attendees`: enable video conferencing terminal (d) immediately
3. Always enable main lighting (a) and background music (x)
4. Check `presentation`: enable projector (c) and lectern amplification (e) if true
5. Check `training` and `breakout_groups`: enable shared whiteboard link (f) if true
6. Check `large_meeting`: enable door occupancy sign (b) if true
7. Enable devices one at a time, receiving reward (1 for required, 0 for unnecessary)
8. Confirm room is ready with `ready()` only when on-list matches fixed policy and all required devices are enabled
