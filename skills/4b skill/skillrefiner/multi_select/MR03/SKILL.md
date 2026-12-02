name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.

# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
Device states are determined by the intersection of attributes. When breakout_groups is true, set devices a, b, f to on and d, x, y to off. When training is true, set e, f to on and c to on. When remote_attendees is true, set b to on. When presentation is true, set a and e to on. When large_meeting is true, set c to on and d and e to on. Devices not explicitly required by any attribute must remain in their initial state. Do not toggle devices that are explicitly required to be off by policy attributes.

## Applicability rules
Use the instance's recorded evidence.