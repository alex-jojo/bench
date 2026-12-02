mr04-policy
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
Device states are determined by the following mappings:
- breakout_groups: 'f' on
- training: 'a', 'b' on
- remote_attendees: 'd', 'e', 'f' on
- large_meeting: 'a', 'b', 'd' on
- presentation: 'a', 'b', 'c', 'd' on

### Guardrails
1. Turn off all devices not explicitly required by any attribute
2. Do not turn off devices initially on unless explicitly excluded by policy
3. For devices not linked to any attribute, default to off

## Device states
[device_mappings]
