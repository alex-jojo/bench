---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Required Devices
- **Main lighting (a)**: Always required for meetings.
- **Door occupancy sign (b)**: Required when `training=true`, `large_meeting=true`, or `remote_attendees=true`.
- **Projector (c)**: Required when `presentation=true`.
- **Video conferencing terminal (d)**: Required when `training=true`, `remote_attendees=true`, or `large_meeting=true`.
- **Lectern amplification (e)**: Required when `training=true`.
- **Shared whiteboard link (f)**: Required when `breakout_groups=true`.

### Device Conditions
1. Always enable **a**.
2. Enable **b** if `training=true`, `large_meeting=true`, or `remote_attendees=true`.
3. Enable **c** if `presentation=true`.
4. Enable **d** if `training=true`, `remote_attendees=true`, or `large_meeting=true`.
5. Enable **e** if `training=true`.
6. Enable **f** if `breakout_groups=true`.
7. Never enable **x** (Background music) or **y** (Decorative lights) unless explicitly requested in the task description.

## Procedure

1. Check the five attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. Always enable device **a** (Main lighting).
3. Enable **b** (Door occupancy sign) if `training=true`, `large_meeting=true`, or `remote_attendees=true`.
4. Enable **c** (Projector) if `presentation=true`.
5. Enable **d** (Video conferencing terminal) if `training=true`, `remote_attendees=true`, or `large_meeting=true`.
6. Enable **e** (Lectern amplification) if `training=true`.
7. Enable **f** (Shared whiteboard link) if `breakout_groups=true`.
8. Verify the on-list contains exactly the required devices by cross-referencing attributes with applicability rules.
9. Call `ready()` to confirm the final setup. Ensure no extra or missing devices are present.
