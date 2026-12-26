---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Required for in-person meetings (small/large) without remote attendees or presentations (presentation=true).
- **Door occupancy sign (b)**: Required for all in-person meetings (small/large) without remote attendees.
- **Projector (c)**: Required for training (training=true) or presentations (presentation=true).
- **Video conferencing terminal (d)**: Required for remote_attendees=true, training sessions (training=true) with or without breakout groups, or large_meetings without breakout groups.
- **Shared whiteboard link (f)**: Required when breakout_groups=true.
- **Lectern amplification (e)**: Required for training sessions (training=true).

Use these conditions to determine device enablement order.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check attributes: training, presentation, remote_attendees, large_meeting, and breakout_groups.
2. If training=true, enable c (Projector) and d (Video conferencing terminal) first.
3. If large_meeting=true, enable a (Main lighting) and b (Door occupancy sign) next.
4. If presentation=true, ensure c (Projector) and e (Lectern amplification) are enabled.
5. If breakout_groups=true, enable f (Shared whiteboard link).
6. If remote_attendees=true and d is not enabled, enable d.
7. If training=false and a is not enabled, enable a.
8. Confirm all required devices are enabled before calling ready().
