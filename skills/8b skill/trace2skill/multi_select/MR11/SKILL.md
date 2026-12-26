---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Always required.
- **Door occupancy sign (b)**: Required when `large_meeting` is true **and** `remote_attendees` is false.
- **Projector (c)**: Required if `presentation` or `training` is true.
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true.
- **Lectern amplification (e)**: Required if `large_meeting` is true.
- **Shared whiteboard link (f)**: Required if `training` or `breakout_groups` is true.
- **Background music (x)**: Required if `training` is true.
- **Decorative lights (y)**: Never required unless explicitly stated in the request.

## Procedure

1. Check all five attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. Enable devices in this order: 
   - **a** (main lighting) for all sessions.
   - **b** (door sign) if `large_meeting` is true and `remote_attendees` is false.
   - **c** (projector) if `presentation` or `training` is true.
   - **d** (video conferencing) if `remote_attendees` is true.
   - **f** (whiteboard link) if `training` or `breakout_groups` is true.
   - **e** (lectern) if `large_meeting` is true.
   - **x** (background music) if `training` is true.
3. Confirm readiness with `ready()` only after all required devices are enabled and the on-list matches exactly the task attributes.
