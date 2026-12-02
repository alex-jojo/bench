name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.

# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Device Rules
- When training is true: set 'a','b','d' to on; else off
- When breakout_groups is true: set 'f' to on; else off
- When large_meeting is true: keep 'e','f' on; else turn off
- When remote_attendees is true: set 'd','e' to on; set 'f' to off
- When presentation is true: set 'c' to on; else off
- When training is true and large_meeting is true: set 'a','b','d','e' to on

### Guardrails
1. Verify all devices against policy rules before finalizing
2. Only activate devices explicitly listed in policy for current attributes
3. Prioritize attribute-specific device mappings over default states

### Execution
1. Check initial device states
2. Apply rules sequentially
3. Call ready() when all required devices are on and others are off