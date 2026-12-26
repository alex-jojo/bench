---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Always enabled unless explicitly disabled.
- **Door occupancy sign (b)**: Always enabled.
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true.
- **Shared whiteboard link (f)**: Required if `breakout_groups` is true.
- **Projector (c)**: Required if `presentation` is true or `large_meeting` is true.
- **Lectern amplification (e)**: Required if `training` is true. Also required if `large_meeting` and `presentation` are both true.
- **Background music (x)**: Never required.
- **Decorative lights (y)**: Never required.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **main lighting (a)** and **door occupancy sign (b)** first.
2. Check attributes in priority order: `large_meeting` → `remote_attendees` → `breakout_groups` → `presentation` → `training`.
3. Enable devices based on conditions:
   - Enable **video conferencing terminal (d)** if `remote_attendees` is true.
   - Enable **shared whiteboard link (f)** if `breakout_groups` is true.
   - Enable **projector (c)** if `presentation` or `large_meeting` is true.
   - Enable **lectern amplification (e)** if `training` is true or if `large_meeting` and `presentation` are both true.
4. Verify final on-list matches exactly required devices. Never enable **background music (x)** or **decorative lights (y)**.

Check for these combinations:
- If `training` is true and `remote_attendees` is true, enable **projector (c)** and **video conferencing terminal (d)**.
- If `large_meeting` is true, ensure **main lighting (a)** and **door occupancy sign (b)** are enabled.
- If `presentation` is true, enable **lectern amplification (e)** if `training` is also true.
