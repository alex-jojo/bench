---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Evaluate devices based on booking attributes:
- breakout_groups: Turn on collaborative devices (e.g., 'f')
- large_meeting: Keep presentation devices (e.g., 'd') on
- training: Enable interactive tools (e.g., 'e')
- remote_attendees: Activate remote access devices (e.g., 'c')
- presentation: Control screen-sharing devices (e.g., 'b')

Use the five attributes to determine device requirements:
- If presentation and large_meeting are true, activate projector (a) and audio system (e)
- If training is true, activate whiteboard (c)
- If breakout_groups is true, activate partitioning system (f)
- Always deactivate devices not required by any attribute

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate initial on-list: leave devices already in correct state
2. For each device:
   - If attribute requirements dictate it should be on and currently off, activate it
   - If attribute requirements dictate it should be off and currently on, deactivate it
3. Confirm final on-list matches target state exactly before calling ready()
4. Call ready() exactly once at the end to verify final state
