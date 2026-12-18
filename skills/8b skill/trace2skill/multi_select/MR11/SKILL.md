---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **a (Main lighting)**: Always required as foundational equipment.
- **b (Door occupancy sign)**: Enable when `remote_attendees` is false (in-person) or `large_meeting` is true.
- **c (Projector)**: Enable when `presentation` or `training` is true.
- **d (Video conferencing terminal)**: Enable when `remote_attendees` is true.
- **e (Lectern amplification)**: Enable when `training` is true and `presentation` is false, or when `large_meeting` is true.
- **f (Shared whiteboard link)**: Enable when `training` or `breakout_groups` is true.
- **x (Background music)**: Enable only if `large_meeting` is true and `training` is false.
- **y (Decorative lights)**: Enable if `large_meeting` or `breakout_groups` is true.

### Attribute Evaluation Order
Evaluate in this priority: `remote_attendees` u2192 `breakout_groups` u2192 `large_meeting` u2192 `training` u2192 `presentation`.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **main lighting (a)** first as a foundational device.
2. Check `remote_attendees` and enable **video conferencing terminal (d)** if true.
3. Verify `breakout_groups` and enable **shared whiteboard link (f)** if true.
4. If `large_meeting` is true, enable **door occupancy sign (b)** and **lectern amplification (e)**.
5. For `training=true`, ensure `presentation` equipment (**projector c**) is active when needed and disable **background music (x)**.
6. Call `ready()` only after all required devices are enabled and confirmed.
