---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Always enable a (Main lighting) and b (Door occupancy sign). If presentation is true, enable c (Projector) and e (Lectern amplification). If remote_attendees is true, enable d (Video conferencing terminal). If training is true, enable c (Projector), e (Lectern amplification), and f (Shared whiteboard link). If breakout_groups is true, enable e (Lectern amplification) and f (Shared whiteboard link). If large_meeting is true, enable a (Main lighting) and b (Door occupancy sign).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Always enable a and b.
2. If training is true, enable c, e, and f.
3. If presentation is true, enable c and e.
4. If remote_attendees is true, enable d.
5. If breakout_groups is true, enable e and f.
6. Confirm readiness with ready() only after all required devices are enabled.
