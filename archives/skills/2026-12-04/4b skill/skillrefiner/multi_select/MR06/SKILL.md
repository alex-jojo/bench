name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

Set devices according to the policy: a device is on if it is required by any of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups), and off otherwise.

Guardrail: If large_meeting is true, devices a, d, x must be on regardless of other attributes.
Guardrail: If remote_attendees and large_meeting are both true, devices c, e must be on regardless of other attributes.