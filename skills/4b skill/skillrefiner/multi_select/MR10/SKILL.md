---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Rules
- When training is true, enable d (Video conferencing terminal) and e (Lectern amplification).
- When presentation is true, enable c (Projector).
- When large_meeting is true, enable a (Main lighting) and b (Door occupancy sign).
- When remote_attendees is true, enable d (Video conferencing terminal).
- When breakout_groups is true and (training is false and presentation is false), enable f (Shared whiteboard link).

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.
