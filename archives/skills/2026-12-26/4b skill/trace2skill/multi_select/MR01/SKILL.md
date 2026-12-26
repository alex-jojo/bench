---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Use the five attributes to determine device enablement:
- If training is true and presentation is true: enable c (Projector), f (Shared whiteboard link), e (Lectern amplification), a (Main lighting), b (Door occupancy sign)
- If remote_attendees is true: enable d (Video conferencing terminal)
- If large_meeting is true: enable a (Main lighting), b (Door occupancy sign)
- If breakout_groups is true: enable f (Shared whiteboard link)
- If presentation is true: enable c (Projector), e (Lectern amplification)
- Never enable y (Decorative lights) or x (Background music) unless explicitly required by the request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check if training is true and presentation is true → enable c, f, e, a, b
2. Check if remote_attendees is true → enable d
3. Check if large_meeting is true → enable a, b
4. Check if breakout_groups is true → enable f
5. Check if presentation is true → enable c, e
6. Verify no other devices are enabled
7. Confirm the on-list contains exactly the required devices before calling ready()
