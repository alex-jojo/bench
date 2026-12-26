---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Always enable:
- a (Main lighting)
- b (Door occupancy sign)

Enable additional devices based on:
- If training is true → c (Projector), e (Lectern amplification)
- If remote_attendees is true → d (Video conferencing terminal)
- If breakout_groups is true → f (Shared whiteboard link)
- If large_meeting is true → a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), e (Lectern amplification)
- If presentation is true → c (Projector)
- Always enable background music (x) when remote_attendees is true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Start with all devices off.
2. Check the five attributes (training, large_meeting, remote_attendees, presentation, breakout_groups) against the catalog.
3. Enable devices according to the following rules:
   - If training is true, explicitly enable device c (Projector) and e (Lectern amplification).
   - If remote_attendees is true, enable device d (Video conferencing terminal) and x (Background music).
   - If breakout_groups is true, enable device f (Shared whiteboard link).
   - If large_meeting is true, enable devices a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), and e (Lectern amplification).
   - If presentation is true, enable device c (Projector).
4. Confirm the on-list contains exactly the required devices before calling ready().
