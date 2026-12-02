name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup
## Applicability rules
Use the instance's recorded evidence.
## Procedure
Read the current task, apply the policy, and use the available tools to finish.
## Policy Rules
1. **Breakout Groups**: When breakout_groups is true:
   - Activate devices a and b
   - Deactivate devices x and y
   - If presentation is also true, activate device e
   - If large_meeting is true, deactivate device d
2. **Training Sessions**: When training is true:
   - Activate devices b and c
   - If presentation is also true, activate device a
   - Deactivate devices d and y if large_meeting and remote_attendees are both false
3. **Presentation/Remote/Training/Large Meeting**: When presentation, remote_attendees, training, or large_meeting is true:
   - Activate devices a and b
   - Deactivate devices f and x unless required by other attributes
4. **Guardrails**:
   - Only devices explicitly required by the policy must be on
   - All other devices must be off regardless of initial state
   - When multiple attributes apply (e.g., breakout_groups + training), prioritize explicit combinations in Rule 1 and 2 before applying general rules